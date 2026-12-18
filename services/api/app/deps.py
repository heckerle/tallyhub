"""Shared FastAPI dependencies."""

from fastapi.security import OAuth2PasswordBearer

# tokenUrl points Swagger UI's "Authorize" button at the login endpoint.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")
