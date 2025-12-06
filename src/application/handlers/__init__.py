import inspect
from asyncio import Protocol
from typing import Any, get_overloads, get_type_hints, get_origin, get_args, overload

from src.application.address.dto import Address
from src.application.common import dto
from src.application.handlers.base import CommandProtocol, RT, QT, Command
from src.application.handlers.mediator import CommandType, AwaitableProxy
from src.application.contacts.commands.get_address_with_contact import GetAddressQuery, GetAddressWithContactCommand
from src.application.contacts.commands.set_address_by_contact import SetAddressByContactCommand, SetAddressByContactQuery
from src.application.contacts.commands.delete_address_by_contact import DeleteAddressByContactQuery, DeleteAddressByContactCommand
from src.application.contacts.commands.update_address_by_contact import UpdateAddressByContactQuery, UpdateAddressByContactCommand


class CommandMediatorProtocol(Protocol):
    @overload
    def send(self, query: GetAddressQuery) -> AwaitableProxy[GetAddressWithContactCommand, Address]:
        ...
    @overload
    def send(self, query: SetAddressByContactQuery) -> AwaitableProxy[SetAddressByContactCommand, None]:
        ...

    @overload
    def send(self, query: UpdateAddressByContactQuery) -> AwaitableProxy[UpdateAddressByContactCommand, None]:
        ...
    @overload
    def send(self, query: DeleteAddressByContactQuery) -> AwaitableProxy[DeleteAddressByContactCommand, None]:
        ...
    def send(self, query: QT, **kwargs: Any) -> AwaitableProxy[CommandType, RT]: ...


def _predict_dependency_or_raise(
        actual: dict[str, Any],
        expectable: dict[str, Any],
        non_checkable: set[str] | None = None,
) -> dict[str, Any]:
    if not non_checkable:
        non_checkable = set()

    missing = [k for k in actual if k not in expectable and k not in non_checkable]
    if missing:
        details = ", ".join(f"`{k}`:`{actual[k]}`" for k in missing)
        raise TypeError(f"Did you forget to set dependency for {details}?")

    return {k: value if (value := expectable.get(k)) else actual[k] for k in actual}


def _retrieve_command_params(command: CommandProtocol) -> dict[str, Any]:
    return {k: v.annotation for k, v in inspect.signature(command).parameters.items()}


def get_query_commands() -> dict[type[dto.DTO], dict[str, type[CommandProtocol] | Any]]:
    commands = {}
    overloads = get_overloads(CommandMediatorProtocol.send)
    for send in overloads:
        hints = get_type_hints(send)
        query, proxy = hints.get("query"), hints.get("return")

        if not query or not proxy:
            raise TypeError(
                "Did you forget to annotate your overloads? "
                "It should contain :query: param and :return: AwaitableProxy generic"
            )
        origin = get_origin(proxy)
        if origin is not AwaitableProxy:
            raise TypeError("Return type must be a type of AwaitableProxy.")

        args = get_args(proxy)

        if len(args) < 2:
            raise TypeError("AwaitableProxy must have two generic parameters")

        command = args[0]
        if not issubclass(command, Command):
            raise TypeError("command must inherit from base Command class.")

        commands[query] = {"command": command, **_retrieve_command_params(command)}

    return commands
