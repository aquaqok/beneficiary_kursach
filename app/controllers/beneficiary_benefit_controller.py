from typing import List, Optional
from sqlmodel import Session, select
from app.db.session import get_session
from app.models.beneficiary import Beneficiary
from app.models.benefit import Benefit
from app.models.beneficiary_benefit import BeneficiaryBenefit
from datetime import date

def assign_benefit_to_beneficiary(beneficiary_id: int, benefit_id: int, period_start: date, period_end: Optional[date] = None) -> Optional[BeneficiaryBenefit]:
    with get_session() as session:
        try:
            beneficiary = session.get(Beneficiary, beneficiary_id)
            benefit = session.get(Benefit, benefit_id)

            if not beneficiary or not benefit:
                print("Льготник или льгота не найдены!")
                return None

            existing = session.exec(
                select(BeneficiaryBenefit).where(
                    BeneficiaryBenefit.beneficiary_id == beneficiary_id,
                    BeneficiaryBenefit.benefit_id == benefit_id,
                    BeneficiaryBenefit.period_start == period_start
                )
            ).first()

            if existing:
                print("Такая запись уже существует!")
                return None

            bb = BeneficiaryBenefit(
                beneficiary_id=beneficiary_id,
                benefit_id=benefit_id,
                period_start=period_start,
                period_end=period_end
            )
            session.add(bb)
            session.commit()
            session.refresh(bb)
            return bb
        except Exception as e:
            session.rollback()
            print(f"Ошибка при назначении льготы: {e}")
            return None

def get_benefits_for_beneficiary(beneficiary_id: int) -> List[BeneficiaryBenefit]:
    with get_session() as session:
        return session.exec(
            select(BeneficiaryBenefit).where(BeneficiaryBenefit.beneficiary_id == beneficiary_id)
        ).all()