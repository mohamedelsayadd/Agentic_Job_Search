from tavily import TavilyClient
from dotenv import load_dotenv
import os

load_dotenv()

class SearchService:
    def __init__(self):
        self.client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    
    def search(self,query):
        response = self.client.search(query=query)
        return response
    
    