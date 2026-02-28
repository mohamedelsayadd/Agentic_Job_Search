from src.models.agent_models import AgentState
from src.Search import SearchService
import logging

logger = logging.getLogger(__name__)

search_service = SearchService()


def search_jobs_node(state: AgentState):
    logger.info("Starting job search")
    try:
        search_query = state.get("search_query", state.get("user_query"))
        logger.info(f"Executing search for query: {search_query}")
        search_result = search_service.search(search_query)

        results_count = len(search_result.get("results", []))
        logger.info(f"Search completed, found {results_count} results")

        return {
            "search_results": search_result.get("results", []),
            "should_continue": True,
            "error": None,
        }

    except Exception as e:
        logger.error(f"Job search failed: {e}")
        return {"search_results": [], "should_continue": False, "error": str(e)}
