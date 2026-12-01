from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User, UserRole
from app.services.saved_job_service import SavedJobService

router = APIRouter(prefix="/saved-jobs", tags=["Saved Jobs"])


@router.get("/")
async def get_saved_job_ids(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != UserRole.EMPLOYEE:
        raise HTTPException(status_code=403, detail="Only employees can access saved jobs")
    ids = SavedJobService.get_saved_job_ids(db, current_user.id)
    return {"saved_job_ids": ids}


@router.post("/{job_id}/toggle")
async def toggle_saved_job(
    job_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != UserRole.EMPLOYEE:
        raise HTTPException(status_code=403, detail="Only employees can save jobs")
    result = SavedJobService.toggle_save(db, current_user.id, job_id)
    return result