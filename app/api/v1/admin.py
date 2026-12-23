from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from typing import List, Optional
from datetime import datetime, date

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User, UserRole, AccountStatus
from app.models.employer import (
    EmployerProfile,
    EmployerCompanyProfile,
    EmployerIndividualProfile,
)
from app.models.employee import (
    EmployeeProfile,
    EmployeeRegistrationStatus,
    EmployeePersonalInformation,
    EmployeeIdentification,
    EmployeeDocument,
    GuardUserFirearm,
    GuardFirearm,
    GuardUserSkill,
    GuardSkill,
)
from app.models.job import Job, JobStatus
from app.models.job_application import JobApplication, ApplicationStatus
from app.models.configuration import Country
from app.models.verification_item import VerificationItem
from app.models.support import GuardSupportChatLog
from app.schemas.job import JobListResponse
from app.schemas.admin import (
    AdminEmployerListItem,
    AdminEmployerDetail,
    AdminEmployerJobItem,
    AdminEmployerJobStats,
    AdminEmployeeListItem,
    AdminEmployeeDetail,
    AdminEmployeeDocument,
    AdminEmployeeApplication,
    AdminEmployeeApplicationStats,
    AdminEmployeePersonalInfo,
    AdminJobCreateRequest,
    AdminApplicationListItem,
    AdminApplicationDetail,
    AdminApplicationStatusUpdate,
    AdminUserStatusUpdate,
    AdminVerificationItem,
    AdminVerificationSummary,
    AdminSupportChatLog,
    AdminVerificationAction,
    AdminVerificationActionResponse,
)
from app.services.job_service import JobService
from app.services.notification_service import NotificationService
from app.services.verification_service import VerificationService

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/support-logs", response_model=List[AdminSupportChatLog])
async def list_support_logs_for_admin(
    limit: int = Query(default=100, ge=1, le=500),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")

    rows = (
        db.query(GuardSupportChatLog, User.email)
        .join(User, User.id == GuardSupportChatLog.user_id)
        .order_by(GuardSupportChatLog.created_at.desc())
        .limit(limit)
        .all()
    )
    return [
        AdminSupportChatLog(
            id=chat_log.id,
            user_id=chat_log.user_id,
            user_role=chat_log.user_role,
            email=email,
            message=chat_log.message,
            ai_response=chat_log.ai_response,
            is_answered=chat_log.is_answered,
            created_at=chat_log.created_at,
        )
        for chat_log, email in rows
    ]


# ============================================================
# JOBS — LIST + STATUS ACTIONS
# ============================================================

@router.get("/jobs", response_model=List[JobListResponse])
async def list_jobs_for_admin(
    status: str = "review",
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")
    jobs = JobService.get_jobs_by_status(db, status)
    return jobs


@router.patch("/jobs/{job_id}/approve")
async def approve_job(
    job_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")
    updated = JobService.approve_job(db, job_id)
    if not updated:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Job not found or cannot be approved")
    return {"message": "Job approved successfully", "job_id": job_id}


@router.patch("/jobs/{job_id}/reject")
async def reject_job(
    job_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")
    updated = JobService.reject_job(db, job_id)
    if not updated:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Job not found or cannot be rejected")
    return {"message": "Job rejected", "job_id": job_id}


# ============================================================
# DASHBOARD STATS
# ============================================================

@router.get("/stats")
async def get_dashboard_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")

    employers_pending = (
        db.query(func.count(EmployerProfile.id))
        .filter(EmployerProfile.submitted_at.is_(None))
        .scalar() or 0
    )
    employers_registered = (
        db.query(func.count(EmployerProfile.id))
        .filter(EmployerProfile.submitted_at.isnot(None))
        .scalar() or 0
    )

    employees_pending = (
        db.query(func.count(EmployeeProfile.id))
        .filter(
            EmployeeProfile.registration_status
            == EmployeeRegistrationStatus.SUBMITTED
        )
        .scalar() or 0
    )
    employees_registered = (
        db.query(func.count(EmployeeProfile.id))
        .filter(
            EmployeeProfile.registration_status
            == EmployeeRegistrationStatus.APPROVED
        )
        .scalar() or 0
    )
    employees_draft = (
        db.query(func.count(EmployeeProfile.id))
        .filter(
            EmployeeProfile.registration_status
            == EmployeeRegistrationStatus.DRAFT
        )
        .scalar() or 0
    )

    jobs_pending = (
        db.query(func.count(Job.id))
        .filter(Job.status == JobStatus.REVIEW, Job.deleted_at.is_(None))
        .scalar() or 0
    )
    jobs_published = (
        db.query(func.count(Job.id))
        .filter(Job.status == JobStatus.PUBLISHED, Job.deleted_at.is_(None))
        .scalar() or 0
    )

    applications_total = db.query(func.count(JobApplication.id)).scalar() or 0
    applications_under_review = (
        db.query(func.count(JobApplication.id))
        .filter(JobApplication.status == "under_review")
        .scalar() or 0
    )
    applications_accepted = (
        db.query(func.count(JobApplication.id))
        .filter(JobApplication.status == "accepted")
        .scalar() or 0
    )

    return {
        "employers": {"pending": employers_pending, "registered": employers_registered},
        "employees": {
            "pending": employees_pending,
            "registered": employees_registered,
            "draft": employees_draft,
        },
        "jobs": {"pending": jobs_pending, "published": jobs_published},
        "applications": {
            "total": applications_total,
            "under_review": applications_under_review,
            "accepted": applications_accepted,
        },
    }


# ============================================================
# EMPLOYERS — list + detail
# ============================================================

def _resolve_country_name(db: Session, country_id: Optional[str]) -> Optional[str]:
    if not country_id:
        return None
    country = db.query(Country).filter(Country.id == country_id).first()
    return country.name if country else None


def _employer_to_list_item(db: Session, emp: EmployerProfile) -> AdminEmployerListItem:
    company = emp.company_profile
    individual = emp.individual_profile

    if emp.employer_type == "COMPANY" and company:
        name = company.company_name or "(unnamed)"
        contact_name = company.contact_person_name
        contact_position = company.contact_person_position
        email = company.email or (emp.user.email if emp.user else None)
        phone = company.phone
        region_name = company.region_name
        country_name = _resolve_country_name(db, company.country_id)
    elif emp.employer_type == "INDIVIDUAL" and individual:
        name = individual.full_name or "(unnamed)"
        contact_name = individual.full_name
        contact_position = None
        email = individual.email or (emp.user.email if emp.user else None)
        phone = individual.phone
        region_name = individual.region_name
        country_name = _resolve_country_name(db, individual.country_id)
    else:
        name = "(unnamed)"
        contact_name = None
        contact_position = None
        email = emp.user.email if emp.user else None
        phone = None
        region_name = None
        country_name = None

    return AdminEmployerListItem(
        id=emp.id,
        reference=emp.employer_reference,
        type=emp.employer_type,
        name=name,
        contact_name=contact_name,
        contact_position=contact_position,
        email=email,
        phone=phone,
        region_name=region_name,
        country_name=country_name,
        submitted_at=emp.submitted_at,
        status="registered" if emp.submitted_at else "pending",
        verification_status=emp.verification_status,
    )


def _employer_to_detail(db: Session, emp: EmployerProfile) -> AdminEmployerDetail:
    base = _employer_to_list_item(db, emp)
    company = emp.company_profile
    individual = emp.individual_profile

    website = None
    physical_address = None
    business_license_document_id = None
    nida_number = None

    if emp.employer_type == "COMPANY" and company:
        website = company.website
        physical_address = company.address
        business_license_document_id = company.business_license_document_id
    elif emp.employer_type == "INDIVIDUAL" and individual:
        nida_number = individual.nida_number
        website = individual.website
        physical_address = individual.address
        business_license_document_id = individual.business_license_document_id

    job_rows = (
        db.query(Job)
        .filter(Job.employer_id == emp.id, Job.deleted_at.is_(None))
        .order_by(Job.created_at.desc())
        .all()
    )

    job_items: List[AdminEmployerJobItem] = []
    stats = {"total": 0, "draft": 0, "review": 0, "published": 0}

    for j in job_rows:
        status_val = j.status.value if hasattr(j.status, "value") else str(j.status)
        stats["total"] += 1
        if status_val in stats:
            stats[status_val] += 1

        region_display = j.region.name if j.region else j.region_name

        job_items.append(
            AdminEmployerJobItem(
                id=j.id,
                reference=j.job_reference,
                title=j.title,
                location=j.location,
                region_name=region_display,
                country_name=j.country.name if j.country else None,
                total_vacancies=j.total_vacancies or 0,
                filled_positions=j.filled_positions or 0,
                remaining_vacancies=j.remaining_vacancies or 0,
                application_deadline=j.application_deadline,
                status=status_val,
                published_at=j.published_at,
                created_at=j.created_at,
            )
        )

    job_stats = AdminEmployerJobStats(
        total=stats["total"],
        draft=stats["draft"],
        review=stats["review"],
        published=stats["published"],
    )

    return AdminEmployerDetail(
        **base.model_dump(),
        website=website,
        user_id=emp.user_id,
        account_status=(
            emp.user.account_status.value
            if emp.user and emp.user.account_status
            else None
        ),
        physical_address=physical_address,
        business_license_document_id=business_license_document_id,
        nida_number=nida_number,
        terms_accepted=bool(emp.terms_accepted),
        privacy_accepted=bool(emp.privacy_accepted),
        created_at=emp.created_at,
        jobs=job_items,
        job_stats=job_stats,
    )


@router.get("/employers", response_model=List[AdminEmployerListItem])
async def list_employers_for_admin(
    status: str = "all",
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")

    q = db.query(EmployerProfile)
    if status == "pending":
        q = q.filter(EmployerProfile.submitted_at.is_(None))
    elif status == "registered":
        q = q.filter(EmployerProfile.submitted_at.isnot(None))

    employers = q.order_by(EmployerProfile.created_at.desc()).all()
    return [_employer_to_list_item(db, emp) for emp in employers]


@router.get("/employers/{employer_id}", response_model=AdminEmployerDetail)
async def get_employer_detail_for_admin(
    employer_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")

    emp = (
        db.query(EmployerProfile)
        .filter(EmployerProfile.id == employer_id)
        .first()
    )
    if not emp:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Employer not found")

    return _employer_to_detail(db, emp)


# ============================================================
# EMPLOYEES — list + detail
# ============================================================

def _employee_to_list_item(emp: EmployeeProfile) -> AdminEmployeeListItem:
    personal = emp.personal_info
    name = personal.full_name if personal else "(unnamed)"
    gender = personal.gender if personal else None
    region_name = personal.region_name if personal else None
    country_name = personal.country.name if personal and personal.country else None
    email = (personal.email if personal else None) or (emp.user.email if emp.user else None)
    phone = personal.phone if personal else None

    status_val = (
        emp.registration_status.value
        if hasattr(emp.registration_status, "value")
        else str(emp.registration_status)
    )

    return AdminEmployeeListItem(
        id=emp.id,
        reference=emp.employee_reference,
        name=name,
        gender=gender,
        region_name=region_name,
        country_name=country_name,
        status=status_val,
        completion_percent=float(emp.profile_completion_percent or 0),
        email=email,
        phone=phone,
        created_at=emp.created_at,
    )


def _employee_to_detail(db: Session, emp: EmployeeProfile) -> AdminEmployeeDetail:
    base = _employee_to_list_item(emp)
    personal = emp.personal_info
    ident = emp.identification
    permit = emp.permit_info
    firearms_rows = (
        db.query(GuardFirearm.name)
        .join(
            GuardUserFirearm,
            GuardUserFirearm.firearm_id == GuardFirearm.id,
        )
        .filter(GuardUserFirearm.employee_id == emp.id)
        .all()
    )
    firearms = [row[0] for row in firearms_rows]
    skill_rows = (
        db.query(GuardSkill.name)
        .join(GuardUserSkill, GuardUserSkill.skill_id == GuardSkill.id)
        .filter(GuardUserSkill.employee_id == emp.id)
        .all()
    )
    skills = [row[0] for row in skill_rows]
    doc_rows = (
        db.query(EmployeeDocument)
        .filter(EmployeeDocument.employee_id == emp.id)
        .order_by(EmployeeDocument.uploaded_at.desc())
        .all()
    )
    documents = [
        AdminEmployeeDocument(
            id=d.id,
            document_type_code=d.document_type_code,
            file_name=d.file_name,
            file_path=d.file_path,
            verified_status=d.verified_status,
            uploaded_at=d.uploaded_at,
        )
        for d in doc_rows
    ]

    app_rows = (
        db.query(JobApplication)
        .filter(JobApplication.employee_id == emp.id)
        .order_by(JobApplication.applied_at.desc())
        .all()
    )
    applications: List[AdminEmployeeApplication] = []
    stats = {
        "total": 0,
        "submitted": 0,
        "under_review": 0,
        "accepted": 0,
        "rejected": 0,
        "withdrawn": 0,
    }

    for a in app_rows:
        status_val = a.status.value if hasattr(a.status, "value") else str(a.status)
        stats["total"] += 1
        if status_val in stats:
            stats[status_val] += 1

        job = a.job
        applications.append(
            AdminEmployeeApplication(
                id=a.id,
                reference=a.application_reference,
                job_id=a.job_id,
                job_title=job.title if job else "(deleted job)",
                company_name=job.company_name if job else "—",
                status=status_val,
                applied_at=a.applied_at,
                reviewed_at=a.reviewed_at,
            )
        )

    return AdminEmployeeDetail(
        **base.model_dump(),
        user_id=emp.user_id,
        account_status=(
            emp.user.account_status.value
            if emp.user and emp.user.account_status
            else None
        ),
        personal_info=(
            AdminEmployeePersonalInfo(
                name=personal.full_name,
                date_of_birth=personal.date_of_birth,
                email=personal.email or (emp.user.email if emp.user else None),
                phone=personal.phone or (emp.user.phone if emp.user else None),
                country_name=(
                    personal.country.name
                    if personal.country
                    else None
                ),
                region_name=personal.region_name,
                physical_address=personal.physical_address,
                years_of_experience=personal.years_of_experience or 0,
            )
            if personal
            else None
        ),
        date_of_birth=personal.date_of_birth if personal else None,
        physical_address=personal.physical_address if personal else None,
        profile_photo_document_id=personal.profile_photo_document_id if personal else None,
        id_type=ident.id_type if ident else None,
        id_number=ident.id_number if ident else None,
        id_front_image=ident.id_front_image if ident else None,
        has_permit=permit.has_permit if permit else None,
        permit_number=permit.permit_number if permit else None,
        permit_image=permit.permit_image if permit else None,
        permit_expiry_date=permit.permit_expiry_date if permit else None,
        firearms=firearms,
        skills=skills,
        verification_status=emp.verification_status,
        payment_status=emp.payment_status,
        documents=documents,
        applications=applications,
        application_stats=AdminEmployeeApplicationStats(**stats),
    )


@router.get("/employees", response_model=List[AdminEmployeeListItem])
async def list_employees_for_admin(
    status: str = "all",
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")

    q = db.query(EmployeeProfile)
    if status != "all":
        q = q.filter(EmployeeProfile.registration_status == status)

    employees = q.order_by(EmployeeProfile.created_at.desc()).all()
    return [_employee_to_list_item(e) for e in employees]


@router.get("/employees/{employee_id}", response_model=AdminEmployeeDetail)
async def get_employee_detail_for_admin(
    employee_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")

    emp = (
        db.query(EmployeeProfile)
        .filter(EmployeeProfile.id == employee_id)
        .first()
    )
    if not emp:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Employee not found")

    return _employee_to_detail(db, emp)


# ============================================================
# ADMIN — CREATE JOB
# ============================================================

@router.post("/jobs")
async def create_job_as_admin(
    data: AdminJobCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")

    employer_profile = None
    company_name: Optional[str] = None

    if data.employer_id:
        employer_profile = (
            db.query(EmployerProfile)
            .filter(EmployerProfile.id == data.employer_id)
            .first()
        )
        if not employer_profile:
            raise HTTPException(
                status.HTTP_400_BAD_REQUEST, "Selected employer not found"
            )

        if employer_profile.employer_type == "COMPANY":
            company = (
                db.query(EmployerCompanyProfile)
                .filter(EmployerCompanyProfile.employer_id == employer_profile.id)
                .first()
            )
            company_name = company.company_name if company else None
        else:
            individual = (
                db.query(EmployerIndividualProfile)
                .filter(EmployerIndividualProfile.employer_id == employer_profile.id)
                .first()
            )
            company_name = individual.full_name if individual else None

        if not company_name:
            raise HTTPException(
                status.HTTP_400_BAD_REQUEST,
                "Selected employer has no company name on file",
            )
    else:
        if not data.company_name or not data.company_name.strip():
            raise HTTPException(
                status.HTTP_400_BAD_REQUEST,
                "Either select an employer or provide a company name",
            )
        company_name = data.company_name.strip()

    if data.application_deadline <= date.today():
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            "Application deadline must be in the future",
        )

    if data.employment_type not in ("full_time", "part_time"):
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            "employment_type must be 'full_time' or 'part_time'",
        )

    # Create job with retry on reference collision
    job: Optional[Job] = None
    for attempt in range(5):
        ref = JobService._generate_job_reference(db)
        candidate = Job(
            job_reference=ref,
            employer_id=employer_profile.id if employer_profile else None,
            created_by=current_user.id,
            company_name=company_name,
            title=data.title.strip(),
            country_id=data.country_id,
            region_name=data.region_name,
            location=data.location.strip(),
            total_vacancies=data.total_vacancies,
            filled_positions=0,
            remaining_vacancies=data.total_vacancies,
            application_deadline=data.application_deadline,
            job_summary=data.description.strip(),
            requirements_description=(
                data.requirements_description.strip()
                if data.requirements_description
                else None
            ),
            required_skills=data.required_skills,
            employment_type=data.employment_type,
            status=JobStatus.REVIEW.value,
        )
        try:
            db.add(candidate)
            db.commit()
            db.refresh(candidate)
            job = candidate
            break
        except IntegrityError as e:
            db.rollback()
            if "job_reference" not in str(e).lower():
                raise
            if attempt == 4:
                raise HTTPException(
                    status.HTTP_500_INTERNAL_SERVER_ERROR,
                    "Could not generate a unique job reference. Please try again.",
                )

    if job is None:
        raise HTTPException(
            status.HTTP_500_INTERNAL_SERVER_ERROR,
            "Job creation failed",
        )

    return {
        "id": job.id,
        "job_reference": job.job_reference,
        "title": job.title,
        "company_name": job.company_name,
        "required_skills": job.required_skills,
        "status": (
            job.status.value if hasattr(job.status, "value") else job.status
        ),
        "message": "Job created and queued for review",
    }


# ============================================================
# ADMIN — JOB DETAIL (with applicants)
# ============================================================

@router.get("/jobs/{job_id}")
async def get_job_detail_for_admin(
    job_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")

    job = db.query(Job).filter(Job.id == job_id, Job.deleted_at.is_(None)).first()
    if not job:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Job not found")

    employer_ref = None
    if job.employer_id:
        emp = (
            db.query(EmployerProfile)
            .filter(EmployerProfile.id == job.employer_id)
            .first()
        )
        employer_ref = emp.employer_reference if emp else None

    apps = (
        db.query(JobApplication)
        .filter(JobApplication.job_id == job.id)
        .order_by(JobApplication.applied_at.desc())
        .all()
    )

    applicant_list = []
    status_counts = {
        "submitted": 0,
        "under_review": 0,
        "accepted": 0,
        "rejected": 0,
        "withdrawn": 0,
    }

    for a in apps:
        s = a.status.value if hasattr(a.status, "value") else str(a.status)
        if s in status_counts:
            status_counts[s] += 1

        emp_profile = a.employee
        personal = emp_profile.personal_info if emp_profile else None

        applicant_list.append({
            "id": a.id,
            "reference": a.application_reference,
            "status": s,
            "applied_at": a.applied_at.isoformat() if a.applied_at else None,
            "employee_id": emp_profile.id if emp_profile else None,
            "employee_reference": (
                emp_profile.employee_reference if emp_profile else None
            ),
            "employee_name": personal.full_name if personal else "(unnamed)",
            "employee_email": (
                personal.email
                if personal and personal.email
                else (
                    emp_profile.user.email
                    if emp_profile and emp_profile.user
                    else None
                )
            ),
        })

    return {
        "id": job.id,
        "job_reference": job.job_reference,
        "title": job.title,
        "company_name": job.company_name,
        "employer_id": job.employer_id,
        "employer_reference": employer_ref,
        "description": job.job_summary,
        "requirements_description": job.requirements_description,
        "required_skills": job.required_skills,
        "country_id": job.country_id,
        "country_name": job.country.name if job.country else None,
        "region_name": job.region.name if job.region else job.region_name,
        "location": job.location,
        "total_vacancies": job.total_vacancies,
        "filled_positions": job.filled_positions,
        "remaining_vacancies": job.remaining_vacancies,
        "application_deadline": (
            job.application_deadline.isoformat()
            if job.application_deadline
            else None
        ),
        "employment_type": (
            job.employment_type.value
            if hasattr(job.employment_type, "value")
            else job.employment_type
        ),
        "status": (
            job.status.value if hasattr(job.status, "value") else job.status
        ),
        "published_at": (
            job.published_at.isoformat() if job.published_at else None
        ),
        "created_at": job.created_at.isoformat() if job.created_at else None,
        "updated_at": job.updated_at.isoformat() if job.updated_at else None,
        "applicants": applicant_list,
        "applicant_stats": {
            "total": len(applicant_list),
            **status_counts,
        },
    }


# ============================================================
# ADMIN — APPLICATIONS
# ============================================================

def _application_to_list_item(app: JobApplication) -> AdminApplicationListItem:
    emp_profile = app.employee
    personal = emp_profile.personal_info if emp_profile else None
    permit = emp_profile.permit_info if emp_profile else None
    job = app.job

    status_val = (
        app.status.value if hasattr(app.status, "value") else str(app.status)
    )

    return AdminApplicationListItem(
        id=app.id,
        reference=app.application_reference,
        status=status_val,
        applied_at=app.applied_at,
        reviewed_at=app.reviewed_at,
        employee_id=emp_profile.id if emp_profile else None,
        employee_reference=emp_profile.employee_reference if emp_profile else None,
        employee_name=personal.full_name if personal else "(unnamed)",
        employee_email=(
            personal.email
            if personal and personal.email
            else (
                emp_profile.user.email
                if emp_profile and emp_profile.user
                else None
            )
        ),
        job_id=app.job_id,
        job_title=job.title if job else "(deleted job)",
        company_name=job.company_name if job else "—",
        job_location=(job.region_name or job.location) if job else None,
    )


def _application_to_detail(db: Session, app: JobApplication) -> AdminApplicationDetail:
    base = _application_to_list_item(app)
    emp_profile = app.employee
    personal = emp_profile.personal_info if emp_profile else None
    permit = emp_profile.permit_info if emp_profile else None
    job = app.job

    return AdminApplicationDetail(
        **base.model_dump(),
        employee_phone=personal.phone if personal else None,
        employee_gender=personal.gender if personal else None,
        employee_region=personal.region_name if personal else None,
        employee_has_permit=permit.has_permit if permit else None,
        employee_permit_number=permit.permit_number if permit else None,
        job_reference=job.job_reference if job else None,
        job_region_name=(
            job.region.name if job and job.region
            else (job.region_name if job else None)
        ),
        job_deadline=job.application_deadline if job else None,
        employer_id=job.employer_id if job else None,
        review_notes=app.review_notes,
    )


@router.get("/applications", response_model=List[AdminApplicationListItem])
async def list_applications_for_admin(
    status: str = "all",
    job_id: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")

    q = db.query(JobApplication)

    if status and status != "all":
        q = q.filter(JobApplication.status == status)

    if job_id:
        q = q.filter(JobApplication.job_id == job_id)

    apps = q.order_by(JobApplication.applied_at.desc()).all()
    return [_application_to_list_item(a) for a in apps]


@router.get("/applications/{application_id}", response_model=AdminApplicationDetail)
async def get_application_detail_for_admin(
    application_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")

    app = (
        db.query(JobApplication)
        .filter(JobApplication.id == application_id)
        .first()
    )
    if not app:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Application not found")

    return _application_to_detail(db, app)


@router.patch("/applications/{application_id}/status")
async def update_application_status_as_admin(
    application_id: str,
    data: AdminApplicationStatusUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")

    ALLOWED = {"submitted", "under_review", "accepted", "rejected", "withdrawn"}
    if data.status not in ALLOWED:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"Invalid status '{data.status}'. Allowed: {', '.join(sorted(ALLOWED))}",
        )

    app = (
        db.query(JobApplication)
        .filter(JobApplication.id == application_id)
        .first()
    )
    if not app:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Application not found")

    app.status = data.status

    if data.status in ("under_review", "accepted", "rejected"):
        app.reviewed_at = datetime.utcnow()
    elif data.status in ("submitted", "withdrawn"):
        app.reviewed_at = None

    if data.notes is not None:
        app.review_notes = data.notes

    db.commit()
    db.refresh(app)

    try:
        emp_profile = db.query(EmployeeProfile).filter(
            EmployeeProfile.id == app.employee_id
        ).first()
        if emp_profile and emp_profile.user_id:
            job = db.query(Job).filter(Job.id == app.job_id).first()
            NotificationService.notify_employee_application_status(
                db,
                employee_user_id=emp_profile.user_id,
                new_status=data.status,
                job_title=job.title if job else "the job",
                company_name=job.company_name if job else "",
                application_id=app.id,
                job_id=app.job_id,
            )
    except Exception as e:
        print(f"⚠️ Notification hook failed (admin update_application_status): {e}")

    return {
        "id": app.id,
        "reference": app.application_reference,
        "status": (
            app.status.value if hasattr(app.status, "value") else app.status
        ),
        "reviewed_at": (
            app.reviewed_at.isoformat() if app.reviewed_at else None
        ),
        "message": f"Application status updated to '{data.status}'",
    }


# ============================================================
# ADMIN — USER ACCOUNT STATUS
# ============================================================

@router.patch("/users/{user_id}/status")
async def update_user_account_status(
    user_id: str,
    data: AdminUserStatusUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")

    ALLOWED = {"ACTIVE", "INACTIVE", "SUSPENDED", "DELETED"}
    new_status = data.status.upper().strip()
    if new_status not in ALLOWED:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            f"Invalid status '{data.status}'. Allowed: {', '.join(sorted(ALLOWED))}",
        )

    target = db.query(User).filter(User.id == user_id).first()
    if not target:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "User not found")

    if target.id == current_user.id:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            "You cannot change your own account status.",
        )

    if target.role == UserRole.ADMIN:
        raise HTTPException(
            status.HTTP_403_FORBIDDEN,
            "Admin accounts cannot be modified from this endpoint.",
        )

    target.account_status = AccountStatus(new_status)

    if new_status == "DELETED":
        target.email = f"deleted_{target.id[:8]}@deleted.jrms"
        target.phone = None
        target.email_verified = False
        target.phone_verified = False

    db.commit()
    db.refresh(target)

    return {
        "user_id": target.id,
        "email": target.email,
        "role": target.role.value,
        "account_status": target.account_status.value,
        "message": f"Account status updated to '{new_status}'",
    }


# ============================================================
# ADMIN — VERIFICATION ITEMS
# ============================================================

@router.get("/employees/{employee_id}/verification", response_model=AdminVerificationSummary)
async def get_employee_verification(
    employee_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")
    emp = db.query(EmployeeProfile).filter(EmployeeProfile.id == employee_id).first()
    if not emp:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Employee not found")
    summary = VerificationService.get_status_summary(db, emp.user_id, "EMPLOYEE")
    return AdminVerificationSummary(user_id=emp.user_id, role="EMPLOYEE", **summary)


@router.patch("/verification/{item_id}/approve", response_model=AdminVerificationActionResponse)
async def approve_verification_item(
    item_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")
    item = VerificationService.approve(db, item_id)
    if not item:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Verification item not found")
    return AdminVerificationActionResponse(
        id=item.id,
        document_type=item.document_type,
        status=item.status,
        rejection_reason=item.rejection_reason,
        message=f"{item.document_type} approved",
    )


@router.patch("/verification/{item_id}/reject", response_model=AdminVerificationActionResponse)
async def reject_verification_item(
    item_id: str,
    data: AdminVerificationAction,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")
    if not data.reason or not data.reason.strip():
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Rejection reason is required")
    try:
        item = VerificationService.reject(db, item_id, data.reason)
    except ValueError as e:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, str(e))
    if not item:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Verification item not found")
    return AdminVerificationActionResponse(
        id=item.id,
        document_type=item.document_type,
        status=item.status,
        rejection_reason=item.rejection_reason,
        message=f"{item.document_type} rejected",
    )


@router.patch("/employees/{employee_id}/verification/approve-all")
async def approve_all_employee_verifications(
    employee_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")
    emp = db.query(EmployeeProfile).filter(EmployeeProfile.id == employee_id).first()
    if not emp:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Employee not found")
    count = VerificationService.approve_all_for_user(db, emp.user_id)
    return {"message": f"{count} document(s) approved", "count": count}


@router.patch("/employees/{employee_id}/verification/reject-all")
async def reject_all_employee_verifications(
    employee_id: str,
    data: AdminVerificationAction,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")
    if not data.reason or not data.reason.strip():
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Rejection reason is required")
    emp = db.query(EmployeeProfile).filter(EmployeeProfile.id == employee_id).first()
    if not emp:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Employee not found")
    try:
        count = VerificationService.reject_all_for_user(db, emp.user_id, data.reason)
    except ValueError as e:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, str(e))
    return {"message": f"{count} document(s) rejected", "count": count}


# ============================================================
# ADMIN — EMPLOYER VERIFICATION (NEW)
# ============================================================

@router.get("/employers/{employer_id}/verification", response_model=AdminVerificationSummary)
async def get_employer_verification(
    employer_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")
    emp = db.query(EmployerProfile).filter(EmployerProfile.id == employer_id).first()
    if not emp:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Employer not found")
    summary = VerificationService.get_status_summary(db, emp.user_id, "EMPLOYER")
    return AdminVerificationSummary(user_id=emp.user_id, role="EMPLOYER", **summary)


@router.patch("/employers/{employer_id}/verification/approve-all")
async def approve_all_employer_verifications(
    employer_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")
    emp = db.query(EmployerProfile).filter(EmployerProfile.id == employer_id).first()
    if not emp:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Employer not found")
    count = VerificationService.approve_all_for_user(db, emp.user_id)
    return {"message": f"{count} document(s) approved", "count": count}


@router.patch("/employers/{employer_id}/verification/reject-all")
async def reject_all_employer_verifications(
    employer_id: str,
    data: AdminVerificationAction,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")
    if not data.reason or not data.reason.strip():
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Rejection reason is required")
    emp = db.query(EmployerProfile).filter(EmployerProfile.id == employer_id).first()
    if not emp:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Employer not found")
    try:
        count = VerificationService.reject_all_for_user(db, emp.user_id, data.reason)
    except ValueError as e:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, str(e))
    return {"message": f"{count} document(s) rejected", "count": count}


@router.get("/verification/user/{user_id}/summary", response_model=AdminVerificationSummary)
async def get_user_verification_summary(
    user_id: str,
    role: str = "EMPLOYEE",
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Admin access required")
    summary = VerificationService.get_status_summary(db, user_id, role)
    return AdminVerificationSummary(user_id=user_id, role=role.upper(), **summary)