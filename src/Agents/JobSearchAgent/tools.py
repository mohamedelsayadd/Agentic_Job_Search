from src.services.SearchService import SerchFactory
from src.services.ScrapeService import ScrapeFactory
from langchain_core.tools import tool
from typing import List
from dotenv import load_dotenv
import os

load_dotenv()

search_service = SerchFactory().create_search_service(provider=os.getenv("SEARCH_PROVIDER"))
scrape_service = ScrapeFactory().create_scrape_service(provider=os.getenv("scrapegraph"))


@tool
def search_tool(query:str) -> List[dict]:
    """This is a search tool to search through the internet.

    Args:
        query (str): the search query.
        
    Returns:
        List[dict]: a List of Dicts, each dict contain {"URL","content","score"}
    """
    search_results = search_service.search(query=query)
    return search_results

@tool
def scrape_tool(URLs: List[str]) -> List[str]:
    """this is a scrape tool to scrape a content from URLs.

    Args:
        URLs (List[str]): the List of Input URLs.

    Returns:
        List[str]: a List of strs each is a html page .
    """
    scrape_results = scrape_service.scrape_group(URLs=URLs)
    return scrape_results

