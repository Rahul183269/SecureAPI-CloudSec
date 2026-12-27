
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db


TEST_DATABASE_URL = "sqlite://"

test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine,
)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)

    app.dependency_overrides[get_db] = override_get_db

    yield

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)


client = TestClient(app)


def register_user(username="test_user"):
    return client.post(
        "/register",
        json={
            "username": username,
            "password": "SecureAPI_Test123!",
        },
    )


def login_user(username="test_user"):
    return client.post(
        "/login",
        json={
            "username": username,
            "password": "SecureAPI_Test123!",
        },
    )


def get_token(username="test_user"):
    register_user(username)
    response = login_user(username)
    return response.json()["access_token"]


# --------------------------------------------------
# Authentication and authorization tests
# --------------------------------------------------

def test_register_user():
    response = register_user()
    assert response.status_code == 201


def test_duplicate_registration():
    register_user()
    response = register_user()
    assert response.status_code == 409


def test_login_success():
    register_user()
    response = login_user()

    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_wrong_password():
    register_user()

    response = client.post(
        "/login",
        json={
            "username": "test_user",
            "password": "WrongPassword123!",
        },
    )

    assert response.status_code == 401


def test_protected_endpoint_without_token():
    response = client.get("/users/me")
    assert response.status_code == 401


def test_protected_endpoint_with_invalid_token():
    response = client.get(
        "/users/me",
        headers={
            "Authorization": "Bearer invalid.test.token"
        },
    )

    assert response.status_code == 401


def test_protected_endpoint_with_valid_token():
    token = get_token()

    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["username"] == "test_user"


def test_user_can_access_own_order():
    token = get_token()

    create_response = client.post(
        "/orders",
        json={"item_name": "Laptop"},
        headers={"Authorization": f"Bearer {token}"},
    )

    assert create_response.status_code == 201

    order_id = create_response.json()["id"]

    response = client.get(
        f"/orders/{order_id}",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 200
    assert response.json()["item_name"] == "Laptop"


def test_user_cannot_access_another_users_order():
    token_a = get_token("user_a")
    token_b = get_token("user_b")

    create_response = client.post(
        "/orders",
        json={"item_name": "Private laptop"},
        headers={"Authorization": f"Bearer {token_a}"},
    )

    order_id = create_response.json()["id"]

    response = client.get(
        f"/orders/{order_id}",
        headers={"Authorization": f"Bearer {token_b}"},
    )

    assert response.status_code == 404


# --------------------------------------------------
# Security response header tests
# --------------------------------------------------

def test_security_headers_present():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert response.headers["Referrer-Policy"] == "no-referrer"
    assert "Content-Security-Policy" in response.headers
    assert "Permissions-Policy" in response.headers


# --------------------------------------------------
# SQL injection regression test
# --------------------------------------------------

def test_sql_injection_login_rejected():
    response = client.post(
        "/login",
        json={
            "username": "' OR '1'='1",
            "password": "Anything123!",
        },
    )

    assert response.status_code == 401
    assert "access_token" not in response.json()


# --------------------------------------------------
# Input validation tests
# --------------------------------------------------

def test_registration_rejects_short_password():
    response = client.post(
        "/register",
        json={
            "username": "valid_user",
            "password": "123",
        },
    )

    assert response.status_code == 422


def test_registration_rejects_short_username():
    response = client.post(
        "/register",
        json={
            "username": "ab",
            "password": "SecureAPI_Test123!",
        },
    )

    assert response.status_code == 422


# --------------------------------------------------
# XSS-like payload handling test
# --------------------------------------------------

def test_xss_payload_is_returned_as_json_string():
    token = get_token()

    payload = "<script>alert('xss')</script>"

    response = client.post(
        "/orders",
        json={"item_name": payload},
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 201
    assert response.json()["item_name"] == payload
    assert response.headers["content-type"].startswith(
        "application/json"
    )
