from typing import Any

import uvicorn

from src.infra.config_loader import Settings


def run_api_uvicorn(app: Any, config: Settings, **kw: Any) -> None:
    uv_config = uvicorn.Config(
        app,
        host=config.api_setting.host,
        port=config.api_setting.port,
        log_level="debug",
        server_header=False,
        **kw,
    )
    server = uvicorn.Server(uv_config)
    server.run()
