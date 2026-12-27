
# SecureAPI - Azure IAM and RBAC Design

## Objective

Apply least-privilege access to SecureAPI cloud resources.

## Identity architecture

SecureAPI will use a system-assigned Managed Identity when deployed
to a supported Azure hosting service.

The application will authenticate using DefaultAzureCredential.

No application password or client secret should be stored in source code.

## Role assignments

| Identity | Role | Scope | Purpose |
|---|---|---|---|
| SecureAPI Managed Identity | Key Vault Secrets User | Specific Key Vault | Read application secrets |
| Developer | Contributor | Development resource group | Manage development resources |
| Security Administrator | Security Reader | Relevant subscription | Review security posture |

The SecureAPI application should not receive Owner or Contributor
permissions merely to retrieve secrets.

## Authentication flow

1. SecureAPI starts in its Azure hosting environment.
2. Azure provides a Managed Identity token.
3. DefaultAzureCredential obtains the token.
4. The application authenticates to Key Vault.
5. Azure RBAC checks the identity's assigned permissions.
6. Key Vault returns the requested secret if authorized.

## Security validation

- Managed Identity enabled.
- Key Vault Secrets User assigned at vault scope.
- No broad subscription-level permissions for the application.
- No hardcoded production credentials.
- Access to secrets monitored and reviewed.

## Implementation status

Architecture and role design documented.
Live Azure role assignments have not yet been created.
