from sqlalchemy import Column, String, TIMESTAMP, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID, INET, JSONB
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import datetime
import uuid


class Server(Base):
    __tablename__ = "servers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    server_tag = Column(String, nullable=False)

    ip_address = Column(INET, nullable=False)
    hostname = Column(String)

    ssh_username = Column(String)
    ssh_key_path = Column(String)
    ssh_password_encrypted = Column(Text)

    additional_components = Column(JSONB)

    created_at = Column(TIMESTAMP, default=datetime.utcnow)
    updated_at = Column(TIMESTAMP, default=datetime.utcnow)

    user = relationship("User", back_populates="servers")
