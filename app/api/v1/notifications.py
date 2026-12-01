# app/api/v1/notifications.py
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import Optional

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.models.device_token import DeviceToken
from app.services.notification_service import NotificationService
from app.schemas.notification import (
    NotificationListResponse,
    NotificationResponse,
    NotificationUnreadCountResponse,
    MarkReadResponse,
    DeviceTokenRequest,
    DeviceTokenResponse,
)

router = APIRouter(prefix="/notifications", tags=["Notifications"])


# ============================================================
# 1. LIST MY NOTIFICATIONS
# ============================================================

@router.get("", response_model=NotificationListResponse)
async def list_my_notifications(
    only_unread: bool = Query(False, description="Filter to unread only"),
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    List notifications for the current user.
    Works for ADMIN, EMPLOYER, and EMPLOYEE — each sees only their own.
    """
    result = NotificationService.list_for_user(
        db,
        user_id=current_user.id,
        only_unread=only_unread,
        limit=limit,
        offset=offset,
    )

    return NotificationListResponse(
        items=[NotificationResponse.model_validate(n) for n in result["items"]],
        unread_count=result["unread_count"],
        total=result["total"],
    )


# ============================================================
# 2. UNREAD COUNT (for badge)
# ============================================================

@router.get("/unread-count", response_model=NotificationUnreadCountResponse)
async def get_unread_count(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    count = NotificationService.unread_count(db, current_user.id)
    return NotificationUnreadCountResponse(unread_count=count)


# ============================================================
# 3. MARK ONE AS READ
# ============================================================

@router.patch("/{notification_id}/read", response_model=MarkReadResponse)
async def mark_notification_read(
    notification_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    ok = NotificationService.mark_read(db, current_user.id, notification_id)
    if not ok:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            "Notification not found or not owned by you",
        )
    unread = NotificationService.unread_count(db, current_user.id)
    return MarkReadResponse(
        success=True,
        message="Notification marked as read",
        unread_count=unread,
    )


# ============================================================
# 4. MARK ALL AS READ
# ============================================================

@router.patch("/read-all", response_model=MarkReadResponse)
async def mark_all_notifications_read(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    updated = NotificationService.mark_all_read(db, current_user.id)
    return MarkReadResponse(
        success=True,
        message=f"{updated} notification(s) marked as read",
        unread_count=0,
    )


# ============================================================
# 5. DELETE ONE
# ============================================================

@router.delete("/{notification_id}", response_model=MarkReadResponse)
async def delete_notification(
    notification_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    ok = NotificationService.delete(db, current_user.id, notification_id)
    if not ok:
        raise HTTPException(
            status.HTTP_404_NOT_FOUND,
            "Notification not found or not owned by you",
        )
    unread = NotificationService.unread_count(db, current_user.id)
    return MarkReadResponse(
        success=True,
        message="Notification deleted",
        unread_count=unread,
    )


# ============================================================
# 6. REGISTER DEVICE TOKEN (FCM push notifications)
# ============================================================

@router.post("/register-device", response_model=DeviceTokenResponse)
async def register_device_token(
    data: DeviceTokenRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Register (or refresh) an FCM device token for the current user.

    Behaviour:
      - If the token already exists for THIS user → no-op (but refresh platform).
      - If the token exists for ANOTHER user → reassign it to the current user.
        (e.g. device was passed to a different account, or the previous user
        logged out and a new user logged in on the same phone.)
      - If the token is new → insert a fresh row.
    """
    token_str = (data.token or "").strip()
    if not token_str:
        raise HTTPException(
            status.HTTP_400_BAD_REQUEST,
            "token must not be empty",
        )

    existing = (
        db.query(DeviceToken)
        .filter(DeviceToken.token == token_str)
        .first()
    )

    if existing:
        # Reassign to current user if the device changed hands
        existing.user_id = current_user.id
        if data.platform:
            existing.platform = data.platform
        db.commit()
        db.refresh(existing)
    else:
        new_token = DeviceToken(
            user_id=current_user.id,
            token=token_str,
            platform=data.platform,
        )
        db.add(new_token)
        db.commit()

    return DeviceTokenResponse(
        success=True,
        message="Device registered for push notifications",
    )