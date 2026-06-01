from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routes import health, spotify


app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(spotify.router)


@app.get("/")
def read_root():
    return {
        "message": "Spotify Genre Metadata API is running",
        "health_url": "/health",
        "artist_search_url": "/spotify/artist/{artist_name}",
    }
