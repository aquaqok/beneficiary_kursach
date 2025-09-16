from sqlmodel import Session
from app.db.database import engine

def get_session():
    return Session(engine)