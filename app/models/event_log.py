from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field

class EventLog(SQLModel, table=True):
    __tablename__ = "event_logs"

    event_id: int = Field(primary_key=True)
    user_id: Optional[int] = Field(foreign_key="users.user_id")
    action: str
    details: Optional[str] = None
    event_timestamp: datetime = Field(default_factory=datetime.now)
    ip_address: Optional[str] = None