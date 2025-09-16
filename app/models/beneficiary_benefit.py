from datetime import date, datetime
from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

class BeneficiaryBenefit(SQLModel, table=True):
    __tablename__ = "beneficiary_benefits"  # Важно!

    id: int = Field(primary_key=True)
    beneficiary_id: int = Field(foreign_key="beneficiaries.beneficiary_id")
    benefit_id: int = Field(foreign_key="benefits.benefit_id")
    period_start: date
    period_end: Optional[date] = None
    created_at: Optional[datetime] = None

    # Связи
    beneficiary: Optional["Beneficiary"] = Relationship(back_populates="benefits")
    benefit: Optional["Benefit"] = Relationship(back_populates="beneficiary_benefits")