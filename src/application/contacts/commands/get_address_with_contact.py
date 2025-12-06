from typing import Any

from src.application.address.dto import Address
from src.application.common.exceptions import UnprocessableContentError, NotFoundError
from src.application.contacts.dto import Contacts
from src.application.handlers.base import Command
from src.infra.redis.redis import RedisCache


class GetAddressQuery(Contacts):
    ...


class GetAddressWithContactCommand(Command[GetAddressQuery, Address]):
    __slots__ = ("_redis",)

    def __init__(self, redis: RedisCache) -> None:
        self._redis = redis

    async def execute(self, query: GetAddressQuery, **kwargs: Any) -> Address:
        phone = query.phone

        result = await self._redis.get_single(phone)

        if not result:
            raise NotFoundError("По данному номеру телефона адрес не найден")
        return Address(address=result)