
# SecureAPI CloudSec - System Architecture

## 1. Project Overview

SecureAPI CloudSec is a security-focused API platform demonstrating:

- API authentication and authorization
- Password hashing and JWT security
- API security testing
- Azure Key Vault integration
- Azure network security architecture
- AI and LLM security guardrails
- Automated security testing and CI/CD

## 2. High-Level Architecture

```mermaid
flowchart TD
    A[Client] --> B[FastAPI Application]

    B --> C[Authentication and Authorization]
    C --> D[JWT Validation]

    B --> E[API Security Controls]
    E --> F[Input Validation]
    E --> G[Rate Limiting]
    E --> H[Security Headers]

    B --> I[Database Layer]
    I --> J[(SQLite Database)]

    B --> K[Azure Integration]
    K --> L[Azure Key Vault]
    K --> M[Managed Identity]

    B --> N[AI Security Module]
    N --> O[Prompt Injection Detection]
    N --> P[Sensitive Data Masking]
    N --> Q[Output Sanitization]
    N --> R[Tool Authorization]

    S[Pytest Security Tests] --> T[GitHub Actions]
    T --> U[Bandit SAST]
    T --> V[Dependency Audit]
    T --> W[Automated Test Suite]
```

## 3. Application Components

### Authentication
- JWT access tokens
- Argon2 password hashing
- Token validation and expiration checks

### API Security
- Request validation
- Rate limiting
- Security response headers
- SQL injection regression tests
- Object ownership checks

### Database
- SQLAlchemy ORM
- SQLite development database
- User and order relationships

### Azure Cloud Security
- Azure Identity SDK
- DefaultAzureCredential
- Key Vault secret retrieval
- IAM and RBAC design
- Bicep network security template

### AI Security
- Prompt injection detection
- Indirect prompt injection detection
- Sensitive information detection
- Sensitive data masking
- HTML output escaping
- Tool allowlisting
- User-level tool permission checks

### CI/CD Security
- GitHub Actions
- Pytest
- Bandit
- pip-audit

## 4. Testing Architecture

The project uses automated tests to validate authentication,
authorization, API behavior, cloud integration logic and AI security.

Latest recorded result:
- 52 tests passed.
- Bandit reported no security findings.
- pip-audit reported no known dependency vulnerabilities.

## 5. Cloud Deployment Considerations

The Azure infrastructure template and Key Vault integration
are implemented locally.

A production deployment would additionally require:
- Azure hosting resource
- Managed Identity configuration
- Live Key Vault and RBAC configuration
- Application Gateway and WAF
- Network connectivity validation
- Centralized monitoring and alerting

## 6. AI Security Limitations

The current AI security implementation uses local simulations
and pattern-based checks.

It does not currently include:
- Live LLM inference
- Model-based adversarial evaluation
- Production agent execution
- Complete prompt injection prevention

## 7. Security Objective

Demonstrate how API, cloud and AI security controls can be
implemented, tested and integrated into an automated
software security workflow.
