from datetime import datetime

import redis

from app.config import settings

redis_client: redis.Redis | None = None


def connect():
    global redis_client

    redis_client = redis.Redis(
        host=settings.redis_host,
        port=settings.redis_port,
        decode_responses=True,
    )

    redis_client.ping()

    print("✅ Connected to Redis")


def disconnect():
    global redis_client

    if redis_client:
        redis_client.close()

    print("👋 Redis disconnected")


def add_job(job_id: str):
    redis_client.hset(
        f"job:{job_id}",
        mapping={
            "status": "queued",
            "created_at": datetime.now().isoformat(),
        },
    )

def update_job_status(job_id: str, status: str):
    redis_client.hset(
        f"job:{job_id}",
        mapping={
            "status": status,
            "updated_at": datetime.now().isoformat(),
        },
    )

def get_job_status(job_id: str) -> dict | None:
    job_key = f"job:{job_id}"

    if not redis_client.exists(job_key):
        return None

    status = redis_client.hmget(job_key, "status")
    return status[0]
