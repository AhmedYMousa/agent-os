from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import tasks
from app.database.db import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        yield
    finally:
        engine.dispose()


def create_app() -> FastAPI:
    _app = FastAPI(lifespan=lifespan)
    _app.include_router(tasks.router)
    return _app


app = create_app()
