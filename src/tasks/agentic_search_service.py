from celery_app import celery_app
from models.user_models import UserQuery
from Agents.state import AgentState
from Agents import Workflow
from datetime import datetime
import asyncio
from dotenv import load_dotenv
import os

load_dotenv()

@celery_app.task(bind=True)
def agentic_search_service(self, user_query_content:str):
    return asyncio.run(_agentic_search_service(self, user_query_content=user_query_content))


async def _agentic_search_service(task_instance, user_query_content:str):
    
    starts_at = datetime.now()
    task_instance.update_state(
        state="PROGRESS",
        meta = {
            "starts at":str(starts_at)
        }
    )
    
    initial_state = AgentState(user_query=user_query_content,current_step="START")
    workflow = Workflow()
    
    final_state = await workflow.run_workflow(state=initial_state)
    final_response = final_state.get("final_response")
    
    return {
        "modle_response" : final_response
    }