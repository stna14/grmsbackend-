from sqlalchemy import Column, String, DateTime, Boolean
from sqlalchemy.dialects.mysql import CHAR
from app.core.database import Base
import uuid
from datetime import datetime, timedelta
import random

class PendingRegistration(Base):
    __tablename__ = "guard_pending_registrations"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String(255), unique=True, nullable=False, index=True)
    phone = Column(String(30), unique=True, nullable=False)   # full number with +
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), nullable=False)  # ADMIN, EMPLOYER, EMPLOYEE
    phone_country_code = Column(String(4), nullable=False)
    phone_number = Column(String(15), nullable=False)

    code = Column(String(10), nullable=False)   # 6-digit OTP
    expires_at = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    def is_expired(self) -> bool:
        return datetime.utcnow() > self.expires_at

    @staticmethod
    def generate_code() -> str:
        return ''.join(random.choices('0123456789', k=6))