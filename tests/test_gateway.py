from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():

    response = client.get("/health/live")

    assert response.status_code == 200
    assert response.json() == {"status": "alive"}

def test_chat_success():

    response = client.post(
        "/v1/chat",
        json={"message": "Hello"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["provider"] == "mock"
    assert data["request_id"]
    assert data["latency_ms"] >= 0
    assert data["response"] == "Mock response to: Hello"

def test_empty_message():

    response = client.post(
        "/v1/chat",
        json={"message": ""}
    )

    assert response.status_code == 422

def test_oversized_message():

    response = client.post(
        "/v1/chat",
        json={"message": "a" * 2001}
    )

    assert response.status_code == 422