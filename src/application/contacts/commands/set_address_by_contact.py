from typing import Any

from src.application.address.dto import Address
from src.application.common import DTO
from src.application.common.exceptions import UnprocessableContentError, NotFoundError, ConflictError
from src.application.contacts.dto import Contacts
from src.application.handlers.base import Command
from src.infra.redis.redis import RedisCache


class SetAddressByContactQuery(DTO):
    contacts: Contacts
    address: Address


class SetAddressByContactCommand(Command[SetAddressByContactQuery, None]):
    __slots__ = ("_redis",)

    def __init__(self, redis: RedisCache) -> None:
        self._redis = redis

    async def execute(self, query: SetAddressByContactQuery, **kwargs: Any) -> None:
        phone = query.contacts.phone

        result = await self._redis.get_single(phone)
        if result:
            raise ConflictError("По данному номеру телефона адрес уже существует")
        else:
            await self._redis.set_single(phone, query.address.address)
