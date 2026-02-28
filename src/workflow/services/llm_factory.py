from langchain_ollama import ChatOllama
from src.models.agent_models import AIJobSearchResult, AIJobSearchRouter
from dotenv import load_dotenv
import os

load_dotenv()


class LLMFactory:
    _instance = None

    def __init__(self):
        self.search_llm = ChatOllama(model=os.getenv("SEARCH_MODEL"), temperature=0.7)
        self.parse_llm = ChatOllama(
            model=os.getenv("PARSER_MODEL"), temperature=0.2
        ).with_structured_output(AIJobSearchResult)
        self.router_llm = ChatOllama(
            model=os.getenv("ROUTER_MODEL"), temperature=0.0
        ).with_structured_output(AIJobSearchRouter)

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance


def get_llms():
    factory = LLMFactory.get_instance()
    return factory.search_llm, factory.parse_llm, factory.router_llm
