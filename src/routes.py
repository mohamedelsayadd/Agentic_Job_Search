from fastapi import APIRouter,status
from fastapi.responses import JSONResponse
from src.workflow import Workflow
from src.models.user_models import UserGeneralMessage,UserSearchRequest
import os
from dotenv import load_dotenv
load_dotenv()

workflow = Workflow()

router = APIRouter(
    prefix="/api/v1/jobs",
    tags=["jobs"],
)


@router.post("/search")
async def search_jobs(user_message: UserGeneralMessage | UserSearchRequest):
    
    initial_state = {
        "messages": [],
        "user_query": user_message.content,
        "search_query": None,
        "request_search_query": None,
        "route": None,
        "search_results": None,
        "extracted_jobs": None,
        "should_continue": True,
        "error": None
    }
    
    final_state = workflow.run(initial_state)
    extrcated_jobs = final_state.get("extracted_jobs").dict()
    request_search_query = final_state.get("request_search_query")
    
    if request_search_query:
        return JSONResponse(content={"request_search_query": request_search_query},
                            status_code=status.HTTP_200_OK)
    return JSONResponse(content={"extracted_jobs": extrcated_jobs},
                        status_code=status.HTTP_200_OK)