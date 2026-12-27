
import os

from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient


def get_key_vault_client() -> SecretClient:
    """
    Create an authenticated Azure Key Vault client.

    Authentication is handled by DefaultAzureCredential.
    Locally, this can use Azure CLI credentials.
    In Azure, it can use Managed Identity.
    """
    vault_url = os.getenv("AZURE_KEY_VAULT_URL")

    if not vault_url:
        raise RuntimeError(
            "AZURE_KEY_VAULT_URL is not configured."
        )

    credential = DefaultAzureCredential()

    return SecretClient(
        vault_url=vault_url,
        credential=credential
    )


def get_secret(secret_name: str) -> str:
    """
    Retrieve a secret from Azure Key Vault.

    Never log or print the returned secret.
    """
    if not secret_name or not secret_name.strip():
        raise ValueError("Secret name cannot be empty.")

    client = get_key_vault_client()

    secret = client.get_secret(secret_name)

    if not secret.value:
        raise RuntimeError(
            f"Secret '{secret_name}' has no value."
        )

    return secret.value
