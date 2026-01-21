from sqlalchemy import Column, String, TIMESTAMP
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import datetime


class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True)          # Clerk user_id
    email = Column(String, unique=True, nullable=False)
    username = Column(String)

    created_at = Column(TIMESTAMP, default=datetime.utcnow)
    updated_at = Column(TIMESTAMP, default=datetime.utcnow)

    servers = relationship(
        "Server",
        back_populates="user",
        cascade="all, delete"
    )
