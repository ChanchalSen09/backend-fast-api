from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_token_success():
    """
    Test that token endpoint returns a valid JWT token
    """
    response = client.post("/api/token")

    assert response.status_code == 200

    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_access_protected_route_without_token():
    """
    Test that protected endpoints cannot be accessed without a token
    """
    response = client.get("/api/employees/")
    assert response.status_code == 401


def test_access_protected_route_with_token():
    """
    Test that protected endpoints are accessible with a valid token
    """
    token_response = client.post("/api/token")
    token = token_response.json()["access_token"]

    response = client.get(
        "/api/employees/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
