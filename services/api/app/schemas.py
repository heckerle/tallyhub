"""Pydantic request and response models (the API's public shapes, separate from ORM models)."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserCreate(BaseModel):
    email: EmailStr
    # 72 is bcrypt's input limit; kept as the cap so a later hasher change can't break logins.
    password: str = Field(min_length=8, max_length=72)


class UserRead(BaseModel):
    # from_attributes lets FastAPI build this straight from a User ORM object.
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    created_at: datetime


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
