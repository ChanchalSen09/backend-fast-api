from fastapi.testclient import TestClient
import uuid
from app.main import app

client = TestClient(app)

def get_token():
    res = client.post("/api/token")
    return res.json()["access_token"]


def test_create_employee():
    token = get_token()
    unique_email = f"{uuid.uuid4()}@example.com"
    response = client.post(
        "/api/employees/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "name": "John Doe",
            "email": unique_email,
            "department": "Engineering",
            "role": "Developer"
        }
    )
    assert response.status_code == 201
