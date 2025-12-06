from fastapi import FastAPI, APIRouter

from .contacts import contacts_router


def setup_endpoints(app: FastAPI) -> None:
    router = APIRouter(prefix="/api")
    router.include_router(contacts_router)
    app.include_router(router)