from typing import Callable, TypeVar

from fastapi import FastAPI

from src.infra.redis.redis import RedisCache, get_redis
from src.infra.config_loader import Settings
from src.presentation.http.handlers.commands import CommandMediatorProtocol
from src.presentation.http.handlers.commands.mediator import CommandMediator
from src.presentation.http.handlers.commands.setup import setup_command_mediator

DependencyType = TypeVar("DependencyType")


def singleton(value: DependencyType) -> Callable[[], DependencyType]:
    def singleton_factory() -> DependencyType:
        return value

    return singleton_factory


def setup_dependencies(app: FastAPI, settings: Settings) -> None:
    redis = get_redis(settings.redis)

    mediator = CommandMediator()
    setup_command_mediator(
        mediator,
        settings=settings,
        cache=redis
    )

    app.dependency_overrides[CommandMediatorProtocol] = singleton(mediator)
    app.dependency_overrides[RedisCache] = singleton(redis)