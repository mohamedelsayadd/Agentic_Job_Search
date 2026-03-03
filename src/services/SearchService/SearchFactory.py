from .Providers.TavilySearch import TavilySearch
from .SearchEnums import SearchProviders

class SerchFactory:
    
    @staticmethod
    def create_search_service(provider):
        if provider == SearchProviders.TAVILY.value:
            return TavilySearch()
        else:
            raise ValueError(f"Unsupported search provider: {provider}")