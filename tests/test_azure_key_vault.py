
import pytest

from app.cloud import key_vault


def test_missing_vault_url(monkeypatch):
    monkeypatch.delenv("AZURE_KEY_VAULT_URL", raising=False)

    with pytest.raises(RuntimeError, match="AZURE_KEY_VAULT_URL"):
        key_vault.get_key_vault_client()


def test_empty_secret_name():
    with pytest.raises(ValueError, match="cannot be empty"):
        key_vault.get_secret("")


def test_whitespace_secret_name():
    with pytest.raises(ValueError, match="cannot be empty"):
        key_vault.get_secret("   ")


def test_get_secret_success(monkeypatch):
    class FakeSecret:
        value = "test-secret-value"

    class FakeClient:
        def get_secret(self, name):
            assert name == "DATABASE_PASSWORD"
            return FakeSecret()

    monkeypatch.setattr(
        key_vault,
        "get_key_vault_client",
        lambda: FakeClient()
    )

    result = key_vault.get_secret("DATABASE_PASSWORD")

    assert result == "test-secret-value"


def test_empty_secret_value(monkeypatch):
    class FakeSecret:
        value = None

    class FakeClient:
        def get_secret(self, name):
            return FakeSecret()

    monkeypatch.setattr(
        key_vault,
        "get_key_vault_client",
        lambda: FakeClient()
    )

    with pytest.raises(RuntimeError, match="has no value"):
        key_vault.get_secret("DATABASE_PASSWORD")
