from pydantic import field_validator

from src.application.common import DTO
from src.application.common.exceptions import UnprocessableContentError


class Contacts(DTO):
    phone: str

    @field_validator("phone")
    def normalize_phone(cls, phone: str):
        phone = phone.strip()
        if phone.startswith("+"):
            phone = phone[1:]

        if not phone.isdigit():
            raise UnprocessableContentError("В номере телефона должны быть только цифры")

        if not (10 <= len(phone) <= 15):
            raise UnprocessableContentError("Номер телефона должен содержать от 10 до 15 цифр")
