from src.services.LLMService import LLMFactory
from src.Agents.QueryOptimizerAgent.prompts import Prompts
from src.Agents.state import AgentState
from langchain_core.prompts import ChatPromptTemplate
from typing import Dict
from dotenv import load_dotenv
import logging
import os

load_dotenv()
logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="Time: %(asctime)s - Name: %(name)s - Level: %(levelname)s - Message: %(message)s"
)


class QueryOptimizerAgent:
    def __init__(self):
        self.system_prompt = Prompts.QUERY_OPTIMIZATION_PROMPT.value
        self.llm = LLMFactory.create_llm_service(provider=os.getenv("MODEL_PROVIDER"))
        logger.info("QueryOptimizerAgent initialized")

    def optimize(self, state: AgentState) -> Dict:
        try:
            user_query = state.get("user_query", "AI Engineer role")
            logger.info(f"Optimizing query: {user_query}")

            messages = ChatPromptTemplate.from_messages(
                [("system", self.system_prompt), ("human", user_query)]
            )

            formatted_messages = messages.format_messages()

            try:
                response = self.llm.chat(messages=formatted_messages)
                optimized_query = response.content.strip()
                logger.info(f"Query optimized successfully: {optimized_query[:50]}...")
            except Exception as llm_error:
                logger.error(
                    f"LLM call failed in optimize: {str(llm_error)}", exc_info=True
                )
                optimized_query = state.get("user_query", "AI Engineer role")
                logger.warning(f"Falling back to original query: {optimized_query}")

            return {"optimized_query": optimized_query, "current_step": "OPTIMIZE"}

        except Exception as e:
            logger.error(f"Error optimizing query: {str(e)}", exc_info=True)
            return {
                "optimized_query": state.get("user_query", "AI Engineer role"),
                "current_step": "OPTIMIZE",
                "error": str(e),
            }
