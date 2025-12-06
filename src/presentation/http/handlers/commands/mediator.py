from collections.abc import Callable, Generator
from typing import Any, Generic, TypeVar, cast

from src.presentation.http.handlers.commands.base import QT, RT, CommandProtocol

CommandType = TypeVar("CommandType", bound=CommandProtocol)


class AwaitableProxy(Generic[CommandType, RT]):
    __slots__ = (
        "_command",
        "_kw",
    )

    def __init__(self, command: CommandType, **kw: Any) -> None:
        self._command = command
        self._kw = kw

    def __await__(self) -> Generator[None, None, RT]:
        result = yield from self._command(**self._kw).__await__()
        return cast(RT, result)


def _resolve_factory(
        command_or_factory: Callable[[], CommandProtocol] | CommandProtocol,
) -> CommandProtocol:
    if isinstance(command_or_factory, CommandProtocol):
        return command_or_factory
    return command_or_factory()


class CommandMediator:
    def __init__(self) -> None:
        self._commands: dict[type[Any], Callable[[], CommandProtocol] | CommandProtocol] = {}

    def add(
            self,
            query: type[QT],
            command_or_factory: Callable[[], CommandProtocol] | CommandProtocol,
    ) -> None:
        self._commands[query] = command_or_factory

    def send(self, query: QT, **kwargs: Any) -> AwaitableProxy[CommandProtocol, RT]:
        handler = _resolve_factory(self._commands[type(query)])
        return AwaitableProxy(handler, query=query, **kwargs)
