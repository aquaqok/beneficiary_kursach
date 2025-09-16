from typing import List, Optional
from sqlmodel import Session, select
from app.db.session import get_session
from app.models.beneficiary import Beneficiary
from app.models.issued_certificate import IssuedCertificate
from datetime import date

def issue_certificate(beneficiary_id: int, certificate_type: str, notes: str = None, issued_by: int = None) -> Optional[IssuedCertificate]:
    with get_session() as session:
        try:
            if not session.get(Beneficiary, beneficiary_id):
                print("Льготник не найден!")
                return None

            cert = IssuedCertificate(
                beneficiary_id=beneficiary_id,
                certificate_type=certificate_type,
                issue_date=date.today(),
                notes=notes,
                issued_by=issued_by
            )
            session.add(cert)
            session.commit()
            session.refresh(cert)
            return cert
        except Exception as e:
            session.rollback()
            print(f"Ошибка при выдаче справки: {e}")
            return None

def get_all_certificates() -> List[IssuedCertificate]:
    with get_session() as session:
        return session.exec(select(IssuedCertificate)).all()

def get_certificates_by_beneficiary(beneficiary_id: int) -> List[IssuedCertificate]:
    with get_session() as session:
        return session.exec(
            select(IssuedCertificate).where(IssuedCertificate.beneficiary_id == beneficiary_id)
        ).all()