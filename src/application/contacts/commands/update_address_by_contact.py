from typing import Any

from src.application.address.dto import Address
from src.application.common import DTO
from src.application.common.exceptions import UnprocessableContentError, NotFoundError, ConflictError
from src.application.contacts.dto import Contacts
from src.application.handlers.base import Command
from src.infra.redis.redis import RedisCache


class UpdateAddressByContactQuery(DTO):
    contacts: Contacts
    address: Address


class UpdateAddressByContactCommand(Command[UpdateAddressByContactQuery, None]):
    __slots__ = ("_redis",)

    def __init__(self, redis: RedisCache) -> None:
        self._redis = redis

    async def execute(self, query: UpdateAddressByContactQuery, **kwargs: Any) -> None:
        phone = query.contacts.phone

        result = await self._redis.get_single(phone)
        if result is  None:
            raise NotFoundError("По данному номеру телефона адрес не найден")
        else:
            await self._redis.set_single(phone, query.address.address)
