import logging
import uuid

from fastapi import HTTPException
from google import genai
from google.genai import errors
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

    client = genai.Client(api_key=settings.GEMINI_API_KEY)
    try:
        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt,
        )
    except errors.APIError as exc:
        logger.exception("Gemini support request failed")
        raise HTTPException(
            status_code=502,
            detail="The support service is temporarily unavailable.",
        ) from exc

    reply = response.text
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
