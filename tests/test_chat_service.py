import pytest
from pydantic import ValidationError

from app.schemas.chat_request import ChatRequest
from app.services.chat_service import process_chat


def test_process_chat_returns_received_response():
    request = ChatRequest(customer_id="cus-3456", message="this is message")

    response = process_chat(request)

    assert response.customer_id == "cus-3456"
    assert response.message == "this is message"
    assert response.status == "received"


def test_process_chat_trims_validated_fields():
    request = ChatRequest(customer_id="  cus-3456  ", message="  hello  ")

    response = process_chat(request)

    assert response.customer_id == "cus-3456"
    assert response.message == "hello"


@pytest.mark.parametrize(
    ("customer_id", "message"),
    [
        ("", "hello"),
        ("  ", "hello"),
        ("cus-3456", ""),
        ("cus-3456", "  "),
    ],
)
def test_chat_request_rejects_empty_fields(customer_id: str, message: str):
    with pytest.raises(ValidationError):
        ChatRequest(customer_id=customer_id, message=message)