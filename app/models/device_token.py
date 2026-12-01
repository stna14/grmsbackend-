from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship
from app.core.database import Base
import uuid
from datetime import datetime


class DeviceToken(Base):
    """
    Stores FCM device tokens for users so the backend can send push
    notifications even when the app is closed.

    - `token` is UNIQUE: if a device token migrates to a new user
      (device changed hands, user logged out and another logged in),
      the /register-device endpoint reassigns user_id.
    - Cascade delete: when a user is removed, their tokens go too.
    """
    __tablename__ = "guard_device_tokens"

    id = Column(
        CHAR(36),
        primary_key=True,
        default=lambda: str(uuid.uuid4()),
    )
    user_id = Column(
        CHAR(36),
        ForeignKey("guard_users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    token = Column(String(500), nullable=False, unique=True)
    platform = Column(String(20), nullable=True)  # 'android' | 'ios'
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", foreign_keys=[user_id])