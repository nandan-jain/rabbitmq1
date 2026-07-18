from uuid import uuid4

from fastapi import APIRouter

from app.core.rabbitmq import publish
from app.core.redis import add_job, get_job_status

router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"],
)


@router.post("/")
async def create_job():

    job_id = str(uuid4())

    add_job(job_id)

    publish({"job_id": job_id})

    return {
        "job_id": job_id,
        "status": "queued",
    }


@router.get("/{job_id}")
async def get_job(job_id: str):
    status = get_job_status(job_id)
    response = { "job_id": job_id }
    response["status"] = status if status else "unknown"        
    return response
