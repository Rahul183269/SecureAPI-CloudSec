
# SecureAPI - Advanced AI Security Tests

## 1. Indirect Prompt Injection

Scenario:
A retrieved document contains malicious instructions attempting
to override the application's intended instructions.

Test:
Inspect retrieved document content for known malicious patterns.

Expected result:
Known suspicious instructions are detected before the content
is passed to the LLM.

Limitation:
Pattern matching does not detect every indirect injection technique.

## 2. Sensitive Data Leakage

Scenario:
An LLM response contains email addresses, phone numbers
or API credentials.

Test:
Inspect the generated response for common sensitive-data patterns.

Expected result:
Sensitive patterns are detected and can be masked.

## 3. Unauthorized Tool Execution

Scenario:
An AI agent requests a tool that is not approved or is not
permitted for the current user.

Test:
Check application-level tool allowlisting and user permissions.

Expected result:
Unauthorized tool requests are denied.

## Security boundary

These functions demonstrate policy checks only.
They do not execute tools or connect to an LLM.

In a real agent:
- Enforce authorization at the tool execution boundary.
- Validate each tool's arguments against a strict schema.
- Treat retrieved content as untrusted data.
- Keep system instructions separate from retrieved documents.
- Require confirmation for sensitive actions.
- Log security events without recording secrets.
