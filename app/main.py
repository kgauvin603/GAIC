"""Application entrypoint scaffold.

This module intentionally avoids implementing business logic. Codex should expand this into
an API/service runtime after configuration, MCP gateway, and agent contracts are finalized.
"""

from __future__ import annotations

import argparse
from app.core.settings import Settings


def check_config() -> None:
    settings = Settings()
    print(f"{settings.app_name}: config loaded for {settings.app_env} at {settings.app_home}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-config", action="store_true")
    args = parser.parse_args()
    if args.check_config:
        check_config()
    else:
        print("Runtime not implemented yet. See tools/codex/BUILD_PLAN.md")


if __name__ == "__main__":
    main()
