from ..ScrapeInterface import ScrapeInterface
from typing import List
from scrapegraph_py import Client
from dotenv import load_dotenv
import os

load_dotenv()

class ScrapeGraph(ScrapeInterface):
    
    def __init__(self):
        self.client = Client(api_key=os.getenv("SCRAPEGRAPH_API_KEY"))
    
    def scrape(self, URL: str) -> str:
        
        response = self.client.scrape(
            website_url=URL
        )
        return response["html"]
    
    def scrape_group(self, URLs: List[str]) -> List[str]:
        
        pages = []
        for URL in URLs:
            response = self.client.scrape(
            website_url=URL
            )
            pages.append(response["html"])
            
        return pages