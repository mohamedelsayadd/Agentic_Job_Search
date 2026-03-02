from abc import ABC, abstractmethod
from typing import List

class ScrapeInterface(ABC):
    
    @abstractmethod
    def scrape(self, URL: str) -> list:
        
        pass
    @abstractmethod
    def scrape_group(self, URLs: List[str]) -> list:
        
        pass