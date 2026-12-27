from fastapi import APIRouter

from app.schemas.chat import ChatRequest
from app.services.chat_service import process_chat


router = APIRouter()


@router.post("/chat")
def create_chat(request: ChatRequest):
    return process_chat(request)
