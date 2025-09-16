from typing import List, Optional
from sqlmodel import Session, select
from app.db.session import get_session
from app.models.benefit import Benefit

def add_benefit(name: str, description: str = None, legal_basis: str = None) -> Optional[Benefit]:
    with get_session() as session:
        try:
            if session.exec(select(Benefit).where(Benefit.benefit_name == name)).first():
                print("Льгота уже существует!")
                return None

            benefit = Benefit(
                benefit_name=name,
                description=description,
                legal_basis=legal_basis
            )
            session.add(benefit)
            session.commit()
            session.refresh(benefit)
            return benefit
        except Exception as e:
            session.rollback()
            print(f"Ошибка при добавлении льготы: {e}")
            return None

def get_all_benefits() -> List[Benefit]:
    with get_session() as session:
        return session.exec(select(Benefit)).all()

def get_benefit_by_id(benefit_id: int) -> Optional[Benefit]:
    with get_session() as session:
        return session.get(Benefit, benefit_id)