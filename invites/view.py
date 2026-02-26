from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict

from invites.model import InviteStatus


class InviteCreate(BaseModel):
    event_id: int
    member_id: int


class InviteUpdate(BaseModel):
    status: Optional[InviteStatus] = None


class InviteOut(BaseModel):
    id: int
    event_id: int
    member_id: int
    status: InviteStatus
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)