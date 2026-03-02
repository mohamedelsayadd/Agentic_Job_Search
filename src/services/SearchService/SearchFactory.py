from Providers import TavilySearch
from SearchEnums import SearchProviders

class SerchFactory:
    
    def create_search_service(self,provider):
        if provider == SearchProviders.TAVILY.value:
            return TavilySearch()
        else:
            raise ValueError(f"Unsupported search provider: {provider}")