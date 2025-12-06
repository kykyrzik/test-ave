from typing import Annotated

from fastapi import APIRouter, Depends, status

from src.application.address.dto import Address
from src.application.contacts.commands.get_contacts import GetAddressQuery
from src.application.handlers import CommandMediatorProtocol
from src.presentation.http.common.docs import NotFoundError, UnprocessableContentError
from src.presentation.http.common.providers.stub import Stub
from src.presentation.http.common.serializers.orjson import OkResponse


contacts_router = APIRouter(
    prefix="/contacts",
    tags=[
        "contacts",
    ],
)


@contacts_router.get(
    "/get-address",
    status_code=status.HTTP_200_OK,
    response_model=Address,
    responses={
        status.HTTP_404_NOT_FOUND: {"model": NotFoundError},
        status.HTTP_422_UNPROCESSABLE_CONTENT: {"model": UnprocessableContentError}

    }
)
async def get_address(
        body: GetAddressQuery,
        mediator: Annotated[CommandMediatorProtocol, Depends(Stub(CommandMediatorProtocol))]
) -> OkResponse[Address]:
    result = await mediator.send(body)
    return OkResponse(result)