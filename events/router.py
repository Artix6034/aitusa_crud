from typing import Optional, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from db import get_db
from events.model import EventStatus, Event
from events.view import EventCreate, EventUpdate, EventOut
from events import crud

router = APIRouter(prefix="/events", tags=["events"])

@router.post("/", response_model = EventOut, status_code = 201)
def create_event(payload: EventCreate, db: Session = Depends(get_db)):
    return crud.create_event(db, payload)


@router.get("/{event_id}", response_model = EventOut)
def get_event(event_id: int, db: Session = Depends(get_db)):
    event = crud.get_event(db, event_id)
    if event == None:
        raise HTTPException(status_code = 404, detail = "event not found")
    return event

@router.get("/", response_model=List[EventOut])
def list_events(
    status: Optional[EventStatus] = None,
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db),
):
    if skip < 0 or limit < 1:
        raise HTTPException(status_code=400, detail="invalid skip or limit")

    stmt = select(Event)
    if status is not None:
        stmt = stmt.where(Event.status == status)

    return db.execute(stmt.offset(skip).limit(limit)).scalars().all()


@router.patch("/{event_id}", response_model = EventOut)
def update_event(event_id: int, payload: EventUpdate, db: Session = Depends(get_db)):
    event = crud.get_event(db, event_id)
    if event == None:
        raise HTTPException(status_code = 404, detail = "event not found")
    return crud.update_event(db, event, payload)

@router.delete("/{event_id}")
def delete_event(event_id: int, db: Session = Depends(get_db)):
    event = crud.get_event(db, event_id)
    if event == None:
        raise HTTPException(status_code = 404, detail = "event not found")
    return crud.delete_event(db, event)
