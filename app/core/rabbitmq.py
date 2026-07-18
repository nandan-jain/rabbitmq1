import pika
import json

from app.config import settings

connection = None
channel = None

from pika.exceptions import AMQPConnectionError
import time

def connect():
    global connection, channel

    credentials = pika.PlainCredentials(
        settings.rabbitmq_user,
        settings.rabbitmq_password,
    )

    while True:
        try:
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(
                    host=settings.rabbitmq_host,
                    port=settings.rabbitmq_port,
                    credentials=credentials,
                )
            )

            channel = connection.channel()
            channel.queue_declare(
                queue=settings.rabbitmq_queue,
                durable=True,
            )

            print("✅ Connected to RabbitMQ")
            return

        except AMQPConnectionError:
            print("RabbitMQ not ready. Retrying in 5 seconds...")
            time.sleep(5)


def disconnect():
    global connection

    if connection and connection.is_open:
        connection.close()

    print("👋 RabbitMQ disconnected")

def publish(job: dict):
    channel.basic_publish(
        exchange="",
        routing_key=settings.rabbitmq_queue,
        body=json.dumps(job),
        properties=pika.BasicProperties(
            delivery_mode=pika.DeliveryMode.Persistent,
        ),
    )