from fastapi import APIRouter, status
from fastapi.responses import JSONResponse
from models.user_models import UserQuery
from tasks.agentic_search_service import agentic_search_service
from celery.result import AsyncResult
from celery_app import celery_app
from dotenv import load_dotenv

load_dotenv()


router = APIRouter(
    prefix="/api/v1/jobs",
    tags=["jobs"],
)

@router.post("/search")
async def search_jobs(user_query:UserQuery):
    
    task = agentic_search_service.delay(
        user_query_content=user_query.content
    )

    return JSONResponse(
        content={"ًwe Are Processing Your Search, please Query about Your Process after several minutes using this ID":task.id},
        status_code=status.HTTP_200_OK
    )

@router.get("/query/{task_id}")
def query_result(task_id:str):
    
    task_result = AsyncResult(id=task_id,app=celery_app)
    
    response = {
        "task_id": task_id,
        "status": task_result.status,
        "result": task_result.result if task_result.ready() else None
    }
    return JSONResponse(
        content=response,
        status_code=status.HTTP_200_OK
    )