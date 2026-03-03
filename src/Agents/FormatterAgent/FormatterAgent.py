from src.services.LLMService import LLMFactory
from src.Agents.FormatterAgent.prompts import Prompts
from src.Agents.state import AgentState
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()


class FormatterAgent:
    def __init__(self):
        self.system_prompt = Prompts.FORMAT_PROMPT.value
        self.llm = LLMFactory.create_llm_service(provider=os.getenv("MODEL_PROVIDER"))

    def format(self, state: AgentState) -> str:
        scraped_jobs = state.get("scraped_jobs")

        messages = ChatPromptTemplate.from_messages(
            [("system", self.system_prompt), ("human", "{scraped_jobs}")]
        )

        formatted_messages = messages.format_messages(scraped_jobs=str(scraped_jobs))

        response = self.llm.chat(messages=formatted_messages).content.strip()

        return {"final_response": response, "current_step": "answer"}
