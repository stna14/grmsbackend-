import uuid
from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Text
from sqlalchemy.dialects.mysql import CHAR

from app.core.database import Base


class GuardSupportKnowledgeBase(Base):
    __tablename__ = "guard_support_knowledge_base"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    question_keywords = Column(Text, nullable=False)
    answer = Column(Text, nullable=False)


class GuardSupportChatLog(Base):
    __tablename__ = "guard_support_chat_logs"

    id = Column(CHAR(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(CHAR(36), ForeignKey("guard_users.id"), nullable=False)
    user_role = Column(Text, nullable=False)
    message = Column(Text, nullable=False)
    ai_response = Column(Text, nullable=True)
    is_answered = Column(Boolean, nullable=False, default=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
