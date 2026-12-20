from contextlib import asynccontextmanager
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.core.config import settings
from app.core.database import engine, Base
from app.core.firebase import init_firebase  # 👈 ADDED — FCM Admin SDK
from app.models.verification_item import VerificationItem
from app.models.subscription import Subscription
# Import routers
from app.api.v1.uploads import router as uploads_router
from app.api.v1.jobs import router as jobs_router
from app.api.v1.config import router as config_router
from app.api.v1.auth import router as auth_router
from app.api.v1.employee import router as employee_router
from app.api.v1.applications import router as applications_router
from app.api.v1.saved_jobs import router as saved_jobs_router
from app.api.v1.employer import router as employer_router
from app.api.v1.notifications import router as notifications_router  # 👈 ADDED
from app.api.v1.subscriptions import router as subscriptions_router
from app.api.v1.support import router as support_router

# Import models so SQLAlchemy registers them before creation
from app.models.user import User
from app.models.reset_token import PasswordResetToken
from app.models.email_verification import EmailVerification
from app.models.configuration import (
    Country,
    Region,
    EducationLevel,
    ExperienceLevel,
    ContractType,
    Language,
    VehicleType,
    DocumentType
)
from app.models.employee import (
    EmployeeProfile,
    EmployeePersonalInformation
)
from app.models.employer import (
    EmployerProfile,
    EmployerCompanyProfile,
    EmployerIndividualProfile
)
from app.models.notification import Notification
from app.models.support import GuardSupportKnowledgeBase, GuardSupportChatLog


# ============================================================
# Ensure uploads directory exists BEFORE StaticFiles mounts it.
# This runs at import time (module load), which is what matters.
# ============================================================
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
os.makedirs(os.path.join(settings.UPLOAD_DIR, "employee"), exist_ok=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created (or already exist)")

    # Initialize Firebase Admin SDK (for FCM push notifications)
    init_firebase()

    print(f"✅ Uploads directory ready at {settings.UPLOAD_DIR}")

    yield  # Application handles requests here


app = FastAPI(
    title="GRMS Backend API",
    description="Guard Recruitment Management System",
    version="2.0.0",
    lifespan=lifespan
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static file mount for uploads (directory is guaranteed to exist above)
app.mount(
    "/uploads",
    StaticFiles(directory=settings.UPLOAD_DIR),
    name="uploads"
)

# Include Routers
app.include_router(auth_router, prefix="/api/v1")
app.include_router(employee_router, prefix="/api/v1")
app.include_router(config_router, prefix="/api/v1")
app.include_router(uploads_router, prefix="/api/v1")
app.include_router(jobs_router, prefix="/api/v1")
app.include_router(applications_router, prefix="/api/v1")
app.include_router(saved_jobs_router, prefix="/api/v1")
app.include_router(employer_router, prefix="/api/v1")
app.include_router(notifications_router, prefix="/api/v1")  # 👈 ADDED
app.include_router(subscriptions_router, prefix="/api/v1")
app.include_router(support_router, prefix="/api/v1")

from app.api.v1 import admin
app.include_router(admin.router, prefix="/api/v1")


@app.get("/")
async def root():
    return {"message": "GRMS API is running", "version": "2.0.0"}


# 🚨 Fixed this route to accept both GET and HEAD requests
@app.api_route("/health", methods=["GET", "HEAD"])
async def health():
    return {"status": "ok"}
