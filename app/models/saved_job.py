from sqlalchemy import Column, String, ForeignKey, PrimaryKeyConstraint
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship
from app.core.database import Base
import uuid


class SavedJob(Base):
    __tablename__ = "guard_saved_jobs"

    employee_id = Column(CHAR(36), ForeignKey("guard_profiles.id"), nullable=False)
    job_id = Column(CHAR(36), ForeignKey("guard_jobs.id"), nullable=False)

    __table_args__ = (
        PrimaryKeyConstraint('employee_id', 'job_id'),
    )

    employee = relationship("EmployeeProfile")
    job = relationship("Job")