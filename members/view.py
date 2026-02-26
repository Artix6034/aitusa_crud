from datetime import datetime
from pydantic import BaseModel
from members.model import Member, MemberRole
from typing import Optional

class MemberCreate(BaseModel):
    name: str
    surname: str
    age : int
    role: MemberRole

class MemberOut(MemberCreate):
    id : int

class MemberUpdate(BaseModel):
    name: Optional[str] = None
    surname: Optional[str] = None
    age: Optional[int] = None
    role: Optional[MemberRole] = None
