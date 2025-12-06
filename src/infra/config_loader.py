from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


async def get_path_to_root():
    return Path(__file__).parent.parent.parent


class APISetting(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=f"{get_path_to_root()}/.env", env_prefix="API_", case_sensitive=False, extra="ignore"
    )
    host: str = "127.0.0.1"
    port: int = 8001
    metric: bool = False
    is_dev: bool = False


class RedisSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file="./.env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        env_prefix="REDIS_",
        extra="ignore",
    )

    host: str = "127.0.0.1"
    port: int = 6379
    password: str | None = None


class Settings(BaseSettings):
    api_setting: APISetting = APISetting()
    redis: RedisSettings = RedisSettings()


def load_setting() -> Settings:
    return Settings()
