"""Net-worth snapshots: the sum of a user's transactions across all accounts on a date."""

from datetime import date
from decimal import Decimal

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError

from app.deps import CurrentUser, DbSession
from app.models import Account, NetWorthSnapshot, Transaction
from app.schemas import SnapshotCreate, SnapshotRead

router = APIRouter(prefix="/snapshots", tags=["snapshots"])


@router.post("", response_model=SnapshotRead, status_code=status.HTTP_201_CREATED)
def create_snapshot(body: SnapshotCreate, user: CurrentUser, db: DbSession) -> NetWorthSnapshot:
    as_of = body.as_of or date.today()
    total = db.scalar(
        select(func.coalesce(func.sum(Transaction.amount), Decimal("0")))
        .join(Account)
        .where(Account.user_id == user.id, Transaction.occurred_on <= as_of)
    )
    snapshot = NetWorthSnapshot(user_id=user.id, as_of=as_of, total=total)
    db.add(snapshot)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status.HTTP_409_CONFLICT, f"A snapshot for {as_of} already exists"
        ) from None
    db.refresh(snapshot)
    return snapshot


@router.get("", response_model=list[SnapshotRead])
def list_snapshots(user: CurrentUser, db: DbSession) -> list[NetWorthSnapshot]:
    """Oldest first, for charting net worth over time."""
    query = (
        select(NetWorthSnapshot)
        .where(NetWorthSnapshot.user_id == user.id)
        .order_by(NetWorthSnapshot.as_of)
    )
    return list(db.scalars(query))


@router.delete("/{snapshot_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_snapshot(snapshot_id: int, user: CurrentUser, db: DbSession) -> None:
    snapshot = db.get(NetWorthSnapshot, snapshot_id)
    if snapshot is None or snapshot.user_id != user.id:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Snapshot not found")
    db.delete(snapshot)
    db.commit()
