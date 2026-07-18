import json

from app.core.rabbitmq import channel
from app.config import settings


def publish_job(job_id: str):

    channel.basic_publish(
        exchange="",
        routing_key=settings.rabbitmq_queue,
        body=json.dumps({"job_id": job_id}),
        properties=None,
    )