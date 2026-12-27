
# SecureAPI - AI Security Pipeline

## Objective

Combine AI security guardrails into one testable request-processing
workflow.

## Processing flow

1. Receive user prompt.
2. Validate prompt type, length and suspicious instructions.
3. Inspect retrieved documents for known indirect prompt injections.
4. Receive a simulated model response.
5. Detect and mask common sensitive information.
6. HTML-escape the response for an HTML output context.
7. Check requested tools against application and user permissions.
8. Return the protected response.

## Security boundaries

- Retrieved documents are treated as untrusted input.
- Model output is treated as untrusted data.
- Tool authorization is checked before any tool execution.
- This pipeline does not execute tools.
- This pipeline does not connect to an external LLM.

## Limitations

- Pattern-based injection detection can miss sophisticated attacks.
- Sensitive data detection covers only selected formats.
- HTML escaping is context-specific.
- Tool authorization must also be enforced inside actual tool handlers.
- Real LLM integrations require additional evaluations and monitoring.

## Test coverage

Pipeline tests cover:
- Safe request processing.
- Direct prompt injection rejection.
- Indirect prompt injection rejection.
- Sensitive information masking.
- HTML output sanitization.
- Authorized tool requests.
- Unauthorized tool requests.
- Invalid document input.
