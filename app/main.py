from __future__ import annotations

import argparse
from typing import TYPE_CHECKING, Any

from app.core.settings import Settings, get_settings

if TYPE_CHECKING:
    from fastapi import FastAPI


def check_config() -> None:
    settings = Settings()
    settings.ensure_runtime_paths()
    print(f"{settings.app_name}: config loaded for {settings.app_env} at {settings.app_home}")


def create_app(settings: Settings | None = None) -> FastAPI:
    from fastapi import FastAPI

    resolved_settings = settings or get_settings()
    resolved_settings.ensure_runtime_paths()
    app = FastAPI(
        title=resolved_settings.app_name,
        version="0.1.0",
        description="GAIC developer baseline service.",
    )

    @app.get("/", tags=["service"])
    async def read_root() -> dict[str, Any]:
        return {
            "service": resolved_settings.app_name,
            "environment": resolved_settings.app_env,
            "mcp_first": True,
            "status": "ok",
        }

    @app.get("/health", tags=["service"])
    async def healthcheck() -> dict[str, str]:
        return {"status": "ok"}

    return app


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-config", action="store_true")
    parser.add_argument("--host")
    parser.add_argument("--port", type=int)
    args = parser.parse_args()

    if args.check_config:
        check_config()
        return

    import uvicorn

    settings = Settings()
    uvicorn.run(
        "app.main:create_app",
        factory=True,
        host=args.host or settings.app_host,
        port=args.port or settings.app_port,
        reload=settings.app_env == "dev",
    )


if __name__ == "__main__":
    main()
