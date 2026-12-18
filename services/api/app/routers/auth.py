"""Registration, login and the current-user endpoint."""

from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["auth"])
