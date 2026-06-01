from typing import List, Optional

from pydantic import BaseModel, Field, HttpUrl


class ArtistMetadata(BaseModel):
    artist_name: str
    genres: List[str] = Field(default_factory=list)
    popularity: Optional[int] = None
    spotify_url: HttpUrl
    image_url: Optional[HttpUrl] = None
