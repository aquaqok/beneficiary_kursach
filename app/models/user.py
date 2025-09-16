from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

class User(SQLModel, table=True):
    __tablename__ = "users"

    user_id: int = Field(primary_key=True)
    username: str = Field(index=True, unique=True)
    password_hash: str
    full_name: str
    email: Optional[str] = None
    role: str = Field(default="external")  # admin, beneficiary, external
    created_at: Optional[datetime] = None
    is_active: bool = True

    # Связи
    beneficiary: Optional["Beneficiary"] = Relationship(back_populates="user")
    issued_certificates: list["IssuedCertificate"] = Relationship(back_populates="issuer")