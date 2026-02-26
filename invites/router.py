from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from db import get_db
from invites.model import InviteStatus
from invites.view import InviteCreate, InviteOut, InviteUpdate
from invites import crud

router = APIRouter(prefix="/invites", tags=["invites"])


@router.post("/", response_model=InviteOut, status_code=201)
def create_invite(payload: InviteCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_invite(db, payload)
    except ValueError as e:
        code = str(e)
        if code == "event_not_found":
            raise HTTPException(status_code=404, detail="event not found")
        if code == "member_not_found":
            raise HTTPException(status_code=404, detail="member not found")
        if code == "invite_already_exists":
            raise HTTPException(status_code=409, detail="invite already exists")
        if code == "event_full":
            raise HTTPException(status_code=409, detail="event is full")
        raise


@router.get("/", response_model=list[InviteOut])
def list_invites(
    status: Optional[InviteStatus] = None,
    event_id: Optional[int] = None,
    member_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
):
    if skip < 0 or limit < 1:
        raise HTTPException(status_code=400, detail="invalid skip or limit")
    return crud.list_invites(db, status=status, event_id=event_id, member_id=member_id, skip=skip, limit=limit)


@router.get("/{invite_id}", response_model=InviteOut)
def get_invite(invite_id: int, db: Session = Depends(get_db)):
    invite = crud.get_invite(db, invite_id)
    if not invite:
        raise HTTPException(status_code=404, detail="invite not found")
    return invite


@router.patch("/{invite_id}", response_model=InviteOut)
def update_invite(invite_id: int, payload: InviteUpdate, db: Session = Depends(get_db)):
    invite = crud.get_invite(db, invite_id)
    if not invite:
        raise HTTPException(status_code=404, detail="invite not found")
    try:
        return crud.update_invite(db, invite, payload)
    except ValueError as e:
        code = str(e)
        if code == "event_full":
            raise HTTPException(status_code=409, detail="event is full")
        if code == "event_not_found":
            raise HTTPException(status_code=404, detail="event not found")
        raise


@router.delete("/{invite_id}", status_code=204)
def delete_invite(invite_id: int, db: Session = Depends(get_db)):
    invite = crud.get_invite(db, invite_id)
    if not invite:
        raise HTTPException(status_code=404, detail="invite not found")
    crud.delete_invite(db, invite)
    return None