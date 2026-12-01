from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User, UserRole
from app.services.job_service import JobService
from app.schemas.job import JobResponse, JobListResponse

router = APIRouter(prefix="/jobs", tags=["Jobs"])


@router.get("/")
async def get_jobs(
    country_id: Optional[str] = Query(None, description="Filter by country ID"),
    sort_by: str = Query("newest", description="Sort by: newest, oldest, deadline"),
    search: Optional[str] = Query(None, description="Search by title, company, or location"),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != UserRole.EMPLOYEE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employees can access this endpoint"
        )

    result = JobService.get_available_jobs(
        db=db,
        country_id=country_id,
        sort_by=sort_by,
        search=search,
        limit=limit,
        offset=offset,
    )

    return result
@router.get("/{job_id}")
async def get_job_detail(
    job_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != UserRole.EMPLOYEE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only employees can access this endpoint"
        )

    return JobService.get_job_detail(db, job_id)