# app/schemas/job_application.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum


class ApplicationStatusEnum(str, Enum):
    SUBMITTED = "submitted"
    UNDER_REVIEW = "under_review"
    ACCEPTED = "accepted"
    REJECTED = "rejected"
    WITHDRAWN = "withdrawn"      # 👈 ADDED


class JobApplicationCreate(BaseModel):
    job_id: str


class JobApplicationResponse(BaseModel):
    id: str
    application_reference: str
    job_id: str
    job_title: str
    job_location: str
    status: ApplicationStatusEnum
    applied_at: datetime
    reviewed_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# ✅ For updating application status (employer)
class ApplicationStatusUpdate(BaseModel):
    status: str  # 'under_review', 'accepted', 'rejected'