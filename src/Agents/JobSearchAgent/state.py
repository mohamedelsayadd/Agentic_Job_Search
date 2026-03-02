from typing import Annotated, TypedDict
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    messages: Annotated[list, add_messages]
    user_preferences: dict   # e.g. location, role, experience level
    found_jobs: list         # accumulated job results