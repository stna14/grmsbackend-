from sqlalchemy import Column, String, DateTime, Boolean, Enum
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship
from app.core.database import Base
import uuid
from datetime import datetime
import enum

class UserRole(str, enum.Enum):
    ADMIN = "ADMIN"
    EMPLOYER = "EMPLOYER"
    EMPLOYEE = "EMPLOYEE"

class AccountStatus(str, enum.Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    SUSPENDED = "SUSPENDED"
    DELETED = "DELETED"

class User(Base):
    __tablename__ = "guard_users"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String(255), unique=True, nullable=True)
    phone = Column(String(30), unique=True, nullable=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(Enum(UserRole), nullable=False)
    account_status = Column(Enum(AccountStatus), default=AccountStatus.ACTIVE)
    email_verified = Column(Boolean, default=False)
    phone_verified = Column(Boolean, default=False)
    notifications_enabled = Column(Boolean, default=True, nullable=False)
    notify_new_jobs = Column(Boolean, default=True, nullable=False)
    notify_application_updates = Column(Boolean, default=True, nullable=False)
    notify_messages = Column(Boolean, default=True, nullable=False)
    notify_payment = Column(Boolean, default=True, nullable=False)
    last_login_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships with explicit foreign keys
    employee_profile = relationship(
        "EmployeeProfile",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
        foreign_keys="EmployeeProfile.user_id"   # use string reference
    )

    employer_profile = relationship(
        "EmployerProfile",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan",
        foreign_keys="EmployerProfile.user_id"   # ✅ explicit
    )

    def is_admin(self) -> bool:
        return self.role == UserRole.ADMIN

    def is_employer(self) -> bool:
        return self.role == UserRole.EMPLOYER

    def is_employee(self) -> bool:
        return self.role == UserRole.EMPLOYEE

    def is_active(self) -> bool:
        return self.account_status == AccountStatus.ACTIVE

    def is_deleted(self) -> bool:
        return self.account_status == AccountStatus.DELETED