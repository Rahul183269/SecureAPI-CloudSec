from datetime import datetime, timedelta, timezone

from jose import jwt

from app.auth import create_access_token, verify_access_token
from app.config import SECRET_KEY, ALGORITHM


def test_valid_token():
    token = create_access_token({"sub": "user123"})

    payload = verify_access_token(token)

    assert payload is not None
    assert payload["sub"] == "user123"


def test_tampered_token():
    token = create_access_token({"sub": "user123"})

    tampered_token = token[:-5] + "xxxxx"

    assert verify_access_token(tampered_token) is None


def test_expired_token():
    payload = {
        "sub": "user123",
        "exp": datetime.now(timezone.utc) - timedelta(minutes=1),
    }

    expired_token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )

    assert verify_access_token(expired_token) is None