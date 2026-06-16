from pydantic import BaseModel
from datetime import datetime


class ChatMessage(BaseModel):
    session_id: str

    role: str

    message: str

    timestamp: datetime = datetime.utcnow()