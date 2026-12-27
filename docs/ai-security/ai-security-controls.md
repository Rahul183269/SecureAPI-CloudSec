
# SecureAPI - AI and LLM Security

## Objective

Introduce security controls for AI-powered application workflows.

## 1. Prompt Injection

Threat:
Malicious instructions attempt to override the intended system behavior.

Control:
Known suspicious patterns are detected and rejected.

Limitation:
Pattern matching cannot detect every indirect or encoded prompt injection.

## 2. Sensitive Information Disclosure

Threat:
An AI response may expose emails, phone numbers or API credentials.

Control:
Common sensitive-data patterns are masked before output.

Limitation:
Pattern-based masking is not a complete DLP solution.

## 3. Insecure Output Handling

Threat:
Untrusted AI output may contain HTML or script content.

Control:
HTML escaping is applied before output is inserted into an HTML context.

Limitation:
The frontend must still apply context-aware encoding.

## 4. Excessive Agency

Threat:
An AI agent may attempt unauthorized operations.

Control:
An explicit tool allowlist restricts permitted tool names.

Limitation:
Real applications must also enforce authorization,
validate tool arguments and check user permissions
at the actual tool execution boundary.

## 5. Input Validation

Threat:
Empty, oversized or suspicious input reaches the AI workflow.

Control:
Prompt validation checks input type, length and known
prompt-injection patterns.

## Testing

Automated tests cover:
- Prompt injection detection.
- Normal prompt acceptance.
- Empty and oversized input.
- Email and phone masking.
- API-key masking.
- HTML output escaping.
- Tool allowlisting.
- Tool argument validation.

## Current implementation status

Local guardrail module and automated tests are implemented.
No external LLM integration or live AI agent execution is included.
