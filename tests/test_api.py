
from fastapi.testclient import TestClient

from backend.api import app


# Create test client
client = TestClient(app)


def test_home_endpoint():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "HR Policy RAG Chatbot API is running"
    }


def test_chat_endpoint():

    response = client.post(
        "/chat",
        json={
            "question": "How many casual leave days do employees receive?"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "question" in data
    assert "answer" in data

    assert "12 casual leave days" in data["answer"]


def test_empty_question():

    response = client.post(
        "/chat",
        json={
            "question": ""
        }
    )

    assert response.status_code == 422
