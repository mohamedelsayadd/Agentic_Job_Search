from .Providers.ScrapeGraph import ScrapeGraph
from .ScrapeEnums import ScrapeProviders

class ScrapeFactory:
    
    @staticmethod
    def create_scrape_service(provider):
        if provider == ScrapeProviders.SCRAPGRAPH.value:
            return ScrapeGraph()
        else:
            raise ValueError(f"Unsupported search provider: {provider}")