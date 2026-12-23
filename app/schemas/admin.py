# app/schemas/admin.py
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, date


# ============================================================
# EMPLOYER — LIST ITEM
# ============================================================

class AdminEmployerListItem(BaseModel):
    id: str
    reference: str
    type: str
    name: str
    contact_name: Optional[str] = None
    contact_position: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    region_name: Optional[str] = None
    country_name: Optional[str] = None
    submitted_at: Optional[datetime] = None
    status: str
    verification_status: Optional[str] = None


# ============================================================
# EMPLOYER — JOB ITEMS
# ============================================================

class AdminEmployerJobItem(BaseModel):
    id: str
    reference: str
    title: str
    location: Optional[str] = None
    region_name: Optional[str] = None
    country_name: Optional[str] = None
    total_vacancies: int = 0
    filled_positions: int = 0
    remaining_vacancies: int = 0
    application_deadline: Optional[date] = None
    status: str
    published_at: Optional[datetime] = None
    created_at: Optional[datetime] = None


class AdminEmployerJobStats(BaseModel):
    total: int = 0
    draft: int = 0
    review: int = 0
    published: int = 0


# ============================================================
# EMPLOYER — DETAIL
# ============================================================

class AdminEmployerDetail(AdminEmployerListItem):
    # 🔽 NEW: user linkage + account status
    user_id: Optional[str] = None
    account_status: Optional[str] = None

    website: Optional[str] = None
    physical_address: Optional[str] = None
    business_license_document_id: Optional[str] = None
    nida_number: Optional[str] = None
    terms_accepted: bool = False
    privacy_accepted: bool = False
    created_at: Optional[datetime] = None
    jobs: List[AdminEmployerJobItem] = []
    job_stats: AdminEmployerJobStats = AdminEmployerJobStats()


# ============================================================
# EMPLOYEE — LIST ITEM
# ============================================================

class AdminEmployeeListItem(BaseModel):
    id: str
    reference: str
    name: str
    gender: Optional[str] = None
    region_name: Optional[str] = None
    country_name: Optional[str] = None
    status: str
    completion_percent: float = 0.0
    email: Optional[str] = None
    phone: Optional[str] = None
    created_at: Optional[datetime] = None


# ============================================================
# EMPLOYEE — DOCUMENTS / APPLICATIONS
# ============================================================

class AdminEmployeeDocument(BaseModel):
    id: str
    document_type_code: str
    file_name: Optional[str] = None
    file_path: str
    verified_status: Optional[str] = None
    uploaded_at: Optional[datetime] = None


class AdminEmployeeApplication(BaseModel):
    id: str
    reference: str
    job_id: str
    job_title: str
    company_name: str
    status: str
    applied_at: Optional[datetime] = None
    reviewed_at: Optional[datetime] = None


class AdminEmployeeApplicationStats(BaseModel):
    total: int = 0
    submitted: int = 0
    under_review: int = 0
    accepted: int = 0
    rejected: int = 0
    withdrawn: int = 0


class AdminEmployeePersonalInfo(BaseModel):
    name: Optional[str] = None
    date_of_birth: Optional[date] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    country_name: Optional[str] = None
    region_name: Optional[str] = None
    physical_address: Optional[str] = None
    years_of_experience: int = 0


# ============================================================
# EMPLOYEE — DETAIL
# ============================================================

class AdminEmployeeDetail(AdminEmployeeListItem):
    # 🔽 NEW: user linkage + account status
    user_id: Optional[str] = None
    account_status: Optional[str] = None

    personal_info: Optional[AdminEmployeePersonalInfo] = None
    date_of_birth: Optional[date] = None
    physical_address: Optional[str] = None
    profile_photo_document_id: Optional[str] = None
    id_type: Optional[str] = None
    id_number: Optional[str] = None
    id_front_image: Optional[str] = None
    has_permit: Optional[bool] = None
    permit_number: Optional[str] = None
    permit_image: Optional[str] = None
    permit_expiry_date: Optional[date] = None
    firearms: List[str] = []
    skills: List[str] = []
    verification_status: Optional[str] = None
    payment_status: Optional[str] = None
    documents: List[AdminEmployeeDocument] = []
    applications: List[AdminEmployeeApplication] = []
    application_stats: AdminEmployeeApplicationStats = AdminEmployeeApplicationStats()


# ============================================================
# ADMIN — JOB CREATE
# ============================================================

class AdminJobCreateRequest(BaseModel):
    employer_id: Optional[str] = None
    company_name: Optional[str] = None
    title: str
    description: str
    requirements_description: Optional[str] = None
    country_id: str
    region_name: Optional[str] = None
    location: str
    total_vacancies: int
    application_deadline: date
    employment_type: str = "full_time"
    required_skills: Optional[List[str]] = None


# ============================================================
# ADMIN — APPLICATIONS (list / detail / status update)
# ============================================================

class AdminApplicationListItem(BaseModel):
    id: str
    reference: str
    status: str
    applied_at: Optional[datetime] = None
    reviewed_at: Optional[datetime] = None

    # Employee info
    employee_id: Optional[str] = None
    employee_reference: Optional[str] = None
    employee_name: str = "(unnamed)"
    employee_email: Optional[str] = None

    # Job info
    job_id: str
    job_title: str
    company_name: str
    job_location: Optional[str] = None


class AdminApplicationDetail(AdminApplicationListItem):
    # Employee snapshot
    employee_phone: Optional[str] = None
    employee_gender: Optional[str] = None
    employee_region: Optional[str] = None
    employee_has_permit: Optional[bool] = None
    employee_permit_number: Optional[str] = None
    # Job snapshot
    job_reference: Optional[str] = None
    job_region_name: Optional[str] = None
    job_deadline: Optional[date] = None
    employer_id: Optional[str] = None

    # Notes
    review_notes: Optional[str] = None


class AdminApplicationStatusUpdate(BaseModel):
    """
    Admin can set ANY status — no restrictions.
    Useful for restoring rejected/withdrawn applications.
    Allowed values: submitted, under_review, accepted, rejected, withdrawn
    """
    status: str
    notes: Optional[str] = None


# ============================================================
# ADMIN — USER ACCOUNT STATUS
# ============================================================

class AdminUserStatusUpdate(BaseModel):
    """
    Change a user's account_status.
    Allowed values: ACTIVE, INACTIVE, SUSPENDED, DELETED
    """
    status: str
    reason: Optional[str] = None


class AdminUserStatusResponse(BaseModel):
    user_id: str
    email: Optional[str] = None
    role: str
    account_status: str
    message: str


# ============================================================
# ADMIN — VERIFICATION ITEMS
# ============================================================

class AdminVerificationItem(BaseModel):
    id: Optional[str] = None
    document_type: str
    required: bool = False
    status: str                                  # 'pending' | 'approved' | 'rejected' | 'not_uploaded'
    rejection_reason: Optional[str] = None
    reviewed_at: Optional[datetime] = None


class AdminVerificationSummary(BaseModel):
    user_id: str
    role: str
    overall_status: str                          # 'pending' | 'action_required' | 'fully_verified'
    is_fully_verified: bool = False
    documents: List[AdminVerificationItem] = []


class AdminSupportChatLog(BaseModel):
    id: str
    user_id: str
    user_role: str
    email: Optional[str] = None
    message: str
    ai_response: str
    is_answered: bool
    created_at: datetime


class AdminVerificationAction(BaseModel):
    reason: Optional[str] = None                 # required when rejecting


class AdminVerificationActionResponse(BaseModel):
    id: str
    document_type: str
    status: str
    rejection_reason: Optional[str] = None
    message: str