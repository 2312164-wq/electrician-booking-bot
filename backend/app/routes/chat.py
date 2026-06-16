from fastapi import APIRouter
from pydantic import BaseModel

from app.ai.orchestrator import Orchestrator


router = APIRouter()


class ChatRequest(BaseModel):

    session_id: str
    message: str
    history: list = []



@router.post("/chat")
async def chat(req: ChatRequest):

    try:

        reply = await Orchestrator.process(
            session_id=req.session_id,
            message=req.message,
            history=req.history
        )


        return {
            "reply": reply
        }


    except Exception as e:


        print("CHAT ERROR:", e)


        return {
            "reply":
            "Sorry, system error occurred."
        }