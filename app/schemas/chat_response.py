from pydantic import BaseModel


class ChatResponse(BaseModel):
    customer_id: str
    message: str
    status: str