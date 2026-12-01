from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User, UserRole
from app.models.job import Job
from app.services.application_service import ApplicationService
from app.schemas.job_application import JobApplicationCreate, JobApplicationResponse

router = APIRouter(prefix="/applications", tags=["Job Applications"])


@router.post("/", response_model=JobApplicationResponse)
async def apply_to_job(
    data: JobApplicationCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != UserRole.EMPLOYEE:
        raise HTTPException(status_code=403, detail="Only employees can apply")
    application = ApplicationService.apply_to_job(db, current_user.id, data.job_id)

    # Get job details for response
    job = db.query(Job).filter(Job.id == data.job_id).first()
    return {
        "id": application.id,
        "application_reference": application.application_reference,
        "job_id": application.job_id,
        "job_title": job.title if job else "Unknown",
        "job_location": job.location if job else "Unknown",
        "status": application.status.value,
        "applied_at": application.applied_at,
        "reviewed_at": application.reviewed_at,
    }


@router.get("/", response_model=list[JobApplicationResponse])
async def get_my_applications(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != UserRole.EMPLOYEE:
        raise HTTPException(status_code=403, detail="Only employees can view applications")
    applications = ApplicationService.get_user_applications(db, current_user.id)
    result = []
    for app in applications:
        job = db.query(Job).filter(Job.id == app.job_id).first()
        result.append({
            "id": app.id,
            "application_reference": app.application_reference,
            "job_id": app.job_id,
            "job_title": job.title if job else "Unknown",
            "job_location": job.location if job else "Unknown",
            "status": app.status.value,
            "applied_at": app.applied_at,
            "reviewed_at": app.reviewed_at,
        })
    return result