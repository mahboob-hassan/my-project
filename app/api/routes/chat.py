from fastapi import APIRouter

from app.schemas.chat_request import ChatRequest
from app.schemas.chat_response import ChatResponse
from app.services.chat_service import process_chat


router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def create_chat(request: ChatRequest) -> ChatResponse:
    return process_chat(request)