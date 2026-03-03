from typing import TypedDict,Annotated,List,Dict,Optional
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    """State for the job search agent workflow"""
    user_query: str
    optimized_query: Optional[str]
    URLs: Optional[List[str]]
    scraped_jobs: Optional[List[Dict]]
    final_response: Optional[str]
    messages: Annotated[List[BaseMessage], add_messages]
    current_step: str
    error: Optional[str]