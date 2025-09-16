from typing import List, Optional
from sqlmodel import Session, select
from app.db.session import get_session
from app.models.event_log import EventLog

def log_event(user_id: int, action: str, details: str = None, ip_address: str = None) -> Optional[EventLog]:
    with get_session() as session:
        try:
            event = EventLog(
                user_id=user_id,
                action=action,
                details=details,
                ip_address=ip_address
            )
            session.add(event)
            session.commit()
            session.refresh(event)
            return event
        except Exception as e:
            session.rollback()
            print(f"Ошибка логирования: {e}")
            return None

def get_all_events() -> List[EventLog]:
    with get_session() as session:
        return session.exec(select(EventLog)).all()