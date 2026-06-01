"""Backend-only Spotify API integration.

This module owns Spotify credentials, access tokens, and response normalization.
The frontend should only call our FastAPI routes.
"""

import time
import re
import unicodedata
from typing import Any, Dict, Optional

import httpx

from app.config import settings
from app.models.spotify import ArtistMetadata


class SpotifyApiError(Exception):
    """Raised when Spotify returns an unsuccessful API response."""


class SpotifyAuthError(SpotifyApiError):
    """Raised when credentials are missing or token retrieval fails."""


class SpotifyNotFoundError(SpotifyApiError):
    """Raised when no Spotify artist matches the search query."""


class SpotifyMalformedResponseError(SpotifyApiError):
    """Raised when Spotify returns data in an unexpected shape."""


class SpotifyService:
    token_url = "https://accounts.spotify.com/api/token"
    artist_url = "https://api.spotify.com/v1/artists/{artist_id}"
    search_url = "https://api.spotify.com/v1/search"

    def __init__(self) -> None:
        self._access_token: Optional[str] = None
        self._token_expires_at = 0.0

    async def search_artist(self, artist_name: str) -> ArtistMetadata:
        query = artist_name.strip()

        if not query:
            raise SpotifyNotFoundError("Artist name is required.")

        return await self._search_artist_with_retry(query)

    async def _search_artist_with_retry(self, artist_name: str) -> ArtistMetadata:
        try:
            artist_id = await self._request_artist_search(artist_name)
            return await self._request_artist_details(artist_id)
        except SpotifyAuthError:
            # A 401 from Spotify can mean an expired or revoked token. Clear the
            # cache and retry once before surfacing the failure.
            self._clear_token()
            artist_id = await self._request_artist_search(artist_name)
            return await self._request_artist_details(artist_id)

    async def _request_artist_search(self, artist_name: str) -> str:
        access_token = await self._get_access_token()
        headers = {"Authorization": f"Bearer {access_token}"}
        params = {"q": artist_name, "type": "artist", "limit": 1}

        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get(self.search_url, headers=headers, params=params)
        except httpx.HTTPError as error:
            raise SpotifyApiError("Unable to reach Spotify artist search.") from error

        if response.status_code == 401:
            raise SpotifyAuthError("Spotify token expired or was rejected.")

        if response.status_code >= 400:
            raise SpotifyApiError(f"Spotify artist search failed with status {response.status_code}.")

        try:
            payload = response.json()
            artists = payload["artists"]["items"]
        except (KeyError, TypeError, ValueError) as error:
            raise SpotifyMalformedResponseError("Spotify returned a malformed artist search response.") from error

        if not artists:
            raise SpotifyNotFoundError(f"No Spotify artist found for '{artist_name}'.")

        artist = artists[0]
        matched_name = artist.get("name")

        if not matched_name or self._normalize_artist_name(matched_name) != self._normalize_artist_name(artist_name):
            raise SpotifyNotFoundError(f"No Spotify artist found for '{artist_name}'.")

        artist_id = artist.get("id")

        if not artist_id:
            raise SpotifyMalformedResponseError("Spotify artist search response did not include an artist ID.")

        return artist_id

    async def _request_artist_details(self, artist_id: str) -> ArtistMetadata:
        access_token = await self._get_access_token()
        headers = {"Authorization": f"Bearer {access_token}"}

        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get(self.artist_url.format(artist_id=artist_id), headers=headers)
        except httpx.HTTPError as error:
            raise SpotifyApiError("Unable to reach Spotify artist details.") from error

        if response.status_code == 401:
            raise SpotifyAuthError("Spotify token expired or was rejected.")

        if response.status_code == 404:
            raise SpotifyNotFoundError("Spotify artist details were not found.")

        if response.status_code >= 400:
            raise SpotifyApiError(f"Spotify artist details failed with status {response.status_code}.")

        try:
            payload = response.json()
        except ValueError as error:
            raise SpotifyMalformedResponseError("Spotify returned malformed artist details JSON.") from error

        return self._parse_artist(payload)

    async def _get_access_token(self) -> str:
        if self._access_token and time.time() < self._token_expires_at:
            return self._access_token

        if not settings.spotify_client_id or not settings.spotify_client_secret:
            raise SpotifyAuthError("Spotify credentials are not configured on the backend.")

        data = {"grant_type": "client_credentials"}

        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.post(
                    self.token_url,
                    data=data,
                    auth=(settings.spotify_client_id, settings.spotify_client_secret),
                )
        except httpx.HTTPError as error:
            raise SpotifyAuthError("Unable to retrieve Spotify access token.") from error

        if response.status_code >= 400:
            self._clear_token()
            raise SpotifyAuthError(f"Spotify token request failed with status {response.status_code}.")

        try:
            payload = response.json()
            access_token = payload["access_token"]
            expires_in = int(payload["expires_in"])
        except (KeyError, TypeError, ValueError) as error:
            raise SpotifyMalformedResponseError("Spotify returned a malformed token response.") from error

        if not access_token:
            raise SpotifyMalformedResponseError("Spotify token response did not include an access token.")

        self._access_token = access_token
        # Keep a small buffer so normal requests do not race the token expiry.
        self._token_expires_at = time.time() + max(expires_in - 60, 0)
        return self._access_token

    def _parse_artist(self, artist: Dict[str, Any]) -> ArtistMetadata:
        try:
            spotify_url = artist["external_urls"]["spotify"]
            images = artist.get("images") or []
            genres = artist.get("genres") or []
            popularity = artist.get("popularity")

            if not isinstance(genres, list):
                raise SpotifyMalformedResponseError("Spotify artist genres were not returned as a list.")

            if popularity is not None and not isinstance(popularity, int):
                raise SpotifyMalformedResponseError("Spotify artist popularity was not returned as a number.")

            return ArtistMetadata(
                artist_name=artist["name"],
                genres=genres,
                popularity=popularity,
                spotify_url=spotify_url,
                image_url=images[0]["url"] if images else None,
            )
        except (KeyError, TypeError, ValueError) as error:
            raise SpotifyMalformedResponseError("Spotify returned malformed artist metadata.") from error

    def _clear_token(self) -> None:
        self._access_token = None
        self._token_expires_at = 0.0

    def _normalize_artist_name(self, value: str) -> str:
        ascii_value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
        return re.sub(r"[^a-z0-9]+", "", ascii_value.lower())


# TODO: Replace process-local token caching with a shared cache when multiple
# API workers or deployments are introduced.
# TODO: Persist normalized artist metadata once database integration begins.
# TODO: Add genre analytics on top of stored artist and genre metadata.
spotify_service = SpotifyService()
