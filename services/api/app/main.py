"""FastAPI application entry point. Run with `uvicorn app.main:app`."""

from fastapi import FastAPI

from app.config import get_settings
from app.routers import accounts, auth, health, snapshots, transactions

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Personal finance API: accounts, transactions and net-worth snapshots.",
)

app.include_router(health.router)
app.include_router(auth.router)
app.include_router(accounts.router)
app.include_router(transactions.router)
app.include_router(snapshots.router)
