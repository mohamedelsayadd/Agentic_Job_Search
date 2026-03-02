from .Providers import ScrapeGraph
from .ScrapeEnums import ScrapeProviders

class ScrapeFactory:
    
    def create_scrape_service(self,provider):
        if provider == ScrapeProviders.SCRAPGRAPH.value:
            return ScrapeGraph()
        else:
            raise ValueError(f"Unsupported search provider: {provider}")