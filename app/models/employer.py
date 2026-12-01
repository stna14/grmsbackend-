import uuid
from sqlalchemy import Column, String, Boolean, DateTime, DECIMAL, ForeignKey, Enum, Text
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base

class EmployerProfile(Base):
    __tablename__ = "guard_employers"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(CHAR(36), ForeignKey("guard_users.id", ondelete="CASCADE"), nullable=False, unique=True)

    employer_type = Column(Enum('COMPANY', 'INDIVIDUAL', name='employer_type_enum'), nullable=False)
    employer_reference = Column(String(30), unique=True, nullable=False, default=lambda: f"EMP-{uuid.uuid4().hex[:8].upper()}")

    registration_status = Column(
        Enum('APPROVED', 'REJECTED', name='employer_reg_status'),
        default='APPROVED',
        nullable=False
    )

    submitted_at = Column(DateTime, nullable=True)

    verification_status = Column(
        Enum('PENDING', 'VERIFIED', 'FAILED', name='emp_verification_status'),
        default='PENDING',
        nullable=True
    )
    payment_status = Column(String(30), default='pending', nullable=True)

    profile_completion_percent = Column(DECIMAL(5, 2), default=0.0, nullable=False)
    terms_accepted = Column(Boolean, default=False, nullable=False)
    privacy_accepted = Column(Boolean, default=False, nullable=False)

    created_at = Column(DateTime, server_default=func.now(), nullable=True)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=True)

    user = relationship(
        "User",
        back_populates="employer_profile",
        uselist=False,
        foreign_keys=[user_id]
    )

    company_profile = relationship(
        "EmployerCompanyProfile",
        back_populates="profile",
        uselist=False,
        cascade="all, delete-orphan"
    )
    individual_profile = relationship(
        "EmployerIndividualProfile",
        back_populates="profile",
        uselist=False,
        cascade="all, delete-orphan"
    )

    # ✅ Added: jobs relationship (employer can have many jobs)
    jobs = relationship(
        "Job",
        back_populates="employer",
        foreign_keys="Job.employer_id"
    )


class EmployerCompanyProfile(Base):
    __tablename__ = "guard_employer_companies"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    employer_id = Column(CHAR(36), ForeignKey("guard_employers.id", ondelete="CASCADE"), nullable=False, unique=True)

    company_name = Column(String(255), nullable=False)
    contact_person_name = Column(String(255), nullable=False)
    contact_person_position = Column(String(150), nullable=True)

    email = Column(String(255), name='company_email', nullable=True)
    phone = Column(String(30), name='company_phone', nullable=True)
    address = Column(Text, name='physical_address', nullable=True)

    website = Column(String(255), nullable=True)
    business_license_document_id = Column(String(500), nullable=True)
    country_id = Column(CHAR(36), ForeignKey("countries.id", ondelete="SET NULL"), nullable=True)
    region_name = Column(String(150), nullable=True)

    created_at = Column(DateTime, server_default=func.now(), nullable=True)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=True)

    profile = relationship(
        "EmployerProfile",
        back_populates="company_profile",
        foreign_keys=[employer_id]
    )
    country = relationship("Country", foreign_keys=[country_id])


class EmployerIndividualProfile(Base):
    __tablename__ = "guard_employer_individuals"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    employer_id = Column(CHAR(36), ForeignKey("guard_employers.id", ondelete="CASCADE"), nullable=False, unique=True)

    full_name = Column(String(255), nullable=False)
    nida_number = Column(String(100), nullable=True)  # ✅ Added

    email = Column(String(255), name='contact_email', nullable=True)
    phone = Column(String(30), name='contact_phone', nullable=True)
    address = Column(Text, name='physical_address', nullable=True)

    website = Column(String(255), nullable=True)
    business_license_document_id = Column(String(500), nullable=True)
    country_id = Column(CHAR(36), ForeignKey("countries.id", ondelete="SET NULL"), nullable=True)
    region_name = Column(String(150), nullable=True)

    created_at = Column(DateTime, server_default=func.now(), nullable=True)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=True)

    profile = relationship(
        "EmployerProfile",
        back_populates="individual_profile",
        foreign_keys=[employer_id]
    )
    country = relationship("Country", foreign_keys=[country_id])