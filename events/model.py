from datetime import datetime
from enum import Enum
from sqlalchemy import Integer, String, DateTime, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column
from db import Base

class EventStatus(str, Enum):
    draft = "draft"
    published = "published"
    cancelled = "cancelled"

class Event(Base):
    __tablename__ = "events"

    id: Mapped[int] = mapped_column(Integer, primary_key = True)
    title: Mapped[str] = mapped_column(String(100))
    location: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(String(2000))
    capacity: Mapped[int] = mapped_column(Integer)
    status: Mapped[EventStatus] = mapped_column(SAEnum(EventStatus, name = "event_status"),default = EventStatus.draft)
    starts_at: Mapped[datetime] = mapped_column(DateTime)