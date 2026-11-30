import re
import unicodedata
from src.exceptions import InputValidationError

MIN_QUERY_LENGTH = 10
MAX_QUERY_LENGTH = 4000
MIN_WORD_COUNT = 3
MAX_SINGLE_WORD_LENGTH = 20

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

    normalized = unicodedata.normalize("NFKC", raw_text)
    cleaned = "".join(ch for ch in normalized if ch.isprintable() or ch in "\n\t").strip()

    if len(cleaned) < MIN_QUERY_LENGTH:
        raise InputValidationError(
            f"Query is too short (minimum {MIN_QUERY_LENGTH} characters required)."
        )

    if len(cleaned) > MAX_QUERY_LENGTH:
        raise InputValidationError(
            f"Query exceeds maximum length of {MAX_QUERY_LENGTH} characters."
        )

    words = re.findall(r"[a-zA-Z]{2,}", cleaned)
    if len(words) < MIN_WORD_COUNT or any(len(w) > MAX_SINGLE_WORD_LENGTH for w in words):
        raise InputValidationError(
            "Query must be a meaningful question with at least 3 valid words (no gibberish or numeric-only strings)."
        )

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, cleaned, flags=re.IGNORECASE):
            raise InputValidationError("Security violation: potential prompt injection detected.")

    return cleaned