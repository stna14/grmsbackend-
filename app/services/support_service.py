import logging
import uuid

import httpx
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.support import GuardSupportChatLog, GuardSupportKnowledgeBase
from app.models.user import User

logger = logging.getLogger(__name__)


def get_ai_reply(db: Session, user_id: str, message: str) -> str:
    knowledge_rows = db.query(GuardSupportKnowledgeBase).all()
    knowledge_base = "\n".join(
        f"- Keywords: {row.question_keywords}\n  Answer: {row.answer}"
        for row in knowledge_rows
    )
    prompt = (
        "You are the GRMS Guard App Assistant. Answer the user's question using "
        "ONLY the following knowledge base data. If you don't know, say "
        "'I don't know. Please contact support@grms.co.tz'. Do not make up "
        "information.\n\n"
        f"Knowledge Base:\n{knowledge_base}\n\n"
        f"User Question: {message}"
    )

    try:
        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            f"{settings.GEMINI_MODEL}:generateContent"
        )
        headers = {
            "Content-Type": "application/json",
            "x-goog-api-key": settings.GEMINI_API_KEY,
        }
        payload = {"contents": [{"parts": [{"text": prompt}]}]}
        response = httpx.post(url, json=payload, headers=headers, timeout=30)
        response.raise_for_status()
    except httpx.HTTPError as exc:
        logger.exception("Gemini support request failed")
        raise HTTPException(
            status_code=502,
            detail="The support service is temporarily unavailable.",
        ) from exc

    data = response.json()
    reply = data["candidates"][0]["content"]["parts"][0]["text"]
    if not reply or not reply.strip():
        raise HTTPException(
            status_code=502,
            detail="The support service did not return an answer.",
        )

    user = db.query(User).filter(User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    chat_log = GuardSupportChatLog(
        id=str(uuid.uuid4()),
        user_id=user_id,
        user_role=user.role.value,
        message=message,
        ai_response=reply,
        is_answered=True,
    )
    db.add(chat_log)
    db.commit()

    return reply
