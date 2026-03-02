import logging
from fastapi import FastAPI
from src.routes import router
from src.workflow.nodes.router_node import router_node, request_search_query_node
from src.models.agent_models import AgentState

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

app = FastAPI()
app.include_router(router)

    