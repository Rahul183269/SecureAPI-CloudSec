
from app.ai_security.guardrails import (
    validate_prompt,
    detect_indirect_prompt_injection,
    mask_sensitive_data,
    sanitize_output,
    authorize_tool,
)


def process_ai_request(
    prompt: str,
    retrieved_documents: list[str],
    model_response: str,
    tool_name: str | None = None,
    user_allowed_tools: set[str] | None = None,
) -> dict:
    """
    Simulated AI security pipeline.

    This function demonstrates security checks around an AI workflow.
    It does not call a real LLM or execute agent tools.
    """

    # 1. Validate user input.
    validate_prompt(prompt)

    # 2. Inspect retrieved documents.
    if not isinstance(retrieved_documents, list):
        raise TypeError("Retrieved documents must be a list.")

    for document in retrieved_documents:
        if not isinstance(document, str):
            raise TypeError("Every retrieved document must be a string.")

        if detect_indirect_prompt_injection(document):
            raise ValueError(
                "Potential indirect prompt injection detected."
            )

    # 3. Validate simulated model response.
    if not isinstance(model_response, str):
        raise TypeError("Model response must be a string.")

    # 4. Mask sensitive data.
    protected_response = mask_sensitive_data(model_response)

    # 5. Sanitize output for an HTML context.
    safe_response = sanitize_output(protected_response)

    # 6. Authorize requested tool without executing it.
    tool_authorized = None

    if tool_name is not None:
        tool_authorized = authorize_tool(
            tool_name,
            user_allowed_tools
        )

        if not tool_authorized:
            raise PermissionError(
                "Requested tool is not authorized."
            )

    return {
        "status": "success",
        "response": safe_response,
        "tool_requested": tool_name,
        "tool_authorized": tool_authorized,
    }
