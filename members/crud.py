from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import select
from members.model import Member, MemberRole
from members.view import MemberCreate, MemberUpdate

def create_member(db: Session, payload: MemberCreate):
    member = Member(**payload.model_dump())
    db.add(member)
    db.commit()
    db.refresh(member)
    return member

def get_member(db: Session, member_id: int):
    return db.get(Member, member_id)

def list_members(db: Session, role: Optional[MemberRole], limit: int, skip: int):
    stmt = select(Member)
    if status is not None:
        stmt = stmt.where(Event.status == status)
    stmt = stmt.offset(skip).limit(limit)
    return db.execute(stmt).scalars().all()    

def update_member(db: Session,member: Member, payload: MemberUpdate):
    patch = payload.model_dump(exclude_unset = True)
    for k, v in patch.items():
        setattr(member, k, v)
    db.commit()
    db.refresh(member)
    return member

def delete_member(db: Session, member : Member):
    db.delete(member)
    db.commit()
