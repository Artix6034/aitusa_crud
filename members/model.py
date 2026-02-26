from datetime import datetime
from enum import Enum
from sqlalchemy import Integer, String, DateTime
from sqlalchemy import Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column
from db import Base

class MemberRole(str, Enum):
    member = "member"
    event_manager = "event_manager"
    vice_president = "vice_president"
    president = "president" 

class Member(Base):
    __tablename__ = "members"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(20))
    surname: Mapped[str] = mapped_column(String(20))
    age: Mapped[int] = mapped_column(Integer)
    role: Mapped[MemberRole] = mapped_column(SAEnum(MemberRole, name = "member_role"),default = MemberRole.member)



