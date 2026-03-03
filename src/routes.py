from fastapi import APIRouter, status,Request
from fastapi.responses import JSONResponse
from src.Agents.workflow import Workflow
from src.Agents import AgentState
from src.models.user_models import UserQuery
import os
from dotenv import load_dotenv

load_dotenv()

workflow = Workflow()

router = APIRouter(
    prefix="/api/v1/jobs",
    tags=["jobs"],
)

@router.post("/search")
async def search_jobs(request:Request,user_query:UserQuery):
    
    workflow = request.app.state.workflow
    
    initial_state = AgentState(user_query=user_query.content,current_step="START")
    
    final_state = await workflow.run_workflow(state=initial_state)
    final_response = final_state.get("final_response")
    
    print(final_state)

    return JSONResponse(
        content={"model_response": final_response},
        status_code=status.HTTP_200_OK
    )
