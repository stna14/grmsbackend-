from fastapi import APIRouter

api_router = APIRouter()

# Authentication
from app.api.v1.auth import router as auth_router
api_router.include_router(auth_router, prefix="/auth", tags=["Authentication"])

# Employee registration
from app.api.v1.employee import router as employee_router
api_router.include_router(employee_router, prefix="/employee", tags=["Employee"])

# Uploads (shared)
from app.api.v1.uploads import router as uploads_router
api_router.include_router(uploads_router, prefix="/uploads", tags=["Uploads"])

# Employer registration (new)
from app.api.v1.employer import router as employer_router
api_router.include_router(employer_router, prefix="/employer", tags=["Employer"])
