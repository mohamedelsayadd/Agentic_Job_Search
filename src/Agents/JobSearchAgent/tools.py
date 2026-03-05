from src.services.SearchService import SerchFactory
from src.services.ScrapeService import ScrapeFactory
from src.Agents.state import AgentState
from src.Agents.JobSearchAgent.models import AIJobSearchResult, AIJobOpportunity
from src.Agents.JobSearchAgent.prompts import Prompts
from typing import List, Dict, Any
from dotenv import load_dotenv
import os
import logging

load_dotenv()
logger = logging.getLogger(__name__)
logging.basicConfig(
    level=logging.INFO,
    format="Time: %(asctime)s - Name: %(name)s - Level: %(levelname)s - Message: %(message)s"
)

search_service = SerchFactory().create_search_service(
    provider=os.getenv("SEARCH_PROVIDER")
)
scrape_service = ScrapeFactory().create_scrape_service(
    provider=os.getenv("SCRAPE_PROVIDER")
)


def search_tool(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Search the internet using the optimized query (if exists)

    Args:
        state: Current workflow state.

    Returns:
        Dict: Partial state update containing:
            - URLs
            - current_step
    """
    try:
        optimized_query = state.get("optimized_query") or state.get("user_query")
        logger.info(f"Searching for: {optimized_query}")

        search_results = search_service.search(query=optimized_query)
        URLs = [result["URL"] for result in search_results]

        logger.info(f"Found {len(URLs)} search results")
        return {"URLs": URLs, "current_step": "SEARCH"}
    except Exception as e:
        logger.error(f"Error in search_tool: {str(e)}", exc_info=True)
        return {"URLs": [], "current_step": "SEARCH", "error": str(e)}


async def scrape_tool(state: Dict[str, Any]) -> Dict[str, Any]:
    """this is a scrape tool to scrape a content from URLs.

    Args:
        state: Current workflow state.

    Returns:
        Dict: Partial state update containing:
            - scraped_jobs
            - current_step
    """
    try:
        URLs = state.get("URLs") 

        logger.info(f"Scraping {len(URLs)} URLs")

        scrape_results = await scrape_service.scrape_group(
            URLs=URLs, prompt=Prompts.ScrapingPrompt.value, schema=AIJobOpportunity
        )
        logger.info(f"Scraped {len(scrape_results) if scrape_results else 0} jobs")
        return {"scraped_jobs": scrape_results, "current_step": "SCRAPE"}
    except Exception as e:
        logger.error(f"Error in scrape_tool: {str(e)}", exc_info=True)
        return {"scraped_jobs": [], "current_step": "SCRAPE", "error": str(e)}
