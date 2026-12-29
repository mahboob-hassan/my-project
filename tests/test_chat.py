from fastapi.testclient import TestClient
from app.main import app
from app.schemas.chat_response import ChatResponse

client = TestClient(app)

URL = "/api/v1/chat"

data = {
  "customer_id": "cus-3456",
  "message": "this is message"
}   

max_chars = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum. Curabitur pretium tincidunt lacus. Nulla gravida orci a odio. Nullam varius, turpis et commodo pharetra, est eros bibendum elit, nec luctus magna felis sollicitudin mauris. Integer in mauris eu nibh euismod gravida. Duis ac tellus et risus vulputate vehicula. Donec lobortis risus a elit. Etiam tempor. Ut ullamcorper, ligula eu tempor congue, eros est euismod turpis, id tincidunt sapien risus a quam. Maecenas fermentum consequat mi. Donec fermentum. Pellentesque malesuada nulla a mi. Duis sapien sem, aliquet nec, commodo eget, consequat quis, neque. Aliquam faucibus, elit ut dictum aliquet, felis nisl adipiscing sapien, sed malesuada diam lacus eget erat. Cras mollis scelerisque nunc."

def test_valid_chat_request():
    response = client.post(URL, json=data)
    assert response.status_code == 200

def test_empty_cus_id():
    payload = {**data, "customer_id": ""}
    response = client.post(URL, json=payload)
    assert response.status_code == 422

def test_empty_message():
    payload = {**data, "message": ""}
    response = client.post(URL, json=payload)
    assert response.status_code == 422

def test_whitespace_only_message():
    payload = {**data, "message": "  "}
    response = client.post(URL, json=payload)
    assert response.status_code == 422

def test_max_chars_exceed():
    payload = {**data, "message": max_chars}
    print(f"\nMessage length: {len(payload['message'])}")
    response = client.post(URL, json=payload)
    assert response.status_code == 422
    assert len(payload["message"]) > 1000

def test_message_at_max_length():
    payload = {**data, "message": "a" * 1000}
    print(f"\nMessage length: {len(payload['message'])}")
    response = client.post(URL, json=payload)
    assert response.status_code == 200
    assert len(payload["message"]) == 1000

def test_missing_customer_id():
    payload = data.copy()
    payload.pop("customer_id")
    response = client.post(URL, json=payload)
    assert response.status_code == 422

def test_missing_message():
    payload = data.copy()
    payload.pop("message")

    response = client.post(URL, json=payload)

    assert response.status_code == 422

def test_chat_response_structure():
    payload = data.copy()
    response = client.post(URL, json=payload)
    res_data = ChatResponse.model_validate(response.json())

    assert response.status_code == 200
    assert res_data.customer_id == "cus-3456"
    assert res_data.message == "this is message"
    assert res_data.status == "received"

