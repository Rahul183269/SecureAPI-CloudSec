
from fastapi.testclient import TestClient

from app.main import app
from app.store import users_db


client = TestClient(app)


def setup_function():
    # Reset test users before each test
    users_db.clear()


def register_test_user():
    return client.post(
        "/register",
        json={
            "username": "test_user",
            "password": "SecureAPI_Test123!",
        },
    )


def get_valid_token():
    register_test_user()

    response = client.post(
        "/login",
        json={
            "username": "test_user",
            "password": "SecureAPI_Test123!",
        },
    )

    return response.json()["access_token"]


def test_protected_endpoint_without_token():
    response = client.get("/users/me")

    assert response.status_code == 401


def test_protected_endpoint_with_invalid_token():
    response = client.get(
        "/users/me",
        headers={"Authorization": "Bearer invalid.test.token"},
    )

    assert response.status_code == 401


def test_protected_endpoint_with_valid_token():
    token = get_valid_token()

    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["username"] == "test_user"
