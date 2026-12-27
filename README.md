
# SecureAPI CloudSec Platform

[![SecureAPI CloudSec Security Pipeline](https://github.com/Rahul183269/SecureAPI-CloudSec/actions/workflows/security.yml/badge.svg?branch=master)](https://github.com/Rahul183269/SecureAPI-CloudSec/actions/workflows/security.yml)

A hands-on security engineering project demonstrating API security,
Azure cloud security architecture, AI security guardrails and
automated security testing.

## Project Objectives

Build and validate security controls across three areas:

1. Application and API security
2. Cloud security integration and architecture
3. AI and LLM application security

## Technology Stack

| Area | Technologies |
|---|---|
| Language | Python |
| API | FastAPI |
| Authentication | JWT |
| Password Security | Argon2 |
| Database | SQLite, SQLAlchemy |
| API Testing | Pytest, HTTPX |
| Cloud | Azure Identity, Azure Key Vault SDK |
| Infrastructure as Code | Bicep |
| SAST | Bandit |
| Dependency Audit | pip-audit |
| CI/CD | GitHub Actions |

## Project Structure

```text
SecureAPI-CloudSec/
├── app/
│   ├── ai_security/
│   │   ├── guardrails.py
│   │   └── pipeline.py
│   ├── cloud/
│   │   └── key_vault.py
│   ├── auth.py
│   ├── config.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   └── security.py
├── docs/
│   ├── ai-security/
│   └── azure-security/
├── infra/
│   └── azure/
├── tests/
├── .github/
│   └── workflows/
│       └── security.yml
├── requirements.txt
└── README.md
```

## Implemented Security Features

### API Security
- JWT authentication and token validation
- Argon2 password hashing
- User ownership authorization
- Input validation
- Rate limiting
- Security response headers
- SQL injection regression testing

### Azure Cloud Security
- Azure Identity integration
- Azure Key Vault secret retrieval
- Managed Identity architecture
- RBAC security design
- Network Security Group Bicep template

### AI Security
- Prompt injection detection
- Indirect prompt injection checks
- Sensitive information detection and masking
- HTML output escaping
- Tool allowlisting
- User-level tool authorization
- Simulated AI request security pipeline

### Automated Security
- Pytest regression tests
- Bandit static analysis
- pip-audit dependency scanning
- GitHub Actions security pipeline

## Run Locally

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Configure a local `.env` file with a strong SECRET_KEY.
Never commit this file.

Run tests:

```powershell
python -m pytest -v
```

Run Bandit:

```powershell
python -m bandit -r app -ll
```

Audit dependencies:

```powershell
python -m pip_audit -r requirements.txt
```

Start the API:

```powershell
uvicorn app.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

## Latest Validation

| Validation | Recorded result |
|---|---|
| Automated tests | 52 passed |
| Bandit | No issues identified |
| pip-audit | No known vulnerabilities |
| GitHub Actions | API tests, Bandit and dependency audit passed |
| Bicep compilation | Successful |

## Important Limitations

- Azure Key Vault has not been tested against a live Azure resource.
- Managed Identity and actual Azure RBAC permissions have not been deployed.
- AI security uses local simulations and pattern-based detection.
- No production LLM or agent tool execution is connected.
- The Bicep template is a network foundation, not a complete production deployment.

## Documentation

See the `docs/` directory for architecture, Azure security,
AI security and threat-model documentation.

## Repository

https://github.com/Rahul183269/SecureAPI-CloudSec
