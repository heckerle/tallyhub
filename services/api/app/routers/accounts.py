"""CRUD endpoints for the current user's accounts."""

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.deps import CurrentUser, DbSession
from app.models import Account
from app.schemas import AccountCreate, AccountRead, AccountUpdate

router = APIRouter(prefix="/accounts", tags=["accounts"])


def get_owned_account(account_id: int, user: CurrentUser, db: DbSession) -> Account:
    account = db.get(Account, account_id)
    # 404 rather than 403 for other users' accounts, so ids can't be probed.
    if account is None or account.user_id != user.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Account not found")
    return account


@router.post("", response_model=AccountRead, status_code=status.HTTP_201_CREATED)
def create_account(body: AccountCreate, user: CurrentUser, db: DbSession) -> Account:
    account = Account(**body.model_dump(), user_id=user.id)
    db.add(account)
    db.commit()
    db.refresh(account)
    return account


@router.get("", response_model=list[AccountRead])
def list_accounts(user: CurrentUser, db: DbSession) -> list[Account]:
    return list(db.scalars(select(Account).where(Account.user_id == user.id).order_by(Account.id)))


@router.get("/{account_id}", response_model=AccountRead)
def read_account(account_id: int, user: CurrentUser, db: DbSession) -> Account:
    return get_owned_account(account_id, user, db)


@router.patch("/{account_id}", response_model=AccountRead)
def update_account(
    account_id: int, body: AccountUpdate, user: CurrentUser, db: DbSession
) -> Account:
    account = get_owned_account(account_id, user, db)
    for field, value in body.model_dump(exclude_unset=True, exclude_none=True).items():
        setattr(account, field, value)
    db.commit()
    db.refresh(account)
    return account


@router.delete("/{account_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_account(account_id: int, user: CurrentUser, db: DbSession) -> None:
    account = get_owned_account(account_id, user, db)
    db.delete(account)
    db.commit()
