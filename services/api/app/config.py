"""Application settings, loaded from environment variables (and `.env` locally)."""

from functools import lru_cache
from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

# The repo root locally. Container images hold only the service, so the path is shallower there
# and indexing parents[3] directly would raise IndexError.
SEARCH_DIRS = Path(__file__).resolve().parents[:4]


class Settings(BaseSettings):
    # The shared .env lives at the repo root (next to docker-compose.yml), so commands run
    # from services/api still pick it up. Real environment variables always take precedence.
    model_config = SettingsConfigDict(env_file=(SEARCH_DIRS[-1] / ".env", ".env"), extra="ignore")

    app_name: str = "TallyHub API"
    environment: str = "local"
    database_url: str = "postgresql+psycopg://tallyhub:tallyhub@localhost:5432/tallyhub"

    # JWT signing. The default only exists so local runs and tests work without a .env;
    # every deployed environment must set its own JWT_SECRET_KEY.
    jwt_secret_key: SecretStr = SecretStr("dev-only-insecure-key-change-me-0123456789")
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30


@lru_cache
def get_settings() -> Settings:
    # Cached so the environment is parsed once per process.
    return Settings()
