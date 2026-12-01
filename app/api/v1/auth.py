from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.services.auth_service import AuthService
from app.schemas.auth import (
    LoginRequest,
    RegisterRequest,
    ChangePasswordRequest,
    ForgotPasswordRequest,
    ResetPasswordRequest,
    VerifyEmailRequest,
    ResendVerificationRequest,
    TokenResponse,
    UserResponse,
    MessageResponse,
    InitiateEmailChangeRequest,
    ConfirmEmailChangeRequest,
    ChangePhoneRequest,
)
from app.schemas.notification import (
    NotificationPreferencesResponse,
    NotificationPreferencesUpdate,
)

router = APIRouter(prefix="/auth", tags=["Authentication"])

templates = Jinja2Templates(directory="app/templates")

# ============================================================
# 1. REGISTER & LOGIN
# ============================================================

@router.post("/register", response_model=MessageResponse, status_code=200)
async def register(request: RegisterRequest, db: Session = Depends(get_db)):
    """
    Step 1: Send OTP. No user is created yet.
    """
    result = AuthService.register(db, request)
    return MessageResponse(message=result["message"], success=result["success"])

@router.post("/login", response_model=TokenResponse)
async def login(request: LoginRequest, db: Session = Depends(get_db)):
    return AuthService.login(db, request.email or request.phone, request.password)

@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    return UserResponse.model_validate(current_user)

# ============================================================
# 2. EMAIL VERIFICATION (NEW FLOW)
# ============================================================

@router.post("/verify-email", response_model=TokenResponse)
async def verify_email(
    request: VerifyEmailRequest,
    db: Session = Depends(get_db)
):
    """
    Step 2: Verify OTP, create real user, auto-login, return JWT.
    """
    result = AuthService.verify_email(db, request.email, request.code)
    # result already has access_token, token_type, user (a UserResponse instance)
    return TokenResponse(
        access_token=result["access_token"],
        token_type=result["token_type"],
        user=result["user"]
    )

@router.post("/resend-verification", response_model=MessageResponse)
async def resend_verification(
    request: ResendVerificationRequest,
    db: Session = Depends(get_db)
):
    result = AuthService.resend_verification(db, request.email, request.otp_channel)
    return MessageResponse(message=result["message"], success=result["success"])

# ============================================================
# 3. CHANGE PASSWORD
# ============================================================

@router.post("/change-password", response_model=MessageResponse)
async def change_password(
    request: ChangePasswordRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    AuthService.change_password(db, current_user, request.current_password, request.new_password)
    return MessageResponse(message="Password changed successfully")

# ============================================================
# 4. DELETE ACCOUNT
# ============================================================

@router.delete("/delete-account", response_model=MessageResponse)
async def delete_account(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    AuthService.delete_account(db, current_user)
    return MessageResponse(
        message="Your account has been deleted successfully. We're sorry to see you go."
    )

# ============================================================
# 5. FORGOT PASSWORD
# ============================================================

@router.post("/forgot-password", response_model=MessageResponse)
async def forgot_password(
    request: ForgotPasswordRequest,
    db: Session = Depends(get_db)
):
    result = AuthService.create_reset_token(db, request.email)
    return MessageResponse(message=result["message"], success=result["success"])

@router.get("/reset-password", response_class=HTMLResponse)
async def reset_password_page(request: Request):
    return templates.TemplateResponse("reset_password.html", {"request": request})

@router.post("/reset-password", response_model=MessageResponse)
async def reset_password(
    request: ResetPasswordRequest,
    db: Session = Depends(get_db)
):
    AuthService.reset_password(db, request.token, request.new_password)
    return MessageResponse(message="Password reset successfully", success=True)

# ============================================================
# 6. LOGOUT
# ============================================================

@router.post("/logout", response_model=MessageResponse)
async def logout():
    return MessageResponse(message="Logged out successfully. Please discard your token.")

# ============================================================
# 7. CHANGE EMAIL (OTP flow, authenticated)
# ============================================================

@router.post("/change-email/initiate", response_model=MessageResponse)
async def initiate_email_change(
    request: InitiateEmailChangeRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    result = AuthService.initiate_email_change(db, current_user, request.new_email)
    return MessageResponse(message=result["message"], success=result["success"])

@router.post("/change-email/confirm", response_model=MessageResponse)
async def confirm_email_change(
    request: ConfirmEmailChangeRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    result = AuthService.confirm_email_change(db, current_user, request.new_email, request.code)
    return MessageResponse(message=result["message"], success=result["success"])

# ============================================================
# 8. CHANGE PHONE (No OTP, authenticated)
# ============================================================

@router.post("/change-phone", response_model=MessageResponse)
async def change_phone(
    request: ChangePhoneRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    new_phone_full = request.new_phone.get_full_number()
    result = AuthService.change_phone(db, current_user, new_phone_full)
    return MessageResponse(message=result["message"], success=result["success"])

# ============================================================
# 9. NOTIFICATION PREFERENCES
# ============================================================

@router.get("/notification-preferences", response_model=NotificationPreferencesResponse)
async def get_notification_preferences(
    current_user: User = Depends(get_current_user),
):
    """Get the current user's notification preferences."""
    return NotificationPreferencesResponse(
        notifications_enabled=current_user.notifications_enabled,
        notify_new_jobs=current_user.notify_new_jobs,
        notify_application_updates=current_user.notify_application_updates,
    )

@router.patch("/notification-preferences", response_model=NotificationPreferencesResponse)
async def update_notification_preferences(
    data: NotificationPreferencesUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Update the current user's notification preferences (partial update)."""
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(current_user, key, value)
    db.commit()
    db.refresh(current_user)

    return NotificationPreferencesResponse(
        notifications_enabled=current_user.notifications_enabled,
        notify_new_jobs=current_user.notify_new_jobs,
        notify_application_updates=current_user.notify_application_updates,
    )