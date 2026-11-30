class PromptAutomationError(Exception):
    """Base exception for all errors in the Prompt Automation Challenge."""


class MissingAPIKeyError(PromptAutomationError):
    """Raised when GEMINI_API_KEY is missing or still set to the placeholder."""


class InputValidationError(PromptAutomationError):
    """Raised when user input is empty, too long, or fails security checks."""


class LLMExecutionError(PromptAutomationError):
    """Raised when Gemini fails to return a valid response after retries."""    