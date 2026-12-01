from sqlalchemy import Column, String, DateTime, ForeignKey, Enum, Text
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship
from app.core.database import Base
import uuid
from datetime import datetime
import enum


class ApplicationStatus(str, enum.Enum):
    SUBMITTED = "submitted"
    UNDER_REVIEW = "under_review"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    WITHDRAWN = "withdrawn"


class JobApplication(Base):
    __tablename__ = "guard_job_applications"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    application_reference = Column(String(30), nullable=False, unique=True)
    job_id = Column(CHAR(36), ForeignKey("guard_jobs.id"), nullable=False)
    employee_id = Column(CHAR(36), ForeignKey("guard_profiles.id"), nullable=False)
    
    # ✅ FIXED: Store enum values (lowercase) instead of names (uppercase)
    status = Column(
        Enum(ApplicationStatus, values_callable=lambda obj: [e.value for e in obj]),
        default=ApplicationStatus.SUBMITTED
    )
    
    applied_at = Column(DateTime, default=datetime.utcnow)
    reviewed_at = Column(DateTime, nullable=True)
    review_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    job = relationship("Job", back_populates="applications")
    employee = relationship("EmployeeProfile", foreign_keys=[employee_id])