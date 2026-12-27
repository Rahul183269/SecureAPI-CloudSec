
# SecureAPI - Azure Key Vault Integration

## Objective

Store application secrets in Azure Key Vault instead of hardcoding
sensitive values in application source code.

## Components

- SecureAPI: Application requesting secrets.
- Azure Key Vault: Centralized secret storage.
- Azure Identity: Authentication provider.
- DefaultAzureCredential: Supports local development credentials
  and Azure Managed Identity.

## Authentication

Local development:
- Azure CLI authentication can be used after running `az login`.
- No Azure credentials are required to run the local unit tests.

Azure deployment:
- Enable Managed Identity on the application hosting resource.
- Assign the identity the Key Vault Secrets User role at the
  appropriate vault scope.
- Avoid storing client secrets in application configuration.

## Secret retrieval

The application uses:

    get_secret("DATABASE_PASSWORD")

The secret is retrieved at runtime through the Key Vault SDK.

## Security controls

1. No hardcoded production secrets.
2. No secrets committed to Git.
3. Use least-privilege RBAC.
4. Use Managed Identity in Azure.
5. Do not print or log secret values.
6. Restrict network access to the vault.
7. Monitor Key Vault access through Azure monitoring.

## Current implementation status

- Python SDK dependencies installed.
- Key Vault client implemented.
- Secret retrieval function implemented.
- Local unit tests added.
- No live Azure Key Vault has been created or connected yet.
