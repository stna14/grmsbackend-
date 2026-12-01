from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.subscription import (
    SubscriptionActivateRequest,
    SubscriptionResponse,
    SubscriptionStatusResponse,
)
from app.services.subscription_service import SubscriptionService

router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])


@router.post("/activate", response_model=SubscriptionResponse)
async def activate_subscription(
    request: SubscriptionActivateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return SubscriptionService.activate_subscription(
        db,
        str(current_user.id),
        request.tier,
        request.amount,
    )


@router.post("/cancel", response_model=SubscriptionResponse)
async def cancel_subscription(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return SubscriptionService.cancel_subscription(
        db,
        str(current_user.id),
    )


@router.post("/upgrade", response_model=SubscriptionResponse)
async def upgrade_subscription(
    request: SubscriptionActivateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return SubscriptionService.upgrade_subscription(
        db,
        str(current_user.id),
        request.tier,
        request.amount,
    )


@router.get("/status", response_model=SubscriptionStatusResponse)
async def get_subscription_status(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    subscription = SubscriptionService.get_active_subscription(
        db,
        str(current_user.id),
    )
    if subscription is None:
        return {
            "has_active_subscription": False,
            "tier": None,
            "end_date": None,
        }

    return {
        "has_active_subscription": True,
        "tier": subscription.tier.value,
        "end_date": subscription.end_date,
    }
