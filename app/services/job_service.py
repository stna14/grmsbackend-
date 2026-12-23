from sqlalchemy.orm import Session
from sqlalchemy import desc, asc, or_
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
from typing import Optional, List, Dict, Any
from datetime import datetime, date

from app.models.job import Job, JobStatus
from app.models.job_application import JobApplication, ApplicationStatus
from app.models.employer import (
    EmployerProfile,
    EmployerCompanyProfile,
    EmployerIndividualProfile
)
from app.models.user import User, AccountStatus
from app.models.configuration import Country, Region
from app.schemas.job import EmployerJobCreateRequest, EmployerJobUpdateRequest
from app.services.notification_service import NotificationService


class JobService:
    """Service for job-related operations (both employee and employer)."""

    # ============================================================
    # HELPER — unique job reference generator
    # ============================================================
    @staticmethod
    def _generate_job_reference(db: Session) -> str:
        """
        Return the next JOB-YYYY-NNNN reference for the current year.

        Uses MAX (not COUNT) so deletions don't cause collisions.
        Example: if JOB-2026-0005 exists, returns JOB-2026-0006.
        """
        year = datetime.now().year
        prefix = f"JOB-{year}-"

        last = (
            db.query(Job.job_reference)
            .filter(Job.job_reference.like(f"{prefix}%"))
            .order_by(desc(Job.job_reference))
            .first()
        )

        if last and last[0]:
            try:
                last_num = int(last[0].rsplit("-", 1)[-1])
            except (ValueError, IndexError):
                last_num = 0
            next_num = last_num + 1
        else:
            next_num = 1

        return f"{prefix}{next_num:04d}"

    # ============================================================
    # EMPLOYER – CREATE JOB
    # ============================================================
    @staticmethod
    def create_job(
        db: Session,
        user_id: str,
        employer_profile_id: str,
        data: EmployerJobCreateRequest
    ) -> Job:
        # Validate employer profile
        profile = db.query(EmployerProfile).filter(
            EmployerProfile.id == employer_profile_id,
            EmployerProfile.user_id == user_id
        ).first()
        if not profile:
            raise HTTPException(404, "Employer profile not found")
        if profile.submitted_at is None:
            raise HTTPException(400, "Employer registration not complete")

        # Get company name
        company_name = ""
        if profile.employer_type == "COMPANY":
            company = db.query(EmployerCompanyProfile).filter(
                EmployerCompanyProfile.employer_id == employer_profile_id
            ).first()
            if company:
                company_name = company.company_name
        else:
            individual = db.query(EmployerIndividualProfile).filter(
                EmployerIndividualProfile.employer_id == employer_profile_id
            ).first()
            if individual:
                company_name = individual.full_name
        if not company_name:
            raise HTTPException(400, "Company name not found. Please update your profile.")

        # Validate region
        if data.region_id:
            region = db.query(Region).filter(Region.id == data.region_id).first()
            if not region:
                raise HTTPException(400, "Invalid region_id")
        if not data.region_id and not data.region_name:
            raise HTTPException(400, "Either region_id or region_name must be provided")

        # Deadline check
        if data.application_deadline <= date.today():
            raise HTTPException(400, "Deadline must be in the future")

        # Create job with retry on reference collision
        job: Optional[Job] = None
        for attempt in range(5):
            ref = JobService._generate_job_reference(db)
            candidate = Job(
                job_reference=ref,
                employer_id=employer_profile_id,
                created_by=user_id,
                company_name=company_name,
                title=data.title,
                country_id=data.country_id,
                region_id=data.region_id,
                region_name=data.region_name,
                location=data.location,
                total_vacancies=data.total_vacancies,
                remaining_vacancies=data.total_vacancies,
                application_deadline=data.application_deadline,
                job_summary=data.description,
                requirements_description=data.requirements_description,
                required_skills=data.required_skills,
                employment_type=data.employment_type.value,
                status=data.status.value
            )
            try:
                db.add(candidate)
                db.commit()
                db.refresh(candidate)
                job = candidate
                break
            except IntegrityError as e:
                db.rollback()
                # Only retry on job_reference collision — re-raise anything else
                if "job_reference" not in str(e).lower():
                    raise
                if attempt == 4:
                    raise HTTPException(
                        500,
                        "Could not generate a unique job reference. Please try again."
                    )

        if job is None:
            raise HTTPException(500, "Job creation failed")

        # 🔔 Notify all admins about the new job submitted for review
        try:
            NotificationService.notify_admins_new_job(
                db,
                job_title=job.title,
                company_name=job.company_name,
                job_id=job.id,
            )
        except Exception as e:
            print(f"⚠️ Notification hook failed (create_job): {e}")

        return job

    # ============================================================
    # EMPLOYER – LIST JOBS
    # ============================================================
    @staticmethod
    def get_employer_jobs(
        db: Session,
        employer_profile_id: str,
        status: Optional[str] = None,
        search: Optional[str] = None,
        page: int = 1,
        limit: int = 20
    ) -> Dict[str, Any]:
        query = db.query(Job).filter(
            Job.employer_id == employer_profile_id,
            Job.deleted_at.is_(None)
        )
        if status:
            query = query.filter(Job.status == status)
        if search:
            search_term = f"%{search}%"
            query = query.filter(
                or_(
                    Job.title.ilike(search_term),
                    Job.company_name.ilike(search_term),
                    Job.location.ilike(search_term)
                )
            )
        total = query.count()
        jobs = query.order_by(desc(Job.created_at)).offset((page - 1) * limit).limit(limit).all()
        items = []
        for job in jobs:
            region_display = job.region.name if job.region else job.region_name
            items.append({
                "id": job.id,
                "job_reference": job.job_reference,
                "title": job.title,
                "company_name": job.company_name,
                "location": job.location,
                "country_name": job.country.name if job.country else None,
                "region_name": region_display,
                "status": job.status.value,
                "remaining_vacancies": job.remaining_vacancies,
                "total_vacancies": job.total_vacancies,
                "application_deadline": job.application_deadline,
                "employment_type": job.employment_type.value,
                "required_skills": job.required_skills,
                "created_at": job.created_at,
                "updated_at": job.updated_at,
            })
        return {"items": items, "total": total, "page": page, "limit": limit}

    # ============================================================
    # EMPLOYER – GET JOB DETAIL
    # ============================================================
    @staticmethod
    def get_employer_job_detail(
        db: Session,
        job_id: str,
        employer_profile_id: str
    ) -> Dict[str, Any]:
        job = db.query(Job).filter(
            Job.id == job_id,
            Job.employer_id == employer_profile_id,
            Job.deleted_at.is_(None)
        ).first()
        if not job:
            raise HTTPException(404, "Job not found or not owned")
        region_display = job.region.name if job.region else job.region_name
        return {
            "id": job.id,
            "job_reference": job.job_reference,
            "title": job.title,
            "description": job.job_summary,
            "company_name": job.company_name,
            "country_id": job.country_id,
            "country_name": job.country.name if job.country else None,
            "region_id": job.region_id,
            "region_name": region_display,
            "location": job.location,
            "total_vacancies": job.total_vacancies,
            "filled_positions": job.filled_positions,
            "remaining_vacancies": job.remaining_vacancies,
            "application_deadline": job.application_deadline,
            "employment_type": job.employment_type.value,
            "requirements_description": job.requirements_description,
            "required_skills": job.required_skills,
            "status": job.status.value,
            "published_at": job.published_at,
            "created_at": job.created_at,
            "updated_at": job.updated_at,
        }

    # ============================================================
    # EMPLOYER – UPDATE JOB
    # ============================================================
    @staticmethod
    def update_job(
        db: Session,
        job_id: str,
        employer_profile_id: str,
        data: EmployerJobUpdateRequest
    ) -> Job:
        job = db.query(Job).filter(
            Job.id == job_id,
            Job.employer_id == employer_profile_id,
            Job.deleted_at.is_(None)
        ).first()
        if not job:
            raise HTTPException(404, "Job not found or not owned")
        if job.status == JobStatus.CANCELLED:
            raise HTTPException(400, "Cannot update a cancelled job")
        update_data = data.model_dump(exclude_unset=True)
        if "description" in update_data:
            update_data["job_summary"] = update_data.pop("description")
        if "status" in update_data:
            update_data["status"] = update_data["status"].value
        if "employment_type" in update_data:
            update_data["employment_type"] = update_data["employment_type"].value
        for key, value in update_data.items():
            if hasattr(job, key):
                setattr(job, key, value)
        if "total_vacancies" in update_data:
            job.remaining_vacancies = job.total_vacancies - job.filled_positions
        db.commit()
        db.refresh(job)
        return job

    # ============================================================
    # EMPLOYER – DELETE JOB (Soft Delete)
    # ============================================================
    @staticmethod
    def delete_job(
        db: Session,
        job_id: str,
        employer_profile_id: str
    ) -> None:
        job = db.query(Job).filter(
            Job.id == job_id,
            Job.employer_id == employer_profile_id,
            Job.deleted_at.is_(None)
        ).first()
        if not job:
            raise HTTPException(404, "Job not found or not owned")
        if job.status not in [JobStatus.DRAFT, JobStatus.CANCELLED]:
            raise HTTPException(400, f"Cannot delete job with status '{job.status.value}'")
        job.deleted_at = datetime.utcnow()
        db.commit()

    # ============================================================
    # EMPLOYER – UPDATE JOB STATUS
    # ============================================================
    @staticmethod
    def update_job_status(
        db: Session,
        job_id: str,
        employer_profile_id: str,
        new_status: str
    ) -> Job:
        job = db.query(Job).filter(
            Job.id == job_id,
            Job.employer_id == employer_profile_id,
            Job.deleted_at.is_(None)
        ).first()
        if not job:
            raise HTTPException(404, "Job not found or not owned")
        old_status = job.status.value
        valid_transitions = {
            "draft": ["review", "published"],
            "review": ["draft", "published"],
            "published": ["review"],
        }
        if new_status not in valid_transitions.get(old_status, []):
            raise HTTPException(400, f"Invalid transition from '{old_status}' to '{new_status}'")
        if new_status == "published" and job.published_at is None:
            job.published_at = datetime.utcnow()
        job.status = JobStatus(new_status)
        db.commit()
        db.refresh(job)
        return job

    # ============================================================
    # EMPLOYEE – GET AVAILABLE JOBS
    # ============================================================
    @staticmethod
    def get_available_jobs(
        db: Session,
        country_id: Optional[str] = None,
        sort_by: str = "newest",
        search: Optional[str] = None,
        limit: int = 20,
        offset: int = 0,
    ) -> dict:
        # Hide jobs whose employer's user account is not ACTIVE.
        # Admin-posted jobs (employer_id IS NULL) always show.
        query = (
            db.query(Job)
            .outerjoin(EmployerProfile, Job.employer_id == EmployerProfile.id)
            .outerjoin(User, EmployerProfile.user_id == User.id)
            .filter(
                Job.status == JobStatus.PUBLISHED,
                Job.deleted_at.is_(None),
                Job.remaining_vacancies > 0,
                or_(
                    Job.employer_id.is_(None),
                    User.account_status == AccountStatus.ACTIVE,
                ),
            )
        )
        if country_id:
            query = query.filter(Job.country_id == country_id)
        if search:
            search_term = f"%{search}%"
            query = query.filter(
                (Job.title.ilike(search_term)) |
                (Job.company_name.ilike(search_term)) |
                (Job.location.ilike(search_term))
            )
        if sort_by == "newest":
            query = query.order_by(desc(Job.published_at), desc(Job.created_at))
        elif sort_by == "oldest":
            query = query.order_by(asc(Job.published_at))
        elif sort_by == "deadline":
            query = query.order_by(asc(Job.application_deadline))
        total = query.count()
        jobs = query.offset(offset).limit(limit).all()
        result = []
        for job in jobs:
            region_display = job.region.name if job.region else job.region_name
            result.append({
                "id": job.id,
                "title": job.title,
                "company_name": job.company_name,
                "country_name": job.country.name if job.country else None,
                "region_name": region_display,
                "location": job.location,
                "remaining_vacancies": job.remaining_vacancies,
                "application_deadline": job.application_deadline,
                "employment_type": job.employment_type.value,
                "required_skills": job.required_skills,
                "published_at": job.published_at,
            })
        return {"jobs": result, "total": total, "limit": limit, "offset": offset}

    # ============================================================
    # EMPLOYEE – GET JOB DETAIL
    # ============================================================
    @staticmethod
    def get_job_detail(db: Session, job_id: str) -> dict:
        # Same employer-status filter as get_available_jobs
        job = (
            db.query(Job)
            .outerjoin(EmployerProfile, Job.employer_id == EmployerProfile.id)
            .outerjoin(User, EmployerProfile.user_id == User.id)
            .filter(
                Job.id == job_id,
                Job.deleted_at.is_(None),
                or_(
                    Job.employer_id.is_(None),
                    User.account_status == AccountStatus.ACTIVE,
                ),
            )
            .first()
        )
        if not job:
            raise HTTPException(404, "Job not found")
        if job.status != JobStatus.PUBLISHED:
            raise HTTPException(403, "This job is not currently available")
        region_display = job.region.name if job.region else job.region_name
        return {
            "id": job.id,
            "job_reference": job.job_reference,
            "title": job.title,
            "company_name": job.company_name,
            "country_id": job.country_id,
            "country_name": job.country.name if job.country else None,
            "region_id": job.region_id,
            "region_name": region_display,
            "location": job.location,
            "total_vacancies": job.total_vacancies,
            "filled_positions": job.filled_positions,
            "remaining_vacancies": job.remaining_vacancies,
            "application_deadline": job.application_deadline,
            "employment_type": job.employment_type.value,
            "job_summary": job.job_summary,
            "requirements_description": job.requirements_description,
            "required_skills": job.required_skills,
            "status": job.status.value,
            "published_at": job.published_at,
            "created_at": job.created_at,
            "updated_at": job.updated_at,
        }

    # ============================================================
    # ADMIN – LIST JOBS BY STATUS
    # ============================================================
    @staticmethod
    def get_jobs_by_status(db: Session, status: str) -> List[dict]:
        q = db.query(Job).filter(Job.deleted_at.is_(None))

        if status and status != "all":
            q = q.filter(Job.status == status)

        jobs = q.order_by(desc(Job.created_at)).all()

        result = []
        for job in jobs:
            region_display = job.region.name if job.region else job.region_name
            status_val = (
                job.status.value if hasattr(job.status, "value") else str(job.status)
            )
            employment_val = (
                job.employment_type.value
                if hasattr(job.employment_type, "value")
                else str(job.employment_type)
            )

            result.append({
                "id": job.id,
                "title": job.title,
                "company_name": job.company_name,
                "country_name": job.country.name if job.country else None,
                "region_name": region_display,
                "location": job.location,
                "remaining_vacancies": job.remaining_vacancies or 0,
                "application_deadline": job.application_deadline,
                "employment_type": employment_val,
                "required_skills": job.required_skills,
                "status": status_val,
                "published_at": job.published_at,
                "created_at": job.created_at,
            })
        return result

    # ============================================================
    # ADMIN – APPROVE JOB
    # ============================================================
    @staticmethod
    def approve_job(db: Session, job_id: str) -> bool:
        job = db.query(Job).filter(Job.id == job_id, Job.deleted_at.is_(None)).first()
        if not job:
            return False
        if job.status not in ["review", "draft"]:
            return False
        job.status = "published"
        job.published_at = datetime.utcnow()
        db.commit()
        return True

    # ============================================================
    # ADMIN – REJECT JOB
    # ============================================================
    @staticmethod
    def reject_job(db: Session, job_id: str) -> bool:
        job = db.query(Job).filter(Job.id == job_id, Job.deleted_at.is_(None)).first()
        if not job:
            return False
        if job.status != "review":
            return False
        job.status = "draft"
        db.commit()
        return True