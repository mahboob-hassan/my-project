from app.schemas.chat_request import ChatRequest
from app.schemas.chat_response import ChatResponse


def process_chat(request: ChatRequest) -> ChatResponse:
    return ChatResponse(
        customer_id=request.customer_id,
        message=request.message,
        status="received"
    )
