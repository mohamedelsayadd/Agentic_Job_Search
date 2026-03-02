from ..LLMInterface import LLMInterface
from typing import Any, List
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage
from dotenv import load_dotenv
import os

load_dotenv()


class OpenAIProvider(LLMInterface):
    def __init__(self,
                 api_key: str,
                 model: str ,
                 temperature: float ,
                 base_url: str = None,
                 ):
        
        self.llm = ChatOpenAI(
            api_key=api_key,
            model=model,
            temperature=temperature,
            base_url=base_url
        )

    def chat(self, messages: List[BaseMessage]) -> BaseMessage:
        return self.llm.invoke(messages)

    def stream(self, messages: List[BaseMessage]):
        return self.llm.stream(messages)

    def with_structured_output(self, schema: Any):
        return self.llm.with_structured_output(schema)

    def get_model_name(self) -> str:
        return self.model
