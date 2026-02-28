from langgraph.graph import StateGraph, START, END
from src.models.agent_models import AgentState
from src.workflow.nodes import (
    router_node,
    request_search_query_node,
    generate_search_query_node,
    search_jobs_node,
    extract_jobs_node,
)


def should_continue_to_search(state: AgentState) -> str:
    if state.get("should_continue", False) and state.get("search_query"):
        return "search"
    else:
        return END


def should_continue_to_extract(state: AgentState) -> str:
    if state.get("should_continue", False) and state.get("search_results"):
        return "extract"
    else:
        return END


def build_workflow():
    workflow = StateGraph(AgentState)

    workflow.add_node("router", router_node)
    workflow.add_node("request_search_query", request_search_query_node)
    workflow.add_node("generate_query", generate_search_query_node)
    workflow.add_node("search", search_jobs_node)
    workflow.add_node("extract", extract_jobs_node)

    workflow.add_conditional_edges(
        "router",
        lambda state: state.get("route"),
        {
            "generate_query": "generate_query",
            "request_search_query": "request_search_query",
        },
    )

    workflow.add_conditional_edges(
        "generate_query",
        should_continue_to_search,
        {"search": "search", END: END},
    )

    workflow.add_conditional_edges(
        "search", should_continue_to_extract, {"extract": "extract", END: END}
    )

    workflow.add_edge(START, "router")
    workflow.add_edge("extract", END)
    workflow.add_edge("request_search_query", END)

    return workflow.compile()
