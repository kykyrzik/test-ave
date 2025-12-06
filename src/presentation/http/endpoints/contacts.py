from typing import Annotated

from fastapi import APIRouter, Depends, status

from src.application.address.dto import Address
from src.application.contacts.commands.delete_address_by_contact import DeleteAddressByContactQuery
from src.application.contacts.commands.get_address_with_contact import GetAddressQuery
from src.application.contacts.commands.set_address_by_contact import SetAddressByContactQuery
from src.application.contacts.commands.update_address_by_contact import UpdateAddressByContactQuery

from src.application.contacts.dto import Contacts
from src.application.handlers import CommandMediatorProtocol
from src.presentation.http.common.docs import NotFoundError, UnprocessableContentError, ConflictError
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
async def get_address_with_contact(
        body: Annotated[GetAddressQuery, Depends()],
        mediator: Annotated[CommandMediatorProtocol, Depends(Stub(CommandMediatorProtocol))]
) -> OkResponse[Address]:
    result = await mediator.send(body)
    return OkResponse(result)


@contacts_router.post(
    "/set-address",
    status_code=status.HTTP_200_OK,
    responses={
        status.HTTP_409_CONFLICT: {"model": ConflictError},
        status.HTTP_422_UNPROCESSABLE_CONTENT: {"model": UnprocessableContentError}

    }
)
async def set_address_by_contact(
        body: SetAddressByContactQuery,
        mediator: Annotated[CommandMediatorProtocol, Depends(Stub(CommandMediatorProtocol))]
) -> None:
    await mediator.send(body)



@contacts_router.patch(
    "/update-address",
    status_code=status.HTTP_200_OK,
    responses={
        status.HTTP_404_NOT_FOUND: {"model": NotFoundError},
        status.HTTP_422_UNPROCESSABLE_CONTENT: {"model": UnprocessableContentError}

    }
)
async def update_address_by_contact(
        contact: Annotated[Contacts, Depends()],
        body: Address,
        mediator: Annotated[CommandMediatorProtocol, Depends(Stub(CommandMediatorProtocol))]
) -> None:
    await mediator.send(UpdateAddressByContactQuery(contacts=contact, address=body))


@contacts_router.delete(
    "/delete-address",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={
        status.HTTP_409_CONFLICT: {"model": NotFoundError},
        status.HTTP_422_UNPROCESSABLE_CONTENT: {"model": UnprocessableContentError}

    }
)
async def delete_address_by_contact(
        contacts: Annotated[Contacts, Depends()],
        mediator: Annotated[CommandMediatorProtocol, Depends(Stub(CommandMediatorProtocol))]
):
    await mediator.send(DeleteAddressByContactQuery(contacts=contacts))