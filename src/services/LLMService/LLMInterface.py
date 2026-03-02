from abc import ABC, abstractmethod
from typing import Any, List, Dict
from langchain_core.messages import BaseMessage
from langchain_core.outputs import ChatGeneration, ChatResult


class LLMInterface(ABC):
    @abstractmethod
    def chat(self, messages: List[BaseMessage]) -> BaseMessage:
        pass

    @abstractmethod
    def stream(self, messages: List[BaseMessage]):
        pass

    @abstractmethod
    def with_structured_output(self, schema: Any):
        pass

    @abstractmethod
    def get_model_name(self) -> str:
        pass