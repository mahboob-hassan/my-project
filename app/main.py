from fastapi import FastAPI
from app.schemas.chat import ChatRequest

app = FastAPI(
    title="AI Banking Support Assistant",
    description="An AI-powered banking support assistant using simulated banking data.",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "AI Banking Support Assistant",
        "version": "1.0.0"
    }


@app.post("/api/v1/chat")
def create_chat(request: ChatRequest):
    return {
        "customer_id": request.customer_id,
        "message": request.message,
        "status": request.status
    }

