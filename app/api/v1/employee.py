from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User, UserRole
from app.models.employee import EmployeeProfile, EmployeeRegistrationStatus
from app.services.employee_service import EmployeeService
from app.services.verification_service import VerificationService

from app.schemas.employee import (
    EmployeePersonalDetailsUpdate,
    GuardIdentificationUpdate,
    GuardPermitUpdate,
    EmployeeDocumentsUpdate,
    EmployeeProfileResponse,
    EmployeePersonalDetailsResponse,
    GuardSkillsUpdate,
)
from app.schemas.admin import AdminVerificationSummary

router = APIRouter(prefix="/employee", tags=["Employee Registration"])

# ============================================================
# 1. GET PROFILE
# ============================================================
@router.get("/profile", response_model=dict)
async def get_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get employee profile with all info.
    Email and phone are auto-filled from user auth data.
    """
    if current_user.role != UserRole.EMPLOYEE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employees can access this endpoint"
        )

    result = EmployeeService.get_profile(db, current_user.id)
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee profile not found. Please complete registration."
        )

    return result

# ============================================================
# 2. PERSONAL DETAILS (STEP 1)
# ============================================================
@router.post("/personal-details", response_model=dict)
async def save_personal_details(
    data: EmployeePersonalDetailsUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Save or update personal details (Step 1).
    Email and phone are auto-filled from auth but can be edited.
    """
    if current_user.role != UserRole.EMPLOYEE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employees can access this endpoint"
        )

    profile = EmployeeService.save_personal_details(db, current_user.id, data)

    return {
        "message": "Personal details saved successfully",
        "profile_completion_percent": float(profile.profile_completion_percent),
        "registration_status": profile.registration_status.value
    }

# ============================================================
# 3. IDENTIFICATION (STEP 2)
# ============================================================
@router.post("/identification", response_model=dict)
async def save_identification(
    data: GuardIdentificationUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Save or update identification information (Step 2).
    """
    if current_user.role != UserRole.EMPLOYEE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employees can access this endpoint"
        )

    profile = EmployeeService.save_identification(db, current_user.id, data)

    return {
        "message": "Identification information saved successfully",
        "profile_completion_percent": float(profile.profile_completion_percent),
        "registration_status": profile.registration_status.value
    }

# ============================================================
# 4. CERTIFICATE OF COMPETENCY (STEP 3)
# ============================================================
@router.post("/permit", response_model=dict)
async def save_permit(
    data: GuardPermitUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Save or update Certificate of Competency information (Step 3).
    """
    if current_user.role != UserRole.EMPLOYEE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employees can access this endpoint"
        )

    profile = EmployeeService.save_permit(db, current_user.id, data)

    return {
        "message": "Certificate of Competency information saved successfully",
        "profile_completion_percent": float(profile.profile_completion_percent),
        "registration_status": profile.registration_status.value
    }

# ============================================================
# SKILLS
# ============================================================
@router.post("/skills", response_model=dict)
async def save_skills(
    data: GuardSkillsUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Save or replace an employee's selected skills."""
    if current_user.role != UserRole.EMPLOYEE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employees can access this endpoint"
        )

    profile = EmployeeService.save_skills(db, current_user.id, data)

    return {
        "message": "Skills saved successfully",
        "profile_completion_percent": float(profile.profile_completion_percent),
        "registration_status": profile.registration_status.value
    }

# ============================================================
# 5. DOCUMENTS (STEP 5)
# ============================================================
@router.post("/documents", response_model=dict)
async def save_documents(
    data: EmployeeDocumentsUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Save employee documents (Step 5).
    cv_file: optional CV file path
    academic_certs: list of academic certificate file paths
    trade_certs: list of trade certificate file paths
    """
    if current_user.role != UserRole.EMPLOYEE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employees can access this endpoint"
        )

    profile = EmployeeService.save_documents(
        db,
        current_user.id,
        data.cv_file,
        data.academic_certs,
        data.trade_certs
    )

    return {
        "message": "Documents saved successfully",
        "profile_completion_percent": float(profile.profile_completion_percent),
        "registration_status": profile.registration_status.value
    }

# ============================================================
# 6. REGISTRATION STATUS (UPDATED: PAYMENT ALWAYS COMPLETE)
# ============================================================
@router.get("/registration-status")
async def get_registration_status(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Check if user has completed registration.
    ✅ PAYMENT IS ALWAYS CONSIDERED COMPLETE.
    Returns: is_complete, profile_completion_percent, registration_status, wizard_step
    """
    if current_user.role != UserRole.EMPLOYEE:
        return {
            "is_complete": True,
            "profile_completion_percent": 100,
            "registration_status": "not_applicable",
            "wizard_step": 0
        }

    profile = db.query(EmployeeProfile).filter(
        EmployeeProfile.user_id == current_user.id
    ).first()

    if not profile:
        return {
            "is_complete": False,
            "profile_completion_percent": 0,
            "registration_status": "not_started",
            "wizard_step": 1
        }

    percent = float(profile.profile_completion_percent)

    # Determine wizard step based on completion percentage
    if percent < 20:
        wizard_step = 1
    elif percent < 40:
        wizard_step = 2
    elif percent < 60:
        wizard_step = 3
    elif percent < 80:
        wizard_step = 5
    else:
        wizard_step = 6

    registration_status = profile.registration_status
    is_complete = (
        registration_status != EmployeeRegistrationStatus.DRAFT
        and (
            registration_status in (
                EmployeeRegistrationStatus.SUBMITTED,
                EmployeeRegistrationStatus.APPROVED,
            )
            or percent >= 50
        )
    )

    return {
        "is_complete": is_complete,
        "profile_completion_percent": percent,
        "registration_status": profile.registration_status.value,
        "wizard_step": wizard_step
    }

# ============================================================
# 7. EMPLOYEE — SELF VERIFICATION STATUS
# ============================================================
@router.get("/verification", response_model=AdminVerificationSummary)
async def get_my_verification_status(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Employee's own verification status (documents + overall)."""
    if current_user.role != UserRole.EMPLOYEE:
        raise HTTPException(status_code=403, detail="Only employees can view this")
    summary = VerificationService.get_status_summary(db, current_user.id, "EMPLOYEE")
    return AdminVerificationSummary(
        user_id=current_user.id, role="EMPLOYEE", **summary
    )