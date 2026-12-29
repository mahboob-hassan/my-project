from fastapi import FastAPI
from app.api.routes import chat


app = FastAPI(
    title="AI Banking Support Assistant",
    description="An AI-powered banking support assistant using simulated banking data.",
    version="1.0.0"
)

app.include_router(
    chat.router,
    prefix="/api/v1",
    tags=["Chat"]
)

@app.get("/health", tags=["Health"])
def health_check() -> dict[str, str]:
    return {
        "status": "healthy",
        "application": "AI Banking Support Assistant",
        "version": "1.0.0"
    }

