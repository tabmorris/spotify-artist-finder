from fastapi import APIRouter, HTTPException, Path, status

from app.models.spotify import ArtistMetadata
from app.services.spotify import (
    SpotifyApiError,
    SpotifyAuthError,
    SpotifyMalformedResponseError,
    SpotifyNotFoundError,
    spotify_service,
)


router = APIRouter(prefix="/spotify", tags=["spotify"])


@router.get("/artist/{artist_name}", response_model=ArtistMetadata)
async def get_artist_metadata(
    artist_name: str = Path(..., min_length=1, description="Artist name to search on Spotify"),
):
    try:
        return await spotify_service.search_artist(artist_name)
    except SpotifyAuthError as error:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(error),
        ) from error
    except SpotifyNotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error
    except SpotifyMalformedResponseError as error:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=str(error),
        ) from error
    except SpotifyApiError as error:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=str(error),
        ) from error
