from sqlalchemy import Column, String, DateTime, Enum, ForeignKey
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship
from app.core.database import Base
import uuid
from datetime import datetime, timedelta
import enum
import random


class ChangeType(str, enum.Enum):
    EMAIL = "email"
    PHONE = "phone"


class PendingProfileChange(Base):
    __tablename__ = "guard_pending_profile_changes"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(CHAR(36), ForeignKey("guard_users.id", ondelete="CASCADE"), nullable=False)
    change_type = Column(Enum(ChangeType), nullable=False)
    new_value = Column(String(255), nullable=False)
    code = Column(String(10), nullable=False)
    expires_at = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User")

    @staticmethod
    def generate_code() -> str:
        return f"{random.randint(100000, 999999)}"

    def is_expired(self) -> bool:
        return datetime.utcnow() > self.expires_at