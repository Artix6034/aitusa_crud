from datetime import datetime
from typing import Optional
from pydantic import BaseModel
from events.model import EventStatus

class EventCreate(BaseModel):
    title: str
    location: str
    description: str
    capacity: int
    status: EventStatus
    starts_at: datetime

class EventOut(EventCreate):
    id: int

class EventUpdate(BaseModel):
    title: Optional[str] = None
    location: Optional[str] = None
    description: Optional[str] = None
    capacity: Optional[int] = None
    status: Optional[EventStatus] = None
    starts_at: Optional[datetime] = None
