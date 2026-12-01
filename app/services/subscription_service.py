from datetime import datetime, timedelta
from decimal import Decimal

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.subscription import (
    Subscription,
    SubscriptionStatus,
    SubscriptionTier,
)


class SubscriptionService:
    @staticmethod
    def cancel_subscription(db: Session, user_id: str) -> Subscription:
        subscription = SubscriptionService.get_active_subscription(db, user_id)
        if subscription is None:
            raise HTTPException(
                status_code=404,
                detail="No active subscription found",
            )
        if subscription.cancelled_at is not None:
            raise HTTPException(
                status_code=400,
                detail="Subscription is already cancelled",
            )

        subscription.cancelled_at = datetime.utcnow()
        db.commit()
        db.refresh(subscription)
        return subscription

    @staticmethod
    def upgrade_subscription(
        db: Session,
        user_id: str,
        new_tier: str,
        new_amount: float,
    ) -> Subscription:
        subscription = SubscriptionService.get_active_subscription(db, user_id)
        if subscription is None:
            raise HTTPException(
                status_code=404,
                detail="No active subscription found",
            )

        subscription.status = SubscriptionStatus.EXPIRED
        db.commit()
        return SubscriptionService.activate_subscription(
            db,
            user_id,
            new_tier,
            new_amount,
        )

    @staticmethod
    def activate_subscription(
        db: Session,
        user_id: str,
        tier: str,
        amount: float,
    ) -> Subscription:
        try:
            subscription_tier = SubscriptionTier(tier)
        except ValueError as exc:
            raise ValueError(f"Unsupported subscription tier: {tier}") from exc

        start_date = datetime.utcnow()
        duration_days = {
            SubscriptionTier.WEEKLY: 7,
            SubscriptionTier.MONTHLY: 30,
            SubscriptionTier.YEARLY: 365,
        }[subscription_tier]
        subscription = Subscription(
            user_id=user_id,
            tier=subscription_tier,
            amount=Decimal(str(amount)),
            status=SubscriptionStatus.ACTIVE,
            start_date=start_date,
            end_date=start_date + timedelta(days=duration_days),
        )
        db.add(subscription)
        db.commit()
        db.refresh(subscription)
        return subscription

    @staticmethod
    def get_active_subscription(
        db: Session,
        user_id: str,
    ) -> Subscription | None:
        now = datetime.utcnow()
        expired_subscriptions = (
            db.query(Subscription)
            .filter(
                Subscription.user_id == user_id,
                Subscription.status == SubscriptionStatus.ACTIVE,
                Subscription.end_date <= now,
            )
            .all()
        )
        if expired_subscriptions:
            for subscription in expired_subscriptions:
                subscription.status = SubscriptionStatus.EXPIRED
            db.commit()

        return (
            db.query(Subscription)
            .filter(
                Subscription.user_id == user_id,
                Subscription.status == SubscriptionStatus.ACTIVE,
                Subscription.end_date > now,
            )
            .order_by(Subscription.created_at.desc())
            .first()
        )
