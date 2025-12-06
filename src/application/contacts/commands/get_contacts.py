from typing import Any

from src.application.address.dto import Address
from src.application.common.exceptions import UnprocessableContentError, NotFoundError
from src.application.contacts.dto import Contacts
from src.application.handlers.base import Command
from src.infra.redis.redis import RedisCache


class GetAddressQuery(Contacts):
    ...


class GetTableContractorCommand(Command[GetAddressQuery, Address]):
    __slots__ = ("redis",)

    def __init__(self, redis: RedisCache) -> None:
        self._redis = redis

    async def execute(self, query: GetAddressQuery, **kwargs: Any) -> Address:
        phone = query.phone
        phone = phone.strip()

        if phone.startswith("+"):
            phone = phone[1:]

        if not phone.isdigit():
            raise UnprocessableContentError("В номере телефона должны быть только цифры")

        if not (10 <= len(phone) <= 15):
            raise UnprocessableContentError("Номер телефона должен содержать от 10 до 15 цифр")

        result = await self._redis.get_single(phone)

        if result:
            raise NotFoundError("По данному номеру телефона адрес не найден")
        return Address(address=result)