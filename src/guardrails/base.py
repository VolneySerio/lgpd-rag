from abc import ABC,abstractmethod
from dataclasses import dataclass
from enum import Enum
from typing import Generic, TypeVar

from langchain_core.documents import Document

T = TypeVar("T")

class GuardrailAction(Enum):
    ALLOW = "allow"
    BLOCK = "block"
    saniteze = "sanitize"

@dataclass
class GuardrailResult(Generic[T]):
    action: GuardrailAction
    content: T | None
    reason: str = ""

@dataclass
class ContextData:
    query: str
    Document: tuple[Document, ...]

@dataclass
class OutputData:
    query: str
    response: str
    Document: tuple[Document, ...]

class BaseGuardrail(ABC, Generic[T]):

    @abstractmethod
    def evaluate(self, content: T) -> GuardrailResult[T]:
        pass


class GuardrailBlocked(Exception):
    pass