from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import datetime
import uuid
import random
import string
from typing import Optional, List

from app.models.job import Job
from app.models.job_application import JobApplication, ApplicationStatus
from app.models.employee import (
    EmployeeProfile,
    EmployeePersonalInformation,
)
from app.models.employer import EmployerProfile
from app.services.notification_service import NotificationService


class ApplicationService:

    @staticmethod
    def generate_reference() -> str:
        timestamp = datetime.now().strftime("%Y%m%d")
        rand = ''.join(random.choices(string.digits, k=4))
        return f"APP-{timestamp}-{rand}"

    @staticmethod
    def apply_to_job(db: Session, user_id: str, job_id: str) -> JobApplication:
        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        if job.status not in ["published", "applications_open"]:
            raise HTTPException(status_code=400, detail="Job is not open for applications")
        if job.remaining_vacancies <= 0:
            raise HTTPException(status_code=400, detail="No vacancies remaining")

        existing = db.query(JobApplication).filter(
            JobApplication.job_id == job_id,
            JobApplication.employee_id == EmployeeProfile.id
        ).join(EmployeeProfile, EmployeeProfile.id == JobApplication.employee_id) \
         .filter(EmployeeProfile.user_id == user_id).first()
        if existing:
            raise HTTPException(status_code=400, detail="You have already applied to this job")

        employee = db.query(EmployeeProfile).filter(EmployeeProfile.user_id == user_id).first()
        if not employee:
            raise HTTPException(status_code=400, detail="Employee profile not found")

        ref = ApplicationService.generate_reference()
        application = JobApplication(
            id=str(uuid.uuid4()),
            application_reference=ref,
            job_id=job_id,
            employee_id=employee.id,
            status=ApplicationStatus.SUBMITTED.value,
            applied_at=datetime.utcnow()
        )
        db.add(application)
        db.commit()
        db.refresh(application)

        # 🔔 Notify employer if the job is linked to one
        try:
            if job.employer_id:
                employer_profile = db.query(EmployerProfile).filter(
                    EmployerProfile.id == job.employer_id
                ).first()
                if employer_profile and employer_profile.user_id:
                    personal = db.query(EmployeePersonalInformation).filter(
                        EmployeePersonalInformation.employee_id == employee.id
                    ).first()
                    emp_name = personal.full_name if personal else "Someone"
                    NotificationService.notify_employer_new_application(
                        db,
                        employer_user_id=employer_profile.user_id,
                        employee_name=emp_name,
                        job_title=job.title,
                        application_id=application.id,
                        job_id=job.id,
                    )
        except Exception as e:
            print(f"⚠️ Notification hook failed (apply_to_job): {e}")

        return application

    @staticmethod
    def get_user_applications(db: Session, user_id: str) -> list:
        employee = db.query(EmployeeProfile).filter(EmployeeProfile.user_id == user_id).first()
        if not employee:
            return []
        applications = db.query(JobApplication).filter(
            JobApplication.employee_id == employee.id
        ).order_by(JobApplication.applied_at.desc()).all()
        return applications

    # ========== Employer views applications ==========
    @staticmethod
    def get_employer_applications(
        db: Session,
        user_id: str,
        job_id: Optional[str] = None,
        status: Optional[str] = None
    ) -> List[dict]:
        employer = db.query(EmployerProfile).filter(EmployerProfile.user_id == user_id).first()
        if not employer:
            return []

        query = db.query(JobApplication).join(Job, JobApplication.job_id == Job.id).filter(
            Job.employer_id == employer.id,
            Job.deleted_at.is_(None)
        )

        if job_id:
            query = query.filter(JobApplication.job_id == job_id)
        if status:
            query = query.filter(JobApplication.status == status)

        applications = query.order_by(JobApplication.applied_at.desc()).all()

        result = []
        for app in applications:
            employee_name = None
            employee_email = None
            employee_phone = None
            employee_region = None

            if app.employee:
                personal_info = db.query(EmployeePersonalInformation).filter(
                    EmployeePersonalInformation.employee_id == app.employee.id
                ).first()
                if personal_info:
                    employee_name = personal_info.full_name
                    employee_phone = personal_info.phone
                    employee_region = personal_info.region_name
                if app.employee.user:
                    employee_email = app.employee.user.email

            result.append({
                "id": app.id,
                "application_reference": app.application_reference,
                "job_id": app.job_id,
                "job_title": app.job.title,
                "job_location": app.job.location,
                "company_name": app.job.company_name,
                "status": app.status,
                "applied_at": app.applied_at,
                "reviewed_at": app.reviewed_at,
                "employee_name": employee_name,
                "employee_email": employee_email,
                "employee_phone": employee_phone,
                "employee_region": employee_region,
                "employee_id": app.employee_id,
            })
        return result

    # ========== Employer updates application status (with vacancy handling) ==========
    @staticmethod
    def update_application_status(db: Session, application_id: str, employer_user_id: str, new_status: str) -> bool:
        # Fetch application with job
        app = db.query(JobApplication).join(Job, JobApplication.job_id == Job.id).filter(
            JobApplication.id == application_id
        ).first()
        if not app:
            return False

        employer = db.query(EmployerProfile).filter(EmployerProfile.user_id == employer_user_id).first()
        if not employer or app.job.employer_id != employer.id:
            return False

        allowed = ["under_review", "accepted", "rejected"]
        if new_status not in allowed:
            return False

        # ✅ If accepting, update job vacancies
        if new_status == "accepted":
            job = app.job
            if job.remaining_vacancies <= 0:
                raise HTTPException(status_code=400, detail="No vacancies remaining for this job")
            job.filled_positions += 1
            job.remaining_vacancies = job.total_vacancies - job.filled_positions
            # If all vacancies filled, mark job as filled
            if job.remaining_vacancies == 0:
                job.status = "filled"

        # ✅ Store the value (lowercase) not the enum name
        app.status = new_status
        app.reviewed_at = datetime.utcnow()
        db.commit()

        # 🔔 Notify employee about status change
        try:
            employee_profile = db.query(EmployeeProfile).filter(
                EmployeeProfile.id == app.employee_id
            ).first()
            if employee_profile and employee_profile.user_id:
                job = app.job
                NotificationService.notify_employee_application_status(
                    db,
                    employee_user_id=employee_profile.user_id,
                    new_status=new_status,
                    job_title=job.title if job else "the job",
                    company_name=job.company_name if job else "",
                    application_id=app.id,
                    job_id=app.job_id,
                )
        except Exception as e:
            print(f"⚠️ Notification hook failed (employer update_application_status): {e}")

        return True