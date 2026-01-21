from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker , Session
from app.core.config import DATABASE_URL
from app.models.base import Base
from typing import Generator
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(bind=engine)

def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def test_db_connection():
    with engine.connect() as conn:
        return conn.execute(text("SELECT 1")).scalar()
