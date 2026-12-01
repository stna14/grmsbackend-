# app/models/notification.py
from sqlalchemy import Column, String, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship
from app.core.database import Base
import uuid
from datetime import datetime


class Notification(Base):
    """
    In-app notification for any user (ADMIN, EMPLOYER, EMPLOYEE).

    Table collation is pinned to utf8mb4_unicode_ci to match `users`
    (needed for the FK on user_id).
    """
    __tablename__ = "guard_notifications"
    __table_args__ = {
        "mysql_charset": "utf8mb4",
        "mysql_collate": "utf8mb4_unicode_ci",
    }

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(
        CHAR(36),
        ForeignKey("guard_users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    # 'application_status' | 'new_application' | 'new_job' | 'new_signup' | 'system'
    type = Column(String(50), nullable=False)

    title = Column(String(255), nullable=False)
    body = Column(Text, nullable=True)

    # entity_type: 'job' | 'application' | 'employee' | 'employer' | 'user'
    related_entity_type = Column(String(50), nullable=True)
    related_entity_id = Column(CHAR(36), nullable=True)

    is_read = Column(Boolean, default=False, nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    read_at = Column(DateTime, nullable=True)

    # Relationship
    user = relationship("User", foreign_keys=[user_id])

    def __repr__(self):
        return f"<Notification(id={self.id}, user={self.user_id}, type={self.type})>"