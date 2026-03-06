from pydantic import BaseModel
from typing import Literal


class ChatRequest(BaseModel):
    message: str
    session_id: str


class ChatResponse(BaseModel):
    response: str
    emotion: Literal["neutral", "sad", "happy", "anxious"]
    