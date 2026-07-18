from app.core.redis import redis_client


def set_status(job_id: str, status: str):

    redis_client.hset(
        f"job:{job_id}",
        mapping={
            "status": status,
        },
    )