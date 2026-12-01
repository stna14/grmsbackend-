from datetime import datetime, timedelta
from typing import Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
import secrets
import phonenumbers
from phonenumbers.phonenumberutil import NumberParseException
from app.services.sms_service import SMSService
from app.models.user import User, UserRole, AccountStatus
from app.models.reset_token import PasswordResetToken
from app.models.email_verification import EmailVerification
from app.models.pending_profile_change import PendingProfileChange, ChangeType
from app.models.pending_registration import PendingRegistration

from app.core.security import hash_password, verify_password, create_access_token, validate_token
from app.schemas.auth import RegisterRequest, UserResponse
from app.services.email_service import EmailService
from app.services.notification_service import NotificationService
from app.services.subscription_service import SubscriptionService


class AuthService:
    """Authentication service with email verification via pending registrations"""

    @staticmethod
    def authenticate_user(db: Session, identifier: str, password: str) -> Optional[User]:
        user = db.query(User).filter(
            (User.email == identifier) | (User.phone == identifier)
        ).first()
        if not user:
            return None
        if user.account_status == AccountStatus.SUSPENDED:
            return None
        if user.account_status == AccountStatus.DELETED:
            return None
        if not verify_password(password, user.password_hash):
            return None
        return user

    @staticmethod
    def login(db: Session, identifier: str, password: str) -> dict:
        user = AuthService.authenticate_user(db, identifier, password)
        if not user:
            raise HTTPException(status_code=401, detail="Invalid credentials")

        if user.role != UserRole.ADMIN and not user.email_verified:
            raise HTTPException(
                status_code=403,
                detail="Email not verified. Please verify your email first."
            )

        user.last_login_at = datetime.utcnow()
        db.commit()
        db.refresh(user)

        token_data = {"sub": str(user.id), "role": user.role.value}
        access_token = create_access_token(token_data)
        active_subscription = SubscriptionService.get_active_subscription(db, user.id)

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "id": str(user.id),
                "email": user.email,
                "phone": user.phone,
                "role": user.role.value,
                "account_status": user.account_status.value,
                "email_verified": user.email_verified,
                "phone_verified": user.phone_verified,
                "last_login_at": user.last_login_at,
                "created_at": user.created_at,
                "has_active_subscription": active_subscription is not None,
                "subscription_tier": (
                    active_subscription.tier.value if active_subscription else None
                ),
            }
        }

    # ============================================================
    #  REGISTRATION – NEW PENDING FLOW (user NOT saved until OTP is verified)
    # ============================================================

    @staticmethod
    def register(db: Session, data: RegisterRequest) -> dict:
        """
        Step 1: Validate uniqueness against REAL users, save temporarily,
        send OTP. User is NOT created in the users table yet.
        Phone validation is lenient – accepts numbers starting with 6.
        """
        # 🔒 Block admin self-registration — admin exists only via DB seed
        if data.role.upper() == 'ADMIN':
            raise HTTPException(
                status_code=403,
                detail="Admin registration is disabled."
            )

        # Check if email already exists in REAL users
        if db.query(User).filter(User.email == data.email).first():
            raise HTTPException(status_code=400, detail="Email already registered")

        # Check if phone already exists in REAL users
        phone_full = data.phone.get_full_number()
        if db.query(User).filter(User.phone == phone_full).first():
            raise HTTPException(status_code=400, detail="Phone already registered")

        # ✅ Phone validation using phonenumbers (lenient)
        try:
            region = data.phone.country_code or "TZ"
            parsed = phonenumbers.parse(phone_full, region)
            if not phonenumbers.is_possible_number(parsed):
                raise HTTPException(status_code=400, detail="Phone number is not possible")
        except NumberParseException:
            try:
                parsed = phonenumbers.parse(phone_full, "TZ")
                if not phonenumbers.is_possible_number(parsed):
                    raise HTTPException(status_code=400, detail="Phone number is not possible")
            except NumberParseException:
                raise HTTPException(status_code=400, detail="Invalid phone number format")

        # ✅ Delete any OLD pending record for this email to avoid duplicates
        db.query(PendingRegistration).filter(PendingRegistration.email == data.email).delete()

        # Hash password
        hashed = hash_password(data.password)

        # Generate OTP
        code = PendingRegistration.generate_code()
        expires = datetime.utcnow() + timedelta(minutes=30)

        pending = PendingRegistration(
            email=data.email,
            phone=phone_full,
            password_hash=hashed,
            role=data.role,
            phone_country_code=data.phone.country_code,
            phone_number=data.phone.number,
            code=code,
            expires_at=expires,
        )
        db.add(pending)
        db.commit()
        db.refresh(pending)

        channel = "sms" if data.otp_channel == "sms" else "email"
        if channel == "sms":
            delivery_result = SMSService.send_otp_sms(
                phone_number=phone_full,
                code=code
            )
        else:
            name = data.email.split('@')[0]
            delivery_result = EmailService.send_verification_code(
                to_email=data.email,
                code=code,
                name=name
            )

        if not delivery_result.get("success"):
            db.delete(pending)
            db.commit()
            raise HTTPException(
                status_code=500,
                detail=f"Failed to send verification {channel}. Please try again."
            )

        return {"message": f"OTP sent via {channel}", "success": True}

    @staticmethod
    def verify_email(db: Session, email: str, code: str) -> dict:
        """
        Step 2: Verify OTP, then create the REAL user, auto-login,
        and delete the pending record.
        """
        pending = db.query(PendingRegistration).filter(
            PendingRegistration.email == email,
            PendingRegistration.code == code
        ).first()

        if not pending:
            raise HTTPException(status_code=400, detail="Invalid verification code")

        if pending.is_expired():
            db.delete(pending)
            db.commit()
            raise HTTPException(status_code=400, detail="Verification code expired")

        # Double-check that a user wasn't created simultaneously
        if db.query(User).filter(User.email == email).first():
            db.delete(pending)
            db.commit()
            raise HTTPException(status_code=400, detail="Email already registered")

        # ✅ Create the REAL user
        try:
            role_enum = UserRole(pending.role)
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid role in pending record")

        user = User(
            email=pending.email,
            phone=pending.phone,
            password_hash=pending.password_hash,
            role=role_enum,
            account_status=AccountStatus.ACTIVE,
            email_verified=True,
            phone_verified=False,
        )
        db.add(user)
        db.commit()
        db.refresh(user)

        # Delete the pending record
        db.delete(pending)
        db.commit()

        # Send welcome email (don't block on failure)
        name = user.email.split('@')[0] if user.email else "User"
        welcome_result = EmailService.send_welcome_email(to_email=user.email, name=name)
        if not welcome_result.get("success"):
            print(f"⚠️ Failed to send welcome email: {welcome_result.get('error')}")

        # 🔔 Notify admins about new signup
        try:
            NotificationService.notify_admins_new_signup(
                db,
                role=user.role.value,
                display_name=name,
                user_id=user.id,
            )
        except Exception as e:
            print(f"⚠️ Notification hook failed (verify_email): {e}")

        # ✅ Auto-login: generate JWT token
        token_data = {"sub": str(user.id), "role": user.role.value}
        access_token = create_access_token(token_data)

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": UserResponse.model_validate(user)
        }

    @staticmethod
    def resend_verification(db: Session, email: str, otp_channel: str = "email") -> dict:
        """Resend OTP for a pending registration."""
        pending = db.query(PendingRegistration).filter(PendingRegistration.email == email).first()
        if not pending:
            raise HTTPException(status_code=404, detail="No pending registration found")

        if pending.is_expired():
            db.delete(pending)
            db.commit()
            raise HTTPException(
                status_code=400,
                detail="Pending registration expired. Please re-register."
            )

        new_code = PendingRegistration.generate_code()
        pending.code = new_code
        pending.expires_at = datetime.utcnow() + timedelta(minutes=30)
        db.commit()

        otp_channel = "sms" if otp_channel == "sms" else "email"
        if otp_channel == "sms":
            delivery_result = SMSService.send_otp_sms(
                phone_number=pending.phone,
                code=new_code
            )
        else:
            name = pending.email.split('@')[0]
            delivery_result = EmailService.send_verification_code(
                to_email=pending.email,
                code=new_code,
                name=name
            )

        if not delivery_result.get("success"):
            raise HTTPException(
                status_code=500,
                detail=f"Failed to send verification {otp_channel}. Please try again."
            )

        return {"message": f"New OTP sent via {otp_channel}", "success": True}

    # ============================================================
    #  GET CURRENT USER
    # ============================================================

    @staticmethod
    def get_current_user(db: Session, token: str) -> User:
        payload = validate_token(token)
        if not payload:
            raise HTTPException(status_code=401, detail="Invalid authentication token")
        user_id = payload.get("sub")
        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid token payload")
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=401, detail="User not found")
        if user.account_status == AccountStatus.SUSPENDED:
            raise HTTPException(status_code=403, detail="Account suspended")
        if user.account_status == AccountStatus.DELETED:
            raise HTTPException(status_code=403, detail="Account has been deleted")
        active_subscription = SubscriptionService.get_active_subscription(db, user.id)
        user.has_active_subscription = active_subscription is not None
        user.subscription_tier = (
            active_subscription.tier.value if active_subscription else None
        )
        return user

    # ============================================================
    #  CHANGE PASSWORD
    # ============================================================

    @staticmethod
    def change_password(db: Session, user: User, current_password: str, new_password: str) -> bool:
        if not verify_password(current_password, user.password_hash):
            raise HTTPException(status_code=400, detail="Current password is incorrect")
        user.password_hash = hash_password(new_password)
        db.commit()
        return True

    # ============================================================
    #  FORGOT PASSWORD
    # ============================================================

    @staticmethod
    def create_reset_token(db: Session, email: str) -> dict:
        user = db.query(User).filter(User.email == email).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        db.query(PasswordResetToken).filter(
            PasswordResetToken.user_id == user.id,
            PasswordResetToken.used_at.is_(None),
            PasswordResetToken.expires_at > datetime.utcnow()
        ).delete()

        token = secrets.token_urlsafe(32)
        reset_token = PasswordResetToken(
            user_id=user.id,
            token=token,
            expires_at=datetime.utcnow() + timedelta(hours=1)
        )
        db.add(reset_token)
        db.commit()

        name = user.email.split('@')[0] if user.email else "User"
        email_result = EmailService.send_password_reset(
            to_email=user.email,
            token=token,
            name=name
        )

        if not email_result.get("success"):
            print(f"⚠️ Failed to send reset email: {email_result.get('error')}")
            raise HTTPException(
                status_code=500,
                detail="Failed to send password reset email. Please try again."
            )

        return {
            "message": "Password reset link sent to your email",
            "success": True
        }

    @staticmethod
    def reset_password(db: Session, token: str, new_password: str) -> bool:
        reset_token = db.query(PasswordResetToken).filter(
            PasswordResetToken.token == token,
            PasswordResetToken.used_at.is_(None)
        ).first()

        if not reset_token:
            raise HTTPException(status_code=400, detail="Invalid or expired token")

        if reset_token.is_expired():
            raise HTTPException(status_code=400, detail="Token has expired")

        user = db.query(User).filter(User.id == reset_token.user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        user.password_hash = hash_password(new_password)
        reset_token.used_at = datetime.utcnow()
        db.commit()
        return True

    # ============================================================
    #  DELETE ACCOUNT (Soft Delete)
    # ============================================================

    @staticmethod
    def delete_account(db: Session, user: User) -> bool:
        user.account_status = AccountStatus.DELETED
        user.email = f"deleted_{user.id[:8]}@deleted.jrms"
        user.phone = None
        user.email_verified = False
        user.phone_verified = False

        db.query(EmailVerification).filter(
            EmailVerification.user_id == user.id
        ).delete()

        db.query(PasswordResetToken).filter(
            PasswordResetToken.user_id == user.id
        ).delete()

        db.commit()
        return True

    # ============================================================
    #  CHANGE EMAIL (OTP flow, user is logged in)
    # ============================================================

    @staticmethod
    def initiate_email_change(db: Session, user: User, new_email: str) -> dict:
        existing = db.query(User).filter(User.email == new_email).first()
        if existing and existing.id != user.id:
            raise HTTPException(status_code=400, detail="Email already in use")

        db.query(PendingProfileChange).filter(
            PendingProfileChange.user_id == user.id,
            PendingProfileChange.change_type == ChangeType.EMAIL,
            PendingProfileChange.new_value == new_email
        ).delete()

        code = PendingProfileChange.generate_code()
        expires = datetime.utcnow() + timedelta(minutes=30)
        pending = PendingProfileChange(
            user_id=user.id,
            change_type=ChangeType.EMAIL,
            new_value=new_email,
            code=code,
            expires_at=expires
        )
        db.add(pending)
        db.commit()

        name = user.email.split('@')[0] if user.email else "User"
        email_result = EmailService.send_verification_code(
            to_email=new_email,
            code=code,
            name=name
        )
        if not email_result.get("success"):
            db.delete(pending)
            db.commit()
            raise HTTPException(status_code=500, detail="Failed to send verification email")

        return {"message": "Verification code sent to your new email", "success": True}

    @staticmethod
    def confirm_email_change(db: Session, user: User, new_email: str, code: str) -> dict:
        pending = db.query(PendingProfileChange).filter(
            PendingProfileChange.user_id == user.id,
            PendingProfileChange.new_value == new_email,
            PendingProfileChange.change_type == ChangeType.EMAIL,
            PendingProfileChange.code == code
        ).first()
        if not pending:
            raise HTTPException(status_code=400, detail="Invalid or expired code")
        if pending.is_expired():
            db.delete(pending)
            db.commit()
            raise HTTPException(status_code=400, detail="Code has expired")

        user.email = new_email
        user.email_verified = True
        db.delete(pending)
        db.commit()
        return {"message": "Email changed successfully", "success": True}

    # ============================================================
    #  CHANGE PHONE (No OTP, user is logged in)
    # ============================================================

    @staticmethod
    def change_phone(db: Session, user: User, new_phone: str) -> dict:
        existing = db.query(User).filter(User.phone == new_phone).first()
        if existing and existing.id != user.id:
            raise HTTPException(status_code=400, detail="Phone number already in use")

        user.phone = new_phone
        user.phone_verified = True
        db.commit()
        return {"message": "Phone number changed successfully", "success": True}