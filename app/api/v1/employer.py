from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import Any, Dict, Optional, List

from app.core.dependencies import get_current_user, get_db
from app.models.user import User, UserRole
from app.models.employer import (
    EmployerProfile,
    EmployerCompanyProfile,
    EmployerIndividualProfile
)
from app.schemas.employer import (
    EmployerRegisterRequest,
    EmployerRegisterResponse,
    CompanyDetailsUpdate,
    IndividualDetailsUpdate,
    SubmitRequest,
    RegistrationStatusResponse,
    EmployerProfileResponse
)
from app.schemas.job import (
    EmployerJobCreateRequest,
    EmployerJobUpdateRequest,
    JobStatusUpdateRequest,
    EmployerJobListResponse,
    EmployerJobDetailResponse,
    EmployerJobListItem
)
from app.schemas.job_application import ApplicationStatusUpdate
from app.schemas.admin import AdminVerificationSummary
from app.services.employer_service import EmployerService
from app.services.job_service import JobService
from app.services.application_service import ApplicationService
from app.services.verification_service import VerificationService
from app.models.employee import EmployeeProfile
from app.services.employee_service import EmployeeService as EmployeeService

router = APIRouter(prefix="/employer", tags=["Employer Registration"])


# ============================================================
# 1. REGISTER (Step 1)
# ============================================================
@router.post("/register", response_model=EmployerRegisterResponse)
async def register_employer(
    request: EmployerRegisterRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "EMPLOYER":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employers can register as employers"
        )
    profile_id = EmployerService.create_profile(
        db=db,
        user_id=current_user.id,
        employer_type=request.type
    )
    return EmployerRegisterResponse(
        profile_id=profile_id,
        message=f"Employer registration started as {request.type}"
    )


# ============================================================
# 2. COMPANY DETAILS (Step 2)
# ============================================================
@router.patch("/company-details")
async def update_company_details(
    data: CompanyDetailsUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "EMPLOYER":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employers can update employer details"
        )
    profile = EmployerService.get_or_create_profile(
        db=db,
        user_id=current_user.id
    )
    company_profile = EmployerService.update_company_details(
        db=db,
        profile_id=profile.id,
        data=data.model_dump(exclude_none=True)
    )
    return {
        "message": "Company details saved successfully",
        "profile_id": profile.id,
        "company_name": company_profile.company_name
    }


# ============================================================
# 3. INDIVIDUAL DETAILS (Step 2)
# ============================================================
@router.patch("/individual-details")
async def update_individual_details(
    data: IndividualDetailsUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "EMPLOYER":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employers can update employer details"
        )
    profile = EmployerService.get_or_create_profile(
        db=db,
        user_id=current_user.id
    )
    individual_profile = EmployerService.update_individual_details(
        db=db,
        profile_id=profile.id,
        data=data.model_dump(exclude_none=True)
    )
    return {
        "message": "Individual details saved successfully",
        "profile_id": profile.id,
        "full_name": individual_profile.full_name
    }


# ============================================================
# 4. SUBMIT REGISTRATION (Step 6)
# ============================================================
@router.post("/submit")
async def submit_registration(
    request: SubmitRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "EMPLOYER":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employers can submit employer registration"
        )
    result = EmployerService.submit_registration(
        db=db,
        user_id=current_user.id,
        terms_accepted=request.terms_accepted,
        privacy_accepted=request.privacy_accepted
    )
    return result


# ============================================================
# 5. REGISTRATION STATUS
# ============================================================
@router.get("/registration-status", response_model=RegistrationStatusResponse)
async def get_registration_status(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "EMPLOYER":
        return RegistrationStatusResponse(
            is_complete=True,
            profile_completion_percent=100.0,
            registration_status="not_applicable",
            wizard_step=0
        )
    status_data = EmployerService.get_registration_status(
        db=db,
        user_id=current_user.id
    )
    return RegistrationStatusResponse(**status_data)


# ============================================================
# 6. FULL PROFILE (for review)
# ============================================================
@router.get("/profile")
async def get_full_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "EMPLOYER":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employers can view employer profiles"
        )
    profile_data = EmployerService.get_full_profile(
        db=db,
        user_id=current_user.id
    )
    return {
        "success": True,
        "data": profile_data
    }


# ============================================================
# 7. UPDATE DOCUMENTS (optional separate endpoint)
# ============================================================
@router.patch("/documents")
async def update_documents(
    document_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "EMPLOYER":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employers can update employer documents"
        )
    if not document_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="document_id is required"
        )
    profile = db.query(EmployerProfile).filter(
        EmployerProfile.user_id == current_user.id
    ).first()
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employer profile not found"
        )
    if profile.employer_type == 'COMPANY':
        company = db.query(EmployerCompanyProfile).filter(
            EmployerCompanyProfile.employer_id == profile.id
        ).first()
        if company:
            company.business_license_document_id = document_id
            db.commit()
            EmployerService._recalculate_completion(db, profile.id)

            # 🔽 Verification hook: upsert business_license
            try:
                VerificationService.upsert(
                    db,
                    user_id=profile.user_id,
                    role="EMPLOYER",
                    document_type="business_license",
                )
            except Exception as e:
                print(f"⚠️ Verification hook failed (/documents company): {e}")

            return {"message": "Document updated for company"}
    else:
        individual = db.query(EmployerIndividualProfile).filter(
            EmployerIndividualProfile.employer_id == profile.id
        ).first()
        if individual:
            individual.business_license_document_id = document_id
            db.commit()
            EmployerService._recalculate_completion(db, profile.id)
            return {"message": "Document updated for individual"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Profile details not found"
    )


# ============================================================
# 8. EMPLOYER — SELF VERIFICATION STATUS
# ============================================================
@router.get("/verification", response_model=AdminVerificationSummary)
async def get_my_verification_status(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Employer's own verification status (documents + overall)."""
    if current_user.role != UserRole.EMPLOYER:
        raise HTTPException(status_code=403, detail="Only employers can view this")
    summary = VerificationService.get_status_summary(db, current_user.id, "EMPLOYER")
    return AdminVerificationSummary(
        user_id=current_user.id, role="EMPLOYER", **summary
    )


# ============================================================
# HELPER: get employer profile (used by job endpoints)
# ============================================================
def get_employer_profile_or_raise(db: Session, user_id: str) -> EmployerProfile:
    profile = db.query(EmployerProfile).filter(
        EmployerProfile.user_id == user_id
    ).first()
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employer profile not found"
        )
    if profile.submitted_at is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Employer registration not complete. Please complete your profile first."
        )
    return profile


# ============================================================
# 9. EMPLOYER JOB MANAGEMENT
# ============================================================
@router.post("/jobs", status_code=status.HTTP_201_CREATED)
async def create_job(
    data: EmployerJobCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "EMPLOYER":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employers can create jobs"
        )
    profile = get_employer_profile_or_raise(db, current_user.id)
    job = JobService.create_job(
        db=db,
        user_id=current_user.id,
        employer_profile_id=profile.id,
        data=data
    )
    return {
        "id": job.id,
        "job_reference": job.job_reference,
        "required_skills": job.required_skills,
        "message": "Job created successfully"
    }


@router.get("/jobs", response_model=EmployerJobListResponse)
async def get_employer_jobs(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
    status: Optional[str] = Query(None, description="Filter by status: draft, review, published"),
    search: Optional[str] = Query(None, description="Search in title, company, location"),
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(20, ge=1, le=100, description="Items per page")
):
    if current_user.role != "EMPLOYER":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employers can view their jobs"
        )
    profile = get_employer_profile_or_raise(db, current_user.id)
    result = JobService.get_employer_jobs(
        db=db,
        employer_profile_id=profile.id,
        status=status,
        search=search,
        page=page,
        limit=limit
    )
    return EmployerJobListResponse(**result)


@router.get("/jobs/{job_id}", response_model=EmployerJobDetailResponse)
async def get_employer_job_detail(
    job_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "EMPLOYER":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employers can view job details"
        )
    profile = get_employer_profile_or_raise(db, current_user.id)
    job_detail = JobService.get_employer_job_detail(
        db=db,
        job_id=job_id,
        employer_profile_id=profile.id
    )
    return job_detail


@router.put("/jobs/{job_id}")
async def update_job(
    job_id: str,
    data: EmployerJobUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "EMPLOYER":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employers can update jobs"
        )
    profile = get_employer_profile_or_raise(db, current_user.id)
    job = JobService.update_job(
        db=db,
        job_id=job_id,
        employer_profile_id=profile.id,
        data=data
    )
    return {
        "id": job.id,
        "job_reference": job.job_reference,
        "required_skills": job.required_skills,
        "message": "Job updated successfully"
    }


@router.delete("/jobs/{job_id}")
async def delete_job(
    job_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "EMPLOYER":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employers can delete jobs"
        )
    profile = get_employer_profile_or_raise(db, current_user.id)
    JobService.delete_job(
        db=db,
        job_id=job_id,
        employer_profile_id=profile.id
    )
    return {"message": "Job deleted successfully"}


@router.patch("/jobs/{job_id}/status")
async def update_job_status(
    job_id: str,
    data: JobStatusUpdateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "EMPLOYER":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employers can update job status"
        )
    profile = get_employer_profile_or_raise(db, current_user.id)
    job = JobService.update_job_status(
        db=db,
        job_id=job_id,
        employer_profile_id=profile.id,
        new_status=data.status.value
    )
    return {
        "id": job.id,
        "job_reference": job.job_reference,
        "status": job.status.value,
        "message": f"Job status updated to '{job.status.value}'"
    }


# ============================================================
# 10. EMPLOYER VIEW APPLICATIONS
# ============================================================
@router.get("/applications")
async def get_employer_applications(
    job_id: Optional[str] = None,
    status: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.EMPLOYER:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Only employers can view applications")
    applications = ApplicationService.get_employer_applications(
        db, current_user.id, job_id, status
    )
    return applications


# ============================================================
# 11. EMPLOYER UPDATE APPLICATION STATUS
# ============================================================
@router.patch("/applications/{application_id}/status")
async def update_application_status(
    application_id: str,
    update: ApplicationStatusUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.EMPLOYER:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Only employers can update applications")
    result = ApplicationService.update_application_status(
        db, application_id, current_user.id, update.status
    )
    if not result:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Application not found or not owned by you")
    return {"message": f"Application status updated to {update.status}"}


# ============================================================
# 12. EMPLOYER VIEW EMPLOYEE PROFILE
# ============================================================
@router.get("/employee/{employee_id}/profile")
async def get_employee_profile_for_employer(
    employee_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.EMPLOYER:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Only employers can view employee profiles")

    employee = db.query(EmployeeProfile).filter(EmployeeProfile.id == employee_id).first()
    if not employee:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Employee not found")

    return EmployeeService.get_profile(db, employee.user_id)