from celery import Celery
from dotenv import load_dotenv
import os

load_dotenv()

celery_app = Celery(
    "Agentic_job_Search",
    broker=os.getenv("CELERY_BROKER_URL"),
    backend=os.getenv("CELERY_RESULT_BACKEND"),
    include=["tasks.agentic_search_service"]
)

celery_app.conf.update(
    task_serializer=os.getenv("CELERY_TASK_SERIALIZER"),
    result_serializer=os.getenv("CELERY_TASK_SERIALIZER"),
    task_time_limit=int(os.getenv("CELERY_TASK_TIME_LIMIT")),
    task_acks_late=os.getenv("CELERY_TASK_ACKS_LATE"),
    worker_concurrency=int(os.getenv("CELERY_WORKER_CONCURRENCY")),
    task_ignore_result=False,
    result_expires=3600,
    broker_connection_retry_on_startup=True,
    broker_connection_retry = True,
    broker_connection_max_retries = 10,
    worker_cancel_long_running_tasks_on_connection_loss = True,
    task_default_queue = "job_search_queue",
    task_routes = {
        "tasks.agentic_search_service.agentic_search_service": {"queue":"job_search_queue"}
        }
)