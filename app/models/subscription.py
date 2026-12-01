import enum
import uuid
from datetime import datetime

from sqlalchemy import Column, DateTime, Enum, ForeignKey, Numeric
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship

from app.core.database import Base


class SubscriptionTier(str, enum.Enum):
    WEEKLY = "weekly"
    MONTHLY = "monthly"
    YEARLY = "yearly"


class SubscriptionStatus(str, enum.Enum):
    ACTIVE = "active"
    EXPIRED = "expired"
    PENDING = "pending"


class Subscription(Base):
    __tablename__ = "guard_subscriptions"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(
        CHAR(36),
        ForeignKey("guard_users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    tier = Column(
        Enum(
            SubscriptionTier,
            values_callable=lambda values: [tier.value for tier in values],
        ),
        nullable=False,
    )
    amount = Column(Numeric(10, 2), nullable=False)
    status = Column(
        Enum(
            SubscriptionStatus,
            values_callable=lambda values: [status.value for status in values],
        ),
        nullable=False,
        default=SubscriptionStatus.PENDING,
    )
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    cancelled_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(
        DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    user = relationship("User", foreign_keys=[user_id])
