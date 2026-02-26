from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import select
from events.model import Event, EventStatus
from events.view import EventCreate, EventUpdate

def create_event(db: Session, payload: EventCreate) -> Event:
    event = Event(**payload.model_dump())
    db.add(event)
    db.commit()
    db.refresh(event)
    return event

def get_event(db: Session, event_id: int):
    return db.get(Event, event_id)

def list_events(db: Session, status: Optional[EventStatus], skip: int, limit: int) -> List[Event]:
    stmt = select(Event)
    if status is not None:
        stmt = stmt.where(Event.status == status)
    stmt = stmt.offset(skip).limit(limit)
    return db.execute(stmt).scalars().all()

def update_event(db: Session, event: Event, payload: EventUpdate):
    Patch = payload.model_dump(exclude_unset = True)
    for k, v in Patch.items():
        setattr(event, k, v)
    db.commit()
    db.refresh(event)
    return event

def delete_event(db: Session, event: Event):
    db.delete(event)
    db.commit()
