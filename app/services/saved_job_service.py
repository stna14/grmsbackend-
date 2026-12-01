from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.saved_job import SavedJob
from app.models.employee import EmployeeProfile
from app.models.job import Job
from typing import List


class SavedJobService:
    @staticmethod
    def toggle_save(db: Session, user_id: str, job_id: str) -> dict:
        employee = db.query(EmployeeProfile).filter(EmployeeProfile.user_id == user_id).first()
        if not employee:
            raise HTTPException(status_code=404, detail="Employee profile not found")

        job = db.query(Job).filter(Job.id == job_id).first()
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")

        saved = db.query(SavedJob).filter(
            SavedJob.employee_id == employee.id,
            SavedJob.job_id == job_id
        ).first()

        if saved:
            db.delete(saved)
            db.commit()
            return {"saved": False}
        else:
            new_saved = SavedJob(employee_id=employee.id, job_id=job_id)
            db.add(new_saved)
            db.commit()
            return {"saved": True}

    @staticmethod
    def get_saved_job_ids(db: Session, user_id: str) -> List[str]:
        employee = db.query(EmployeeProfile).filter(EmployeeProfile.user_id == user_id).first()
        if not employee:
            return []
        saved = db.query(SavedJob.job_id).filter(SavedJob.employee_id == employee.id).all()
        return [s[0] for s in saved]

    @staticmethod
    def get_saved_jobs(db: Session, user_id: str) -> List[Job]:
        employee = db.query(EmployeeProfile).filter(EmployeeProfile.user_id == user_id).first()
        if not employee:
            return []
        saved = db.query(Job).join(SavedJob).filter(SavedJob.employee_id == employee.id).all()
        return saved