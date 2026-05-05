from __future__ import annotations

from pathlib import Path

import pytest
from pydantic import ValidationError

from app.core.settings import Settings


def test_settings_load_from_explicit_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_NAME", "gaic")
    monkeypatch.setenv("APP_HOME", "/tmp/gaic")
    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.setenv("MCP_ALLOWED_SERVERS", "github,documents")

    settings = Settings()

    assert settings.app_name == "gaic"
    assert settings.app_home == Path("/tmp/gaic")
    assert settings.app_env == "test"
    assert settings.mcp_allowed_servers == ["github", "documents"]
    assert settings.audit_log_path == Path("/tmp/gaic/var/audit")


def test_settings_fail_fast_when_required_values_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in ("APP_NAME", "APP_HOME", "APP_ENV", "MCP_ALLOWED_SERVERS"):
        monkeypatch.delenv(name, raising=False)

    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_settings_require_absolute_app_home(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_NAME", "gaic")
    monkeypatch.setenv("APP_HOME", "relative/path")
    monkeypatch.setenv("APP_ENV", "test")

    with pytest.raises(ValidationError):
        Settings(_env_file=None)
