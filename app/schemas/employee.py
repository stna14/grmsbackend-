from pydantic import BaseModel, EmailStr, Field, model_validator
from typing import Optional, List
from datetime import datetime, date


class EmployeePersonalDetailsUpdate(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=255)
    gender: str = Field(..., min_length=1, max_length=30)          # ← was Optional
    date_of_birth: date                                              # ← was Optional
    phone: str = Field(..., min_length=8, max_length=20)
    email: EmailStr
    country_id: str = Field(..., min_length=36, max_length=36)      # ← was Optional
    region_name: str = Field(..., min_length=1, max_length=150)     # ← was Optional
    physical_address: str = Field(..., min_length=1)                # ← was Optional
    profile_photo_document_id: Optional[str] = None                 # stays optional
    years_of_experience: int = 0


class GuardIdentificationUpdate(BaseModel):
    id_type: str
    id_number: str
    id_front_image: Optional[str] = None


class GuardSkillsUpdate(BaseModel):
    skill_ids: List[str] = Field(default_factory=list)


class EmployeePersonalDetailsResponse(BaseModel):
    id: str
    employee_id: str
    full_name: str
    gender: Optional[str] = None
    date_of_birth: Optional[date] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    country_id: Optional[str] = None
    country_name: Optional[str] = None
    region_name: Optional[str] = None
    physical_address: Optional[str] = None
    profile_photo_document_id: Optional[str] = None
    years_of_experience: int = 0
    profile_completion_percent: float = 0

    class Config:
        from_attributes = True


class GuardIdentificationResponse(BaseModel):
    id: str
    employee_id: str
    id_type: Optional[str] = None
    id_number: Optional[str] = None
    id_front_image: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class GuardPermitUpdate(BaseModel):
    has_permit: bool
    permit_number: Optional[str] = Field(None, max_length=100)
    permit_image: Optional[str] = None
    permit_expiry_date: Optional[date] = None
    firearm_ids: List[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def require_permit_number_when_permitted(self):
        if self.has_permit and not (self.permit_number and self.permit_number.strip()):
            raise ValueError("permit_number is required when has_permit is true")
        return self


class GuardPermitResponse(BaseModel):
    id: str
    employee_id: str
    has_permit: bool
    permit_number: Optional[str] = None
    permit_image: Optional[str] = None
    permit_expiry_date: Optional[date] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class EmployeeProfileResponse(BaseModel):
    id: str
    user_id: str
    employee_reference: str
    registration_status: str
    verification_status: str
    payment_status: str
    profile_completion_percent: float
    personal_info: Optional[EmployeePersonalDetailsResponse] = None
    identification: Optional[GuardIdentificationResponse] = None
    permit_info: Optional[GuardPermitResponse] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# ============================================================
# 6. DOCUMENTS SCHEMA
# ============================================================

class EmployeeDocumentsUpdate(BaseModel):
    cv_file: Optional[str] = None
    academic_certs: List[str] = []
    trade_certs: List[str] = []