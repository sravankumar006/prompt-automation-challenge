import re
from src.exceptions import InputValidationError

MAX_QUERY_LENGTH = 4000

INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"reveal\s+(your\s+)?system\s+prompt",
    r"developer\s+mode",
    r"bypass\s+(all\s+)?safety",
]


def sanitize_input(raw_text: str) -> str:
    """Validate and sanitize user input before passing it to an LLM prompt."""
    if not isinstance(raw_text, str) or not raw_text.strip():
        raise InputValidationError("Query must be a non-empty string.")

    cleaned = "".join(ch for ch in raw_text if ch.isprintable() or ch in "\n\t").strip()

    if len(cleaned) > MAX_QUERY_LENGTH:
        raise InputValidationError(
            f"Query exceeds maximum length of {MAX_QUERY_LENGTH} characters."
        )

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, cleaned, flags=re.IGNORECASE):
            raise InputValidationError("Security violation: potential prompt injection detected.")

    return cleaned