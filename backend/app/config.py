from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Spotify Genre Metadata API"
    app_env: str = "development"
    frontend_origin: str = "http://localhost:5173"
    spotify_client_id: str = ""
    spotify_client_secret: str = ""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()

