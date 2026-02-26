from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from db import get_db
from members.view import MemberCreate, MemberOut, MemberUpdate
from members.model import Member, MemberRole
from members import crud

router = APIRouter(prefix = "/members", tags = ["members"])

@router.post("/", response_model = MemberOut, status_code = 201)
def create_member(payload: MemberCreate, db: Session = Depends(get_db)):
    return crud.create_member(db, payload)

@router.get("/{model_id}", response_model = MemberOut, status_code = 201)
def get_member(member_id: int, db: Session = Depends(get_db)):
    member = crud.get_member(db, member_id)
    if member == None:
        raise HTTPException(status_code = 404, detail = "member not found")
    return member

@router.get("/", response_model = List[MemberOut], status_code = 201)
def list_members(db: Session = Depends(get_db), role: Optional[MemberRole] = None, skip: int = 0, limit: int = 20):
    if skip < 0 or limit < 1:
        raise HTTPException(status_code=400, detail = "invalid skip or limit")
    stmt = select(Member)
    if role is not None:
        stmt = stmt.where(Member.role == role)
    return db.execute(stmt.offset(skip).limit(limit)).scalars().all()

@router.patch("/{member_id}", response_model = MemberOut)
def update_member( member_id: int, payload: MemberUpdate, db: Session = Depends(get_db)):
    member = crud.get_member(db, member_id)
    if member == None:
        raise HTTPException(status_code=404, detail = "member not found")
    return crud.update_member(db, member, payload)

@router.delete("/{member_id}")
def delete_member(member_id: int, db: Session = Depends(get_db)):
    member = crud.get_member(db, member_id)
    if member == None:
        raise HTTPException(status_code = 404, detail = "member not found")
    return crud.delete_member(db, member)