"""Application settings, loaded from environment variables (and `.env` locally)."""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

REPO_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    # The shared .env lives at the repo root (next to docker-compose.yml), so commands run
    # from services/api still pick it up. Real environment variables always take precedence.
    model_config = SettingsConfigDict(env_file=(REPO_ROOT / ".env", ".env"), extra="ignore")

    app_name: str = "TallyHub API"
    environment: str = "local"
    database_url: str = "postgresql+psycopg://tallyhub:tallyhub@localhost:5432/tallyhub"


@lru_cache
def get_settings() -> Settings:
    # Cached so the environment is parsed once per process.
    return Settings()
