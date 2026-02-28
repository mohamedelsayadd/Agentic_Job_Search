from langchain_core.prompts import ChatPromptTemplate
from src.models.agent_models import AgentState
from src.prompts import AIJobPrompts
from src.workflow.services.llm_factory import get_llms
import logging

logger = logging.getLogger(__name__)

search_llm, _, _ = get_llms()


def generate_search_query_node(state: AgentState):
    logger.info("Starting search query generation")

    user_query = state.get("user_query")
    logger.info(f"User query: {user_query}")

    messages = ChatPromptTemplate.from_messages(
        [("system", AIJobPrompts.SEARCH_PROMPT.value), ("user", user_query)]
    )

    formated_messages = messages.format_messages()

    try:
        logger.info("Invoking search LLM to generate query")
        response = search_llm.invoke(formated_messages)
        search_query = response.content.strip()
        logger.info(f"Generated search query: {search_query}")

        return {
            "search_query": search_query,
            "should_continue": True,
            "error": None,
            "messages": [response],
        }

    except Exception as e:
        logger.error(f"Failed to generate search query: {e}")
        return {
            "search_query": state.get("user_query"),
            "should_continue": True,
            "error": e,
        }
