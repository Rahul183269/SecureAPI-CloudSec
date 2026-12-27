
# SecureAPI - Azure Network Threat Model

## Architecture

Internet
  |
  v
Application Gateway / WAF
  |
  v
Application Gateway Subnet
  |
  v
Application Subnet + Network Security Group
  |
  v
SecureAPI
  |
  v
Azure Key Vault

## Threat 1: Direct access to application

Risk:
An attacker attempts to bypass the gateway and access the application.

Mitigation:
- Restrict application subnet inbound traffic.
- Allow application traffic from the gateway subnet only.
- Avoid exposing application instances directly to the internet.

## Threat 2: Unauthorized secret access

Risk:
An attacker or compromised application identity attempts to
read sensitive secrets.

Mitigation:
- Use Managed Identity.
- Apply least-privilege Azure RBAC.
- Restrict Key Vault network access.
- Monitor secret access.

## Threat 3: Web application attacks

Risk:
SQL injection, cross-site scripting and malicious HTTP requests.

Mitigation:
- Use application input validation.
- Use parameterized database queries.
- Configure WAF rules.
- Monitor suspicious requests.

## Threat 4: Denial of Service

Risk:
An attacker sends excessive requests to exhaust application resources.

Mitigation:
- Configure rate limiting.
- Use Azure DDoS Protection where appropriate.
- Monitor traffic and application health.
- Configure WAF rate limiting where supported.

## Threat 5: Excessive network permissions

Risk:
An application subnet permits unnecessary inbound traffic.

Mitigation:
- Apply NSG rules.
- Follow least privilege.
- Review network security rules regularly.

## Validation checklist

- [ ] Application subnet has an NSG.
- [ ] Gateway-to-application traffic is restricted.
- [ ] Direct public application exposure is avoided.
- [ ] Key Vault access uses Managed Identity.
- [ ] WAF is included in the deployment design.
- [ ] Monitoring and alerting are configured.
