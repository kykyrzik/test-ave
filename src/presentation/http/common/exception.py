from functools import partial
from typing import Awaitable, Callable

from fastapi import FastAPI
from starlette import status
from starlette.requests import Request

from src.presentation.http.common.serializers.orjson import ORJSONResponse
from src.application.common.exceptions import (
    AppException,
    NotFoundError,
    UnprocessableContentError, ConflictError
)


def setup_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(NotFoundError, error_handler(status_code=status.HTTP_404_NOT_FOUND))
    app.add_exception_handler(UnprocessableContentError, error_handler(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT))
    app.add_exception_handler(ConflictError, error_handler(status_code=status.HTTP_409_CONFLICT))


def error_handler(
        status_code: int,
) -> Callable[..., Awaitable[ORJSONResponse]]:
    return partial(app_error_handler, status_code=status_code)


async def app_error_handler(request: Request, err: AppException, status_code: int) -> ORJSONResponse:
    return await handle_error(
        request=request,
        err=err,
        status_code=status_code,
    )


async def handle_error(
        request: Request,
        err: AppException,
        status_code: int,
) -> ORJSONResponse:
    error_data = err.as_dict()

    return ORJSONResponse(**error_data, status_code=status_code)
