from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
from decimal import Decimal

# ============================================================
# REGISTER
# ============================================================
class EmployerRegisterRequest(BaseModel):
    type: str = Field(..., pattern="^(COMPANY|INDIVIDUAL)$", description="Must be 'COMPANY' or 'INDIVIDUAL'")

class EmployerRegisterResponse(BaseModel):
    profile_id: str
    message: str = "Registration started successfully"

# ============================================================
# COMPANY DETAILS
# ============================================================
class CompanyDetailsUpdate(BaseModel):
    company_name: str = Field(..., min_length=1, max_length=255)
    contact_person_name: str = Field(..., min_length=1, max_length=255)
    contact_person_position: str = Field(..., min_length=1, max_length=255)
    phone: str = Field(..., min_length=5, max_length=30)
    email: EmailStr = Field(..., max_length=255)
    address: str = Field(..., min_length=1)
    website: Optional[str] = Field(None, max_length=255)
    country_id: str = Field(..., min_length=36, max_length=36)
    region_name: str = Field(..., min_length=1, max_length=150)
    business_license_document_id: Optional[str] = Field(None, max_length=500)  # ← reverted to Optional

# ============================================================
# INDIVIDUAL DETAILS
# ============================================================
class IndividualDetailsUpdate(BaseModel):
    full_name: str = Field(..., min_length=1, max_length=255)
    nida_number: Optional[str] = Field(None, max_length=100)  # ✅ Added
    phone: str = Field(..., min_length=5, max_length=30)
    email: EmailStr = Field(..., max_length=255)
    address: str = Field(..., min_length=1)
    website: Optional[str] = Field(None, max_length=255)
    country_id: str = Field(..., min_length=36, max_length=36)
    region_name: str = Field(..., min_length=1, max_length=150)
    business_license_document_id: Optional[str] = Field(None, max_length=500)

# ============================================================
# SUBMIT
# ============================================================
class SubmitRequest(BaseModel):
    terms_accepted: bool = True
    privacy_accepted: bool = True

# ============================================================
# REGISTRATION STATUS
# ============================================================
class RegistrationStatusResponse(BaseModel):
    is_complete: bool
    profile_completion_percent: float
    registration_status: str   # 'APPROVED' or 'REJECTED'
    wizard_step: int

# ============================================================
# FULL PROFILE (for review step)
# ============================================================
class EmployerProfileResponse(BaseModel):
    id: str
    user_id: str
    employer_type: str          # 'COMPANY' / 'INDIVIDUAL'
    registration_status: str
    profile_completion_percent: Decimal
    payment_status: str
    terms_accepted: bool
    privacy_accepted: bool
    created_at: datetime
    updated_at: datetime

    company_name: Optional[str] = None
    contact_person_name: Optional[str] = None
    contact_person_position: Optional[str] = None
    full_name: Optional[str] = None
    nida_number: Optional[str] = None  # ✅ Added
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    website: Optional[str] = None
    country_id: Optional[str] = None
    country_name: Optional[str] = None
    region_name: Optional[str] = None
    business_license_document_id: Optional[str] = None

    class Config:
        from_attributes = True