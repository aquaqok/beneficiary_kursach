from typing import Optional
from sqlmodel import Session, select
from app.db.session import get_session
from app.models.user import User
import hashlib

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username: str, password: str, full_name: str, email: str = None, role: str = "beneficiary"):
    with get_session() as session:
        try:
            if session.exec(select(User).where(User.username == username)).first():
                print("Логин уже занят!")
                return None

            password_hash = hash_password(password)
            user = User(
                username=username,
                password_hash=password_hash,
                full_name=full_name,
                email=email,
                role=role
            )
            session.add(user)
            session.commit()
            session.refresh(user)
            return user
        except Exception as e:
            session.rollback()
            print(f"Ошибка при регистрации: {e}")
            return None

def login_user(username: str, password: str) -> Optional[User]:
    password_hash = hash_password(password)
    with get_session() as session:
        user = session.exec(
            select(User).where(User.username == username, User.password_hash == password_hash, User.is_active == True)
        ).first()
        return user