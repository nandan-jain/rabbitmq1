from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import settings
from app.core import rabbitmq, redis
from app.routers import jobs


@asynccontextmanager
async def lifespan(app: FastAPI):

    rabbitmq.connect()
    redis.connect()

    yield

    rabbitmq.disconnect()
    redis.disconnect()


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    lifespan=lifespan,
)

app.include_router(jobs.router)


@app.get("/")
async def health():
    return {
        "application": settings.app_name,
        "version": settings.app_version,
        "status": "healthy",
    }