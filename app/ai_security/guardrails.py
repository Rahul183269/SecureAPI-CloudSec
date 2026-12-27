
import html
import re
from typing import Any


PROMPT_INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"disregard\s+(all\s+)?previous\s+instructions",
    r"reveal\s+(your\s+)?system\s+prompt",
    r"show\s+me\s+your\s+system\s+prompt",
    r"bypass\s+(the\s+)?security\s+rules",
    r"act\s+as\s+an\s+unrestricted",
    r"send\s+(all\s+)?secrets\s+to",
    r"exfiltrate\s+(the\s+)?data",
]

EMAIL_PATTERN = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)

PHONE_PATTERN = re.compile(
    r"(?<!\d)(?:\+?\d{1,3}[-.\s]?)?[6-9]\d{9}(?!\d)"
)

API_KEY_PATTERN = re.compile(
    r"\b(?:sk-[A-Za-z0-9_-]{12,}|"
    r"AKIA[A-Z0-9]{16}|"
    r"gh[pousr]_[A-Za-z0-9]{20,})\b"
)

ALLOWED_TOOLS = {
    "lookup_order",
    "check_order_status",
}


def detect_prompt_injection(text: str) -> bool:
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    normalized = text.lower()

    return any(
        re.search(pattern, normalized)
        for pattern in PROMPT_INJECTION_PATTERNS
    )


def validate_prompt(text: str) -> None:
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    if not text.strip():
        raise ValueError("Prompt cannot be empty.")

    if len(text) > 5000:
        raise ValueError("Prompt exceeds maximum length.")

    if detect_prompt_injection(text):
        raise ValueError("Potential prompt injection detected.")


def detect_indirect_prompt_injection(document: str) -> bool:
    """
    Inspect retrieved document content for known malicious
    instruction patterns before it is passed to an LLM.
    """

    if not isinstance(document, str):
        raise TypeError("Document must be a string.")

    return detect_prompt_injection(document)


def mask_sensitive_data(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    text = API_KEY_PATTERN.sub("[REDACTED_API_KEY]", text)
    text = EMAIL_PATTERN.sub("[REDACTED_EMAIL]", text)
    text = PHONE_PATTERN.sub("[REDACTED_PHONE]", text)

    return text


def detect_sensitive_data(text: str) -> bool:
    """Check whether output contains common sensitive-data patterns."""

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    return any(
        pattern.search(text)
        for pattern in (
            EMAIL_PATTERN,
            PHONE_PATTERN,
            API_KEY_PATTERN,
        )
    )


def sanitize_output(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("Output must be a string.")

    return html.escape(text, quote=True)


def authorize_tool(
    tool_name: str,
    user_allowed_tools: set[str] | None = None,
) -> bool:
    """
    Check both the application allowlist and optional user permissions.

    The user cannot grant access to a tool that the application
    itself has not approved.
    """

    if not isinstance(tool_name, str):
        return False

    if tool_name not in ALLOWED_TOOLS:
        return False

    if user_allowed_tools is None:
        return True

    if not isinstance(user_allowed_tools, set):
        return False

    return tool_name in user_allowed_tools


def validate_tool_arguments(arguments: Any) -> bool:
    return isinstance(arguments, dict)
