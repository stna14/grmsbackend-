from sqlalchemy import (
    Column,
    String,
    DateTime,
    Boolean,
    Enum,
    ForeignKey,
    Text,
    Date,
    DECIMAL,
    Integer,
    UniqueConstraint,
)
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship
from app.core.database import Base
import uuid
from datetime import datetime
import enum


class EmployeeRegistrationStatus(str, enum.Enum):
    DRAFT = "draft"
    SUBMITTED = "submitted"
    APPROVED = "approved"
    REJECTED = "rejected"


class EmployeeProfile(Base):
    __tablename__ = "guard_profiles"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(CHAR(36), ForeignKey("guard_users.id"), nullable=False, unique=True)
    employee_reference = Column(String(30), nullable=False, unique=True)
    registration_status = Column(
        Enum(
            EmployeeRegistrationStatus,
            values_callable=lambda enum_cls: [e.value for e in enum_cls],
        ),
        default=EmployeeRegistrationStatus.DRAFT,
    )
    verification_status = Column(String(40), default="pending")
    payment_status = Column(String(30), default="pending")
    profile_completion_percent = Column(DECIMAL(5, 2), default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", foreign_keys=[user_id])
    personal_info = relationship(
        "EmployeePersonalInformation",
        backref="profile",
        uselist=False,
        overlaps="employee"
    )
    identification = relationship(
        "EmployeeIdentification",
        backref="profile",
        uselist=False,
        overlaps="employee"
    )
    permit_info = relationship(
        "GuardPermit",
        backref="profile",
        uselist=False,
        overlaps="employee"
    )
    documents = relationship(
        "EmployeeDocument",
        backref="profile",
        overlaps="employee"
    )
class EmployeePersonalInformation(Base):
    __tablename__ = "guard_personal_information"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    employee_id = Column(CHAR(36), ForeignKey("guard_profiles.id"), nullable=False, unique=True)
    full_name = Column(String(255), nullable=False)
    gender = Column(String(30), nullable=True)
    date_of_birth = Column(Date, nullable=True)
    phone = Column(String(30), nullable=True)
    email = Column(String(255), nullable=True)
    country_id = Column(CHAR(36), ForeignKey("countries.id"), nullable=True)
    region_name = Column(String(150), nullable=True)
    physical_address = Column(Text, nullable=True)
    profile_photo_document_id = Column(String(500), nullable=True)
    years_of_experience = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    employee = relationship(
        "EmployeeProfile",
        foreign_keys=[employee_id],
        overlaps="personal_info,profile"
    )
    country = relationship("Country", foreign_keys=[country_id])


class EmployeeIdentification(Base):
    __tablename__ = "guard_identification"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    employee_id = Column(CHAR(36), ForeignKey("guard_profiles.id"), nullable=False, unique=True)
    id_type = Column(String(50), nullable=True)
    id_number = Column(String(100), nullable=True, unique=True)
    id_front_image = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    employee = relationship(
        "EmployeeProfile",
        foreign_keys=[employee_id],
        overlaps="identification,profile"
    )


class GuardPermit(Base):
    __tablename__ = "guard_permits"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    employee_id = Column(CHAR(36), ForeignKey("guard_profiles.id"), nullable=False, unique=True)
    has_permit = Column(Boolean, nullable=False, default=False)
    permit_number = Column(String(100), nullable=True, unique=True)
    permit_image = Column(String(500), nullable=True)
    permit_expiry_date = Column(Date, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    employee = relationship(
        "EmployeeProfile",
        foreign_keys=[employee_id],
        overlaps="permit_info,profile"
    )


class GuardFirearm(Base):
    __tablename__ = "guard_firearms"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(100), nullable=False)
    is_active = Column(Boolean, default=True)


class GuardUserFirearm(Base):
    __tablename__ = "guard_user_firearms"
    __table_args__ = (
        UniqueConstraint("employee_id", "firearm_id", name="uq_guard_firearm"),
    )

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    employee_id = Column(
        CHAR(36),
        ForeignKey("guard_profiles.id", ondelete="CASCADE"),
        nullable=False,
    )
    firearm_id = Column(
        CHAR(36),
        ForeignKey("guard_firearms.id", ondelete="CASCADE"),
        nullable=False,
    )


class GuardSkill(Base):
    __tablename__ = "guard_skills"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(100), nullable=False)
    category = Column(String(100), nullable=True)
    is_active = Column(Boolean, default=True)


class GuardUserSkill(Base):
    __tablename__ = "guard_user_skills"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    employee_id = Column(
        CHAR(36),
        ForeignKey("guard_profiles.id", ondelete="CASCADE"),
        nullable=False,
    )
    skill_id = Column(
        CHAR(36),
        ForeignKey("guard_skills.id", ondelete="CASCADE"),
        nullable=False,
    )


class EmployeeDocument(Base):
    __tablename__ = "guard_documents"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    employee_id = Column(CHAR(36), ForeignKey("guard_profiles.id"), nullable=False)
    document_type_code = Column(String(50), nullable=False)  # 'cv', 'academic_certificate', 'trade_certificate'
    file_path = Column(String(500), nullable=False)
    file_name = Column(String(255), nullable=True)
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    verified_status = Column(String(30), default="pending")  # pending, verified, rejected

    employee = relationship(
        "EmployeeProfile",
        foreign_keys=[employee_id],
        overlaps="documents,profile"
    )