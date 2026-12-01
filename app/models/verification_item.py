# app/models/verification_item.py
from sqlalchemy import Column, String, DateTime, Text, ForeignKey
from sqlalchemy.dialects.mysql import CHAR
from sqlalchemy.orm import relationship
from app.core.database import Base
import uuid
from datetime import datetime


class VerificationItem(Base):
    """
    Per-document verification record for any user (EMPLOYEE or EMPLOYER).

    document_type values:
      Employee: 'nida_number',
                'cv', 'academic_certificate', 'trade_certificate'
      Employer: 'business_license'  (individual: 'nida_number')

    status: 'pending' | 'approved' | 'rejected'

    Unique per (user_id, document_type) — re-uploads UPDATE the same row
    and reset status to 'pending'.
    """
    __tablename__ = "guard_verification_items"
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
    role = Column(String(20), nullable=False)             # 'EMPLOYEE' | 'EMPLOYER'
    document_type = Column(String(50), nullable=False)
    status = Column(String(20), nullable=False, default="pending", index=True)
    rejection_reason = Column(Text, nullable=True)
    reviewed_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user = relationship("User", foreign_keys=[user_id])

    def __repr__(self):
        return f"<VerificationItem(user={self.user_id}, type={self.document_type}, status={self.status})>"