"""Application settings, loaded from environment variables (and `.env` locally)."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "TallyHub API"
    environment: str = "local"
    # Reserved for the database layer; not read anywhere yet.
    database_url: str = "postgresql+psycopg://tallyhub:tallyhub@localhost:5432/tallyhub"


@lru_cache
def get_settings() -> Settings:
    # Cached so the environment is parsed once per process.
    return Settings()
