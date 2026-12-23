from sqlalchemy import Column, String, DateTime, Integer, ForeignKey, Text, Date, Enum, JSON
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base
import uuid
from datetime import datetime
import enum
from typing import List, Optional


# ✅ Status: only draft, review, published
class JobStatus(str, enum.Enum):
    DRAFT = "draft"
    REVIEW = "review"
    PUBLISHED = "published"


# ✅ Employment type: only full_time or part_time
class EmploymentType(str, enum.Enum):
    FULL_TIME = "full_time"
    PART_TIME = "part_time"


class Job(Base):
    __tablename__ = "guard_jobs"
    __table_args__ = {'extend_existing': True}

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    job_reference = Column(String(30), nullable=False, unique=True)

    employer_id = Column(
        CHAR(36),
        ForeignKey("guard_employers.id", ondelete="SET NULL"),
        nullable=True
    )
    created_by = Column(CHAR(36), ForeignKey("guard_users.id"), nullable=False)

    title = Column(String(255), nullable=False)
    company_name = Column(String(255), nullable=False)
    country_id = Column(CHAR(36), ForeignKey("countries.id"), nullable=False)

    region_id = Column(CHAR(36), ForeignKey("regions.id"), nullable=True)
    region_name = Column(String(150), nullable=True)

    location = Column(String(255), nullable=False)

    total_vacancies = Column(Integer, nullable=False, default=0)
    filled_positions = Column(Integer, default=0)
    remaining_vacancies = Column(Integer, default=0)

    application_deadline = Column(Date, nullable=False)
    published_at = Column(DateTime, nullable=True)

    job_summary = Column(Text, nullable=False)
    requirements_description = Column(Text, nullable=True)
    required_skills: Mapped[Optional[List[str]]] = mapped_column(JSON, nullable=True)

    # ✅ FIXED: use values_callable to store enum values (not names)
    employment_type = Column(
        Enum(EmploymentType, values_callable=lambda e: [item.value for item in e]),
        default=EmploymentType.FULL_TIME,
        nullable=False
    )

    status = Column(
        Enum(JobStatus, values_callable=lambda e: [item.value for item in e]),
        default=JobStatus.DRAFT
    )

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at = Column(DateTime, nullable=True)

    # Relationships
    creator = relationship("User", foreign_keys=[created_by])
    employer = relationship("EmployerProfile", foreign_keys=[employer_id], back_populates="jobs")
    country = relationship("Country", foreign_keys=[country_id])
    region = relationship("Region", foreign_keys=[region_id])
    applications = relationship("JobApplication", back_populates="job")

    def __repr__(self):
        return f"<Job(id={self.id}, title={self.title})>"