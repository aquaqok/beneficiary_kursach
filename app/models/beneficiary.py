from datetime import date, datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship

class Beneficiary(SQLModel, table=True):
    __tablename__ = "beneficiaries"

    beneficiary_id: int = Field(primary_key=True)
    user_id: Optional[int] = Field(foreign_key="users.user_id", nullable=True)
    snils: str = Field(unique=True)
    full_name: str
    date_of_birth: date  # Было str — исправлено
    address: str
    department: str
    position: str
    worked_time_years: Optional[int] = None
    retirement_date: Optional[date] = None  # Было str — исправлено
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    # Связи
    user: Optional["User"] = Relationship(back_populates="beneficiary")
    benefits: List["BeneficiaryBenefit"] = Relationship(back_populates="beneficiary")
    certificates: List["IssuedCertificate"] = Relationship(back_populates="beneficiary")