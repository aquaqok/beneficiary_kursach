from typing import List, Optional
from sqlmodel import Session, select
from app.db.session import get_session
from app.models.beneficiary import Beneficiary
from datetime import date

def add_beneficiary(snils: str, full_name: str, date_of_birth: date, address: str, department: str, position: str, worked_time_years: int = None, retirement_date: date = None) -> Optional[Beneficiary]:
    with get_session() as session:
        try:
            if session.exec(select(Beneficiary).where(Beneficiary.snils == snils)).first():
                print("СНИЛС уже существует!")
                return None

            beneficiary = Beneficiary(
                snils=snils,
                full_name=full_name,
                date_of_birth=date_of_birth,
                address=address,
                department=department,
                position=position,
                worked_time_years=worked_time_years,
                retirement_date=retirement_date
            )
            session.add(beneficiary)
            session.commit()
            session.refresh(beneficiary)
            return beneficiary
        except Exception as e:
            session.rollback()
            print(f"Ошибка при добавлении льготника: {e}")
            return None

def get_all_beneficiaries() -> List[Beneficiary]:
    with get_session() as session:
        return session.exec(select(Beneficiary)).all()

def get_beneficiary_by_snils(snils: str) -> Optional[Beneficiary]:
    with get_session() as session:
        return session.exec(select(Beneficiary).where(Beneficiary.snils == snils)).first()

def update_beneficiary(beneficiary_id: int, **kwargs) -> Optional[Beneficiary]:
    with get_session() as session:
        beneficiary = session.get(Beneficiary, beneficiary_id)
        if not beneficiary:
            return None
        for key, value in kwargs.items():
            setattr(beneficiary, key, value)
        session.add(beneficiary)
        session.commit()
        session.refresh(beneficiary)
        return beneficiary

def delete_beneficiary(beneficiary_id: int) -> bool:
    with get_session() as session:
        beneficiary = session.get(Beneficiary, beneficiary_id)
        if not beneficiary:
            return False
        session.delete(beneficiary)
        session.commit()
        return True