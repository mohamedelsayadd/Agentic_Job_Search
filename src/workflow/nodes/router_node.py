from langchain_core.prompts import ChatPromptTemplate
from src.models.agent_models import AgentState
from src.prompts import AIJobPrompts
from src.workflow.services.llm_factory import get_llms
import logging

logger = logging.getLogger(__name__)

_, _, router_llm = get_llms()


def router_node(state: AgentState):
    logger.info("Switching user query type if needed")

    messages = ChatPromptTemplate.from_messages(
        [
            ("system", AIJobPrompts.ROUTER_PROMPT.value),
            ("user", state.get("user_query", "")),
        ]
    )

    formated_messages = messages.format_messages()

    
    llm_router_decesion_schema = router_llm.invoke(formated_messages)
    llm_router_decesion = llm_router_decesion_schema.llm_decision.strip()
    logger.info(f"LLM router decision: {llm_router_decesion}")
    
    return {
        "route": llm_router_decesion,
        "messages": formated_messages,
        "should_continue": True,
        "user_query": state.get("user_query"),
    }


def request_search_query_node(state: AgentState):
    return {
        "request_search_query": AIJobPrompts.SEARCH_QUERY_REQUEST_MESSAGE.value,
        "should_continue": False,
    }

