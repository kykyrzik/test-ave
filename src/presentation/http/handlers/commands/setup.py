from collections.abc import Callable
from typing import Any

from src.presentation.http.handlers.commands import _predict_dependency_or_raise, get_query_commands
from src.presentation.http.handlers.commands import CommandProtocol
from src.presentation.http.handlers.commands.mediator import CommandMediator


def create_command_lazy(
        command: type[CommandProtocol], **dependencies: Callable[[], Any] | Any
) -> Callable[[], CommandProtocol]:
    def _create() -> CommandProtocol:
        return command(**{k: v() if callable(v) else v for k, v in dependencies.items()})

    return _create


def setup_command_mediator(mediator: CommandMediator, **kw: Any) -> None:
    for query, command in get_query_commands().items():
        mediator.add(
            query=query,
            command_or_factory=create_command_lazy(**_predict_dependency_or_raise(command, kw, {"command"})),
        )
