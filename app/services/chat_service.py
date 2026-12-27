from app.schemas.chat import ChatRequest


def process_chat(request: ChatRequest) -> dict:
    return {
        "customer_id": request.customer_id,
        "message": request.message,
        "status": "received"
    }
