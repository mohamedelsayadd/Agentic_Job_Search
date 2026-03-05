from src.services.LLMService import LLMFactory
from src.Agents.FormatterAgent.prompts import Prompts
from src.Agents.state import AgentState
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os
import logging

load_dotenv()
logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="Time: %(asctime)s - Name: %(name)s - Level: %(levelname)s - Message: %(message)s"
)


class FormatterAgent:
    def __init__(self):
        self.system_prompt = Prompts.FORMAT_PROMPT.value
        self.llm = LLMFactory.create_llm_service(provider=os.getenv("MODEL_PROVIDER"))
        logger.info("FormatterAgent initialized")

    def format(self, state: AgentState) -> str:
        try:
            scraped_jobs = state.get("scraped_jobs")
            logger.info(
                f"Formatting {len(scraped_jobs) if scraped_jobs else 0} scraped jobs"
            )

            messages = ChatPromptTemplate.from_messages(
                [("system", self.system_prompt), ("human", "{scraped_jobs}")]
            )

            formatted_messages = messages.format_messages(
                scraped_jobs=str(scraped_jobs)
            )

            try:
                response = self.llm.chat(messages=formatted_messages)
                formatted_response = (
                    response.content.strip()
                    if hasattr(response, "content")
                    else str(response)
                )
                logger.info("Jobs formatted successfully")
                return {"final_response": formatted_response, "current_step": "ANSWER"}
            except Exception as llm_error:
                logger.error(
                    f"LLM call failed in format: {str(llm_error)}", exc_info=True
                )
                return {
                    "final_response": "Unable to format jobs at this time. Please try again later.",
                    "current_step": "ANSWER",
                    "error": f"LLM error: {str(llm_error)}",
                }
        except Exception as e:
            logger.error(f"Error formatting jobs: {str(e)}", exc_info=True)
            return {
                "final_response": "Unable to format jobs at this time.",
                "current_step": "ANSWER",
                "error": str(e),
            }
