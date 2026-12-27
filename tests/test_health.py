from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    # Send a GET request to /health
    response = client.get("/health")

    # Verify the HTTP status code
    assert response.status_code == 200

    # Verify the response JSON
    assert response.json() == {
        "status": "healthy",
        "application": "AI Banking Support Assistant",
        "version": "1.0.0"
    }