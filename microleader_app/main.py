import uvicorn

from contextlib import asynccontextmanager

from fastapi import FastAPI

from microleader_app.helpers.indexes import create_indexes
from microleader_app.core.config import get_settings
from microleader_app.core.mongo import create_mongo_client
from microleader_app.api.client import router as client_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    client = create_mongo_client(settings.mongodb_uri)
    db = client[settings.mongodb_db_name]

    app.state.mongo_client = client
    app.state.db = db

    create_indexes(db)

    yield

    client.close()


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        lifespan=lifespan,
    )

    app.include_router(client_router)

    @app.get("/health", tags=["health"])
    def health_check():
        return {"status": "ok"}

    return app


app = create_app()


def main():
    settings = get_settings()
    uvicorn.run(
        "microleader_app.main:app",
        reload=True,
    )


if __name__ == "__main__":
    main()
