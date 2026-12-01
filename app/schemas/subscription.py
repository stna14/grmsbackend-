from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel


class SubscriptionActivateRequest(BaseModel):
    tier: Literal["weekly", "monthly", "yearly"]
    amount: float


class SubscriptionResponse(BaseModel):
    id: str
    user_id: str
    tier: str
    amount: float
    status: str
    start_date: datetime
    end_date: datetime
    cancelled_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class SubscriptionStatusResponse(BaseModel):
    has_active_subscription: bool
    tier: Optional[str] = None
    end_date: Optional[datetime] = None
