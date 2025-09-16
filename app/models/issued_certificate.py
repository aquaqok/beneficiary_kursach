from datetime import date, datetime
from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

class IssuedCertificate(SQLModel, table=True):
    __tablename__ = "issued_certificates"

    certificate_id: int = Field(primary_key=True)
    beneficiary_id: int = Field(foreign_key="beneficiaries.beneficiary_id")
    certificate_type: str
    issue_date: date = Field(default_factory=date.today)
    issued_by: Optional[int] = Field(foreign_key="users.user_id")
    notes: Optional[str] = None
    created_at: Optional[datetime] = None

    # Связи
    beneficiary: Optional["Beneficiary"] = Relationship(back_populates="certificates")
    issuer: Optional["User"] = Relationship(back_populates="issued_certificates")