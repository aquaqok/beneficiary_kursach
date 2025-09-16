from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship

class Benefit(SQLModel, table=True):
    __tablename__ = "benefits"

    benefit_id: int = Field(primary_key=True)
    benefit_name: str = Field(unique=True)
    description: Optional[str] = None
    legal_basis: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    # Связь
    beneficiary_benefits: List["BeneficiaryBenefit"] = Relationship(back_populates="benefit")