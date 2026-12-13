"""Entry point: creates the FastAPI app.

Run it locally with:  uvicorn app.main:app --reload
("app.main" is this file, ":app" is the variable below, --reload restarts on save.)

FastAPI generates OpenAPI docs from the code automatically:
  http://localhost:8000/docs   interactive Swagger UI
  http://localhost:8000/redoc  read-only reference
"""

from fastapi import FastAPI

from app.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Personal finance API: accounts, transactions and net-worth snapshots.",
)

# Routers get plugged in here, e.g.:
#   from app.routers import health
#   app.include_router(health.router)
