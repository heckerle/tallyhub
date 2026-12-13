"""App settings, read from environment variables.

We never hard-code things like database passwords. pydantic-settings looks for
each field below as an environment variable (DATABASE_URL, APP_NAME, ...) and,
for local development, also in a .env file. If a value is missing it uses the
default here; if a value has the wrong type it fails at startup, not mid-request.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "TallyHub API"
    environment: str = "local"
    # Not used yet: SQLAlchemy will read this when we add the database layer.
    database_url: str = "postgresql+psycopg://tallyhub:tallyhub@localhost:5432/tallyhub"


@lru_cache
def get_settings() -> Settings:
    """Build Settings once and reuse it (lru_cache remembers the result)."""
    return Settings()
