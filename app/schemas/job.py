from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date
from enum import Enum

# ============================================================
# ENUMS
# ============================================================

class JobStatusEnum(str, Enum):
    DRAFT = "draft"
    REVIEW = "review"
    PUBLISHED = "published"


class EmploymentTypeEnum(str, Enum):
    FULL_TIME = "full_time"
    PART_TIME = "part_time"


# ============================================================
# EMPLOYER SIDE – JOB CREATION / UPDATE
# ============================================================

class EmployerJobCreateRequest(BaseModel):
    title: str = Field(..., min_length=3, max_length=255)
    description: str = Field(..., min_length=10)
    country_id: str = Field(..., min_length=36, max_length=36)
    region_id: Optional[str] = Field(None, min_length=36, max_length=36)
    region_name: Optional[str] = Field(None, min_length=2, max_length=150)
    location: str = Field(..., min_length=2, max_length=255)
    total_vacancies: int = Field(..., ge=1, le=1000)
    application_deadline: date
    requirements_description: Optional[str] = None
    required_skills: Optional[List[str]] = None
    employment_type: EmploymentTypeEnum = EmploymentTypeEnum.FULL_TIME
    status: JobStatusEnum = JobStatusEnum.DRAFT


class EmployerJobUpdateRequest(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=255)
    description: Optional[str] = Field(None, min_length=10)
    country_id: Optional[str] = Field(None, min_length=36, max_length=36)
    region_id: Optional[str] = Field(None, min_length=36, max_length=36)
    region_name: Optional[str] = Field(None, min_length=2, max_length=150)
    location: Optional[str] = Field(None, min_length=2, max_length=255)
    total_vacancies: Optional[int] = Field(None, ge=1, le=1000)
    application_deadline: Optional[date] = None
    requirements_description: Optional[str] = None
    required_skills: Optional[List[str]] = None
    employment_type: Optional[EmploymentTypeEnum] = None
    status: Optional[JobStatusEnum] = None


class JobStatusUpdateRequest(BaseModel):
    status: JobStatusEnum


# ============================================================
# EMPLOYER SIDE – LIST & DETAIL RESPONSES
# ============================================================

class EmployerJobListItem(BaseModel):
    id: str
    job_reference: str
    title: str
    company_name: str
    location: str
    country_name: Optional[str] = None
    region_name: Optional[str] = None
    status: str
    remaining_vacancies: int
    total_vacancies: int
    application_deadline: date
    employment_type: str
    required_skills: Optional[List[str]] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class EmployerJobDetailResponse(BaseModel):
    id: str
    job_reference: str
    title: str
    description: str
    company_name: str
    country_id: str
    country_name: Optional[str] = None
    region_id: Optional[str] = None
    region_name: Optional[str] = None
    location: str
    total_vacancies: int
    filled_positions: int
    remaining_vacancies: int
    application_deadline: date
    employment_type: str
    requirements_description: Optional[str] = None
    required_skills: Optional[List[str]] = None
    status: str
    published_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class EmployerJobListResponse(BaseModel):
    items: List[EmployerJobListItem]
    total: int
    page: int
    limit: int


# ============================================================
# EMPLOYEE / ADMIN — JOB VIEWING
# ============================================================

class JobListResponse(BaseModel):
    id: str
    title: str
    company_name: str
    country_name: Optional[str] = None
    region_name: Optional[str] = None
    location: str
    remaining_vacancies: int
    application_deadline: date
    employment_type: str
    required_skills: Optional[List[str]] = None
    status: Optional[str] = None
    published_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    is_saved: bool = False

    class Config:
        from_attributes = True


class JobResponse(BaseModel):
    id: str
    job_reference: str
    title: str
    company_name: str
    country_id: str
    country_name: Optional[str] = None
    region_id: Optional[str] = None
    region_name: Optional[str] = None
    location: str
    total_vacancies: int
    filled_positions: int
    remaining_vacancies: int
    application_deadline: date
    employment_type: str
    job_summary: str
    requirements_description: Optional[str] = None
    required_skills: Optional[List[str]] = None
    status: str
    published_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    is_saved: bool = False
    is_applied: bool = False

    class Config:
        from_attributes = True