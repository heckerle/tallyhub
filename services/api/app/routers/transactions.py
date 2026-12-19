"""CRUD endpoints for transactions, nested under the account they belong to."""

from datetime import date
from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, status
from sqlalchemy import select

from app.deps import CurrentUser, DbSession
from app.models import Transaction
from app.routers.accounts import get_owned_account
from app.schemas import TransactionCreate, TransactionRead, TransactionUpdate

router = APIRouter(prefix="/accounts/{account_id}/transactions", tags=["transactions"])

# Fields that may be explicitly cleared with null in a PATCH; all others are NOT NULL.
NULLABLE_FIELDS = {"category"}


def get_owned_transaction(
    account_id: int, transaction_id: int, user: CurrentUser, db: DbSession
) -> Transaction:
    account = get_owned_account(account_id, user, db)
    transaction = db.get(Transaction, transaction_id)
    if transaction is None or transaction.account_id != account.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Transaction not found")
    return transaction


@router.post("", response_model=TransactionRead, status_code=status.HTTP_201_CREATED)
def create_transaction(
    account_id: int, body: TransactionCreate, user: CurrentUser, db: DbSession
) -> Transaction:
    account = get_owned_account(account_id, user, db)
    transaction = Transaction(**body.model_dump(), account_id=account.id)
    db.add(transaction)
    db.commit()
    db.refresh(transaction)
    return transaction


@router.get("", response_model=list[TransactionRead])
def list_transactions(
    account_id: int,
    user: CurrentUser,
    db: DbSession,
    start: date | None = None,
    end: date | None = None,
    limit: Annotated[int, Query(ge=1, le=200)] = 50,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> list[Transaction]:
    """Newest first. `start` and `end` are inclusive dates."""
    account = get_owned_account(account_id, user, db)
    query = select(Transaction).where(Transaction.account_id == account.id)
    if start is not None:
        query = query.where(Transaction.occurred_on >= start)
    if end is not None:
        query = query.where(Transaction.occurred_on <= end)
    query = query.order_by(Transaction.occurred_on.desc(), Transaction.id.desc())
    return list(db.scalars(query.limit(limit).offset(offset)))


@router.get("/{transaction_id}", response_model=TransactionRead)
def read_transaction(
    account_id: int, transaction_id: int, user: CurrentUser, db: DbSession
) -> Transaction:
    return get_owned_transaction(account_id, transaction_id, user, db)


@router.patch("/{transaction_id}", response_model=TransactionRead)
def update_transaction(
    account_id: int,
    transaction_id: int,
    body: TransactionUpdate,
    user: CurrentUser,
    db: DbSession,
) -> Transaction:
    transaction = get_owned_transaction(account_id, transaction_id, user, db)
    for field, value in body.model_dump(exclude_unset=True).items():
        if value is None and field not in NULLABLE_FIELDS:
            continue
        setattr(transaction, field, value)
    db.commit()
    db.refresh(transaction)
    return transaction


@router.delete("/{transaction_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_transaction(
    account_id: int, transaction_id: int, user: CurrentUser, db: DbSession
) -> None:
    transaction = get_owned_transaction(account_id, transaction_id, user, db)
    db.delete(transaction)
    db.commit()
