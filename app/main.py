
import os
import aio_pika
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel

# Load RabbitMQ connection settings from .env
load_dotenv()
RABBIT_URL = os.getenv("RABBIT_URL")

app = FastAPI(title="RabbitMQ Lab 7")


class OrderRequest(BaseModel):
    order_id: int
    product: str
    quantity: int
    delivery_method: str


@app.post("/orders", status_code=202)
async def submit_order(order: OrderRequest):

    # Connect to RabbitMQ
    connection = await aio_pika.connect_robust(RABBIT_URL)

    async with connection:
        # Open a channel
        channel = await connection.channel(publisher_confirms=True)

        # Create the queue if it doesn't exist
        queue = await channel.declare_queue(
            "orders_queue",
            durable=True
        )

        # Convert the order into a persistent message
        message = aio_pika.Message(
            body=order.model_dump_json().encode(),
            content_type="application/json",
            delivery_mode=aio_pika.DeliveryMode.PERSISTENT,
        )

        # Publish the message to RabbitMQ
        await channel.default_exchange.publish(
            message,
            routing_key=queue.name
        )

    return {"status": "queued", "order_id": order.order_id}
