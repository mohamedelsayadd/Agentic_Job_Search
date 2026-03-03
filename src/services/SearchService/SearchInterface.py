from abc import ABC, abstractmethod
from typing import List

class SearchInterface(ABC):
    
    @abstractmethod
    def search(self, query: str) -> List:
        
        return [
            {"URL":"",
             "metadate":
                 {"content":"","score":""}}
        ]