from ..ScrapeInterface import ScrapeInterface
from typing import List
from scrapegraphai.graphs import SmartScraperGraph
import asyncio
from src.Agents.JobSearchAgent.models import AIJobOpportunity
from dotenv import load_dotenv
import os

load_dotenv()

class ScrapeGraph(ScrapeInterface):
    
    def __init__(self):
        self.graph_config = {
            "llm": {
                    "model": "ollama/gpt-oss:120b-cloud",
                    "model_tokens": 127000,
                    "format": "json",
                    },
                    "verbose": False,
                    "headless": False,}
                                    
    
    async def scrape(self, URL: str, prompt: str,
                     schema = AIJobOpportunity ) -> dict:
        
        smart_scraper_graph = SmartScraperGraph(
            prompt=prompt,
            source=URL,
            config=self.graph_config,
            schema=schema
        )
        result = await asyncio.to_thread(smart_scraper_graph.run)
        return result
    
    async def scrape_group(self, URLs: List[str], prompt: str,
                           schema = AIJobOpportunity) -> List[dict]:
        
        pages = []
        for URL in URLs:
            smart_scraper_graph = SmartScraperGraph(
            prompt=prompt,
            source=URL,
            config=self.graph_config,
            schema=schema
        )
            result = await asyncio.to_thread(smart_scraper_graph.run)
            pages.append(result)
            
        return pages