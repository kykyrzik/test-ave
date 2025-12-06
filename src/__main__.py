from fastapi import FastAPI

from src.presentation.http.main import init_app
from src.infra.server.uvicorn import run_api_uvicorn
from src.infra.config_loader import Settings, load_setting


def main() -> None:
    settings: Settings = load_setting()
    app: FastAPI = init_app(settings)
    run_api_uvicorn(app, settings)


if __name__ == "__main__":
    main()
