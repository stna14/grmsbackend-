from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.schemas.support import SupportChatRequest, SupportChatResponse
from app.services.support_service import get_ai_reply

router = APIRouter(prefix="/support", tags=["Support"])


@router.post("/chat", response_model=SupportChatResponse)
def support_chat(
    data: SupportChatRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> SupportChatResponse:
    reply = get_ai_reply(db, current_user.id, data.message)
    return SupportChatResponse(reply=reply)
