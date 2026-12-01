# app/schemas/notification.py
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


# ============================================================
# 1. NOTIFICATION PREFERENCES (existing — user settings)
# ============================================================

class NotificationPreferencesResponse(BaseModel):
    notifications_enabled: bool = True
    notify_new_jobs: bool = True
    notify_application_updates: bool = True

    class Config:
        from_attributes = True


class NotificationPreferencesUpdate(BaseModel):
    notifications_enabled: Optional[bool] = None
    notify_new_jobs: Optional[bool] = None
    notify_application_updates: Optional[bool] = None


# ============================================================
# 2. NOTIFICATIONS (new — actual notification records)
# ============================================================

class NotificationResponse(BaseModel):
    """A single notification record."""
    id: str
    type: str                                    # 'application_status' | 'new_application' | 'new_job' | 'new_signup' | 'system'
    title: str
    body: Optional[str] = None
    related_entity_type: Optional[str] = None    # 'job' | 'application' | 'employee' | 'employer' | 'user'
    related_entity_id: Optional[str] = None
    is_read: bool = False
    created_at: datetime
    read_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class NotificationListResponse(BaseModel):
    """List of notifications + unread count."""
    items: List[NotificationResponse]
    unread_count: int = 0
    total: int = 0


class NotificationUnreadCountResponse(BaseModel):
    """Just the badge count."""
    unread_count: int = 0


class MarkReadResponse(BaseModel):
    """Response after marking one/all as read."""
    success: bool = True
    message: str = "Notification marked as read"
    unread_count: int = 0


# ============================================================
# 3. DEVICE TOKENS (FCM push notifications)
# ============================================================

class DeviceTokenRequest(BaseModel):
    """Body for POST /api/v1/notifications/register-device"""
    token: str
    platform: Optional[str] = None  # 'android' | 'ios'


class DeviceTokenResponse(BaseModel):
    """Response after registering a device token."""
    success: bool = True
    message: str = "Device registered for push notifications"