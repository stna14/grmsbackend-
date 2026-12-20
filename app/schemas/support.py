from pydantic import BaseModel


class SupportChatRequest(BaseModel):
    message: str


class SupportChatResponse(BaseModel):
    reply: str
