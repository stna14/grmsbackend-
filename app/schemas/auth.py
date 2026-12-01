from pydantic import BaseModel, EmailStr, Field, model_validator
from typing import Optional
from datetime import datetime
import phonenumbers
from phonenumbers.phonenumberutil import NumberParseException
from app.utilities.password_validator import PasswordValidator

# ============================================================
# 1. REQUEST SCHEMAS
# ============================================================

class PhoneNumber(BaseModel):
    country_code: str = Field(..., description="Country code without +, e.g., '255'")
    number: str = Field(..., min_length=7, max_length=15)

    @model_validator(mode='after')
    def validate_phone(self):
        try:
            full_number = f"+{self.country_code}{self.number}"
            # ✅ Use a default region if country_code is missing (fallback to 'TZ')
            region = self.country_code or "TZ"
            parsed = phonenumbers.parse(full_number, region)
            # ✅ Use is_possible_number (lenient) instead of is_valid_number
            if not phonenumbers.is_possible_number(parsed):
                raise ValueError("Phone number is not possible")
            return self
        except NumberParseException:
            # If parsing fails, try with default region 'TZ'
            try:
                parsed = phonenumbers.parse(full_number, "TZ")
                if not phonenumbers.is_possible_number(parsed):
                    raise ValueError("Phone number is not possible")
                return self
            except NumberParseException:
                raise ValueError("Invalid phone number format")
        except Exception:
            raise ValueError("Invalid phone number format")

    def get_full_number(self) -> str:
        return f"+{self.country_code}{self.number}"


class LoginRequest(BaseModel):
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, min_length=8, max_length=20)
    password: str = Field(..., min_length=8)

    @model_validator(mode='after')
    def validate_identifier(self):
        if self.email is None and self.phone is None:
            raise ValueError('Either email or phone must be provided')
        return self


class RegisterRequest(BaseModel):
    email: EmailStr
    phone: PhoneNumber
    password: str = Field(..., min_length=8)
    role: str = Field(..., pattern='^(employer|employee|EMPLOYER|EMPLOYEE)$')
    otp_channel: Optional[str] = "email"

    @model_validator(mode='after')
    def validate_password_strength(self):
        is_valid, message = PasswordValidator.validate(self.password)
        if not is_valid:
            raise ValueError(message)
        return self


class ChangePasswordRequest(BaseModel):
    current_password: str = Field(..., min_length=8)
    new_password: str = Field(..., min_length=8)

    @model_validator(mode='after')
    def validate_new_password_strength(self):
        is_valid, message = PasswordValidator.validate(self.new_password)
        if not is_valid:
            raise ValueError(message)
        return self


class VerifyEmailRequest(BaseModel):
    email: EmailStr
    code: str = Field(..., min_length=6, max_length=6)


class ResendVerificationRequest(BaseModel):
    email: EmailStr
    otp_channel: Optional[str] = "email"


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(..., min_length=8)

    @model_validator(mode='after')
    def validate_new_password_strength(self):
        is_valid, message = PasswordValidator.validate(self.new_password)
        if not is_valid:
            raise ValueError(message)
        return self


# ============================================================
# CHANGE EMAIL & PHONE
# ============================================================

class InitiateEmailChangeRequest(BaseModel):
    new_email: EmailStr

class ConfirmEmailChangeRequest(BaseModel):
    new_email: EmailStr
    code: str = Field(..., min_length=6, max_length=6)

class ChangePhoneRequest(BaseModel):
    new_phone: PhoneNumber


# ============================================================
# 2. RESPONSE SCHEMAS
# ============================================================

class UserResponse(BaseModel):
    id: str
    email: Optional[str] = None
    phone: Optional[str] = None
    role: str
    account_status: str
    email_verified: bool
    phone_verified: bool
    last_login_at: Optional[datetime] = None
    created_at: datetime
    has_active_subscription: bool = False
    subscription_tier: Optional[str] = None

    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


class MessageResponse(BaseModel):
    message: str
    success: bool = True