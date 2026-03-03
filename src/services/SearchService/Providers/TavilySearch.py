from tavily import TavilyClient
from dotenv import load_dotenv
import os
from typing import List
from ..SearchInterface import SearchInterface

load_dotenv()

class TavilySearch(SearchInterface):
    def __init__(self):
        self.client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    
    def search(self,query:str) -> list[dict]:
        
        response = self.client.search(query=query,max_results=os.getenv("TAVILY_MAX_RESUTLS"))
        
        return [
    {
        "URL": result.get("url"),
        "metadata": {
            "content": result.get("content"),
            "score": result.get("score"),
        },
    }
    for result in response.get("results", [])
]
    
    