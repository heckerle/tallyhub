"""Pydantic request and response models (the API's public shapes, separate from ORM models)."""

from datetime import date, datetime
from decimal import Decimal
from typing import Annotated

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.models import AccountType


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


class AccountCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    type: AccountType
    currency: str = Field(default="USD", pattern=r"^[A-Z]{3}$")


class AccountUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    type: AccountType | None = None
    currency: str | None = Field(default=None, pattern=r"^[A-Z]{3}$")


class AccountRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    type: AccountType
    currency: str
    created_at: datetime


# Amounts are signed: negative for money leaving an account. Decimals serialize as strings
# in JSON so clients never round them through binary floats.
Amount = Annotated[Decimal, Field(max_digits=12, decimal_places=2)]


class TransactionCreate(BaseModel):
    amount: Amount
    description: str = Field(min_length=1, max_length=255)
    category: str | None = Field(default=None, max_length=50)
    occurred_on: date


class TransactionUpdate(BaseModel):
    amount: Amount | None = None
    description: str | None = Field(default=None, min_length=1, max_length=255)
    category: str | None = Field(default=None, max_length=50)
    occurred_on: date | None = None


class TransactionRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    account_id: int
    amount: Decimal
    description: str
    category: str | None
    occurred_on: date
    created_at: datetime


class SnapshotCreate(BaseModel):
    # Defaults to today (server time) when omitted.
    as_of: date | None = None


class SnapshotRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    as_of: date
    total: Decimal
    created_at: datetime
