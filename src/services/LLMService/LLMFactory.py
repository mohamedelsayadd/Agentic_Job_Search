from .LLMEnums import LLMProviders
from .Providers import OpenAIProvider, OllamaProvider
from dotenv import load_dotenv
import os

load_dotenv()


class LLMFactory:
    
    @staticmethod
    def create_llm_service(provider: str):
        
        if provider == LLMProviders.OPENAI.value:
            return OpenAIProvider(
                model=os.getenv("OPENAI_MODEL"),
                temperature=os.getenv("OPENAI_TEMPRATURE"),
                base_url=os.getenv("OPENAI_BASE_URL")
            )
            
        elif provider == LLMProviders.OLLAMA.value:
            return OllamaProvider(
                model=os.getenv("OLLAMA_MODEL") ,
                temperature=os.getenv("OLLAMA_TEMPRATURE"),
                base_url=os.getenv("OLLAMA_BASE_URL")
            )
        else:
            raise ValueError(f"Unsupported LLM provider: {provider}")
