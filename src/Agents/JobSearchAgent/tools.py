from src.services.SearchService import SerchFactory
from src.services.ScrapeService import ScrapeFactory
from src.Agents.state import AgentState
from src.Agents.JobSearchAgent.models import AIJobSearchResult, AIJobOpportunity
from src.Agents.JobSearchAgent.prompts import Prompts
from typing import List, Dict, Any
from dotenv import load_dotenv
import os

load_dotenv()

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
    optimized_query = state.get("optimized_query") or state.get("user_query")

    search_results = search_service.search(query=optimized_query)
    URLs = [result["URL"] for result in search_results]

    return {"URLs": URLs, "current_step": "search"}


async def scrape_tool(state: Dict[str, Any]) -> Dict[str, Any]:
    """this is a scrape tool to scrape a content from URLs.

    Args:
        state: Current workflow state.

    Returns:
        Dict: Partial state update containing:
            - scraped_jobs
            - current_step
    """

    URLs = state.get(
        "URLs",
    ) or ["https://eg.indeed.com/viewjob?jk=ca7bd4d28b2046cf&from=shareddesktop_copy"]

    scrape_results = await scrape_service.scrape_group(
        URLs=URLs, prompt=Prompts.ScrapingPrompt.value, schema=AIJobOpportunity
    )
    return {"scraped_jobs": scrape_results, "current_step": "scrape"}
