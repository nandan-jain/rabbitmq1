import json
import logging
import time

from app.core import rabbitmq
from app.core import redis

logger = logging.getLogger(__name__)


def process_job(ch, method, properties, body):
    try:
        payload = json.loads(body)
        job_id = payload.get("job_id")
        if not job_id:
            logger.error("Missing job_id: %r", payload)
            ch.basic_ack(delivery_tag=method.delivery_tag)
            return

    except json.JSONDecodeError:
        logger.error("Received invalid JSON: %r", body)
        ch.basic_ack(delivery_tag=method.delivery_tag)
        return
    except KeyError:
        logger.error("Received job without 'job_id': %r", payload)
        ch.basic_ack(delivery_tag=method.delivery_tag)
        return

    logger.info("Received job %s", job_id)

    try:
        redis.update_job_status(job_id, "processing")

        logger.info("Generating PDF...")
        time.sleep(10)

        redis.update_job_status(job_id, "completed")

        logger.info("Completed %s", job_id)

        ch.basic_ack(delivery_tag=method.delivery_tag)

    except Exception:
        logger.exception("Failed to process job %s", job_id)


def main():
    redis.connect()
    rabbitmq.connect()

    rabbitmq.channel.basic_consume(
        queue="pdf_jobs",
        on_message_callback=process_job,
    )

    print("Worker waiting for jobs...")

    rabbitmq.channel.start_consuming()


if __name__ == "__main__":
    main()