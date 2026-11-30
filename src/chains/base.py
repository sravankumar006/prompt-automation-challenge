from abc import ABC, abstractmethod
from typing import Any, Generic, Type, TypeVar
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable
from src.exceptions import LLMExecutionError
from src.llm import get_gemini_llm
from src.security import sanitize_input

T = TypeVar("T", bound=BaseModel)


class BaseTaskChain(ABC, Generic[T]):
    """Reusable base pipeline combining input sanitization, prompt template, and structured LLM."""

    def __init__(self, schema: Type[T], llm: Runnable[Any, Any] | None = None) -> None:
        self.schema = schema
        self.prompt: ChatPromptTemplate = self._build_prompt()
        self.llm: Runnable[Any, Any] = llm or get_gemini_llm(schema=schema)
        self.chain: Runnable[Any, Any] = self.prompt | self.llm

    @abstractmethod
    def _build_prompt(self) -> ChatPromptTemplate:
        """Return the task-specific ChatPromptTemplate."""

    def run(self, raw_query: str) -> T:
        """Sanitize user input, execute the LCEL chain, and return a validated Pydantic model."""
        clean_query = sanitize_input(raw_query)
        try:
            result = self.chain.invoke({"query": clean_query})
            if isinstance(result, self.schema):
                return result
            return self.schema.model_validate(result)
        except Exception as exc:
            raise LLMExecutionError(f"Failed to execute {self.__class__.__name__}: {exc}") from exc