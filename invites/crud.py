from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from events.model import Event
from members.model import Member
from invites.model import Invite, InviteStatus
from invites.view import InviteCreate, InviteUpdate


def _ensure_event_member_exist(db: Session, event_id: int, member_id: int):
    event = db.get(Event, event_id)
    if not event:
        return None, None
    member = db.get(Member, member_id)
    if not member:
        return event, None
    return event, member


def _count_reserved(db: Session, event_id: int) -> int:
    stmt = (
        select(func.count(Invite.id))
        .where(
            Invite.event_id == event_id,
            Invite.status.in_([InviteStatus.pending, InviteStatus.accepted]),
        )
    )
    return int(db.execute(stmt).scalar_one())


def create_invite(db: Session, payload: InviteCreate) -> Invite:
    event, member = _ensure_event_member_exist(db, payload.event_id, payload.member_id)
    if not event:
        raise ValueError("event_not_found")
    if not member:
        raise ValueError("member_not_found")

    dup_stmt = select(Invite).where(
        Invite.event_id == payload.event_id,
        Invite.member_id == payload.member_id,
    )
    if db.execute(dup_stmt).scalar_one_or_none():
        raise ValueError("invite_already_exists")

    reserved = _count_reserved(db, payload.event_id)
    if reserved >= event.capacity:
        raise ValueError("event_full")

    invite = Invite(event_id=payload.event_id, member_id=payload.member_id)
    db.add(invite)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ValueError("invite_already_exists")
    db.refresh(invite)
    return invite


def get_invite(db: Session, invite_id: int) -> Invite | None:
    return db.get(Invite, invite_id)


def list_invites(
    db: Session,
    status: InviteStatus | None = None,
    event_id: int | None = None,
    member_id: int | None = None,
    skip: int = 0,
    limit: int = 20,
) -> list[Invite]:
    stmt = select(Invite)

    if status is not None:
        stmt = stmt.where(Invite.status == status)
    if event_id is not None:
        stmt = stmt.where(Invite.event_id == event_id)
    if member_id is not None:
        stmt = stmt.where(Invite.member_id == member_id)

    stmt = stmt.order_by(Invite.id.desc()).offset(skip).limit(limit)
    return list(db.execute(stmt).scalars().all())


def update_invite(db: Session, invite: Invite, payload: InviteUpdate) -> Invite:
    patch = payload.model_dump(exclude_unset=True)

    if patch.get("status") == InviteStatus.accepted:
        event = db.get(Event, invite.event_id)
        if not event:
            raise ValueError("event_not_found")
        reserved = _count_reserved(db, invite.event_id)
        will_add_slot = invite.status in [InviteStatus.declined, InviteStatus.cancelled]
        if will_add_slot and reserved >= event.capacity:
            raise ValueError("event_full")

    for k, v in patch.items():
        setattr(invite, k, v)

    db.commit()
    db.refresh(invite)
    return invite


def delete_invite(db: Session, invite: Invite) -> None:
    db.delete(invite)
    db.commit()