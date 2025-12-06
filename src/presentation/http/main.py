from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.presentation.http.common.exception import setup_exception_handlers
from src.presentation.http.common.serializers.orjson import ORJSONResponse
from src.infra.config_loader import Settings
from src.presentation.http.dependency import setup_dependencies
from src.presentation.http.endpoints import setup_endpoints


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    yield
    if hasattr(app.state, "engine"):
        await app.state.engine.dispose()


def init_app(settings: Settings) -> FastAPI:
    app = FastAPI(
        title="test-ave",
        lifespan=lifespan,
        default_response_class=ORJSONResponse,
        docs_url="/api/docs",
        redoc_url="/api/redoc",
        openapi_url="/api/openapi.json",
    )
    setup_exception_handlers(app)
    setup_endpoints(app)
    setup_dependencies(app, settings)
    return app