from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Annotated, Literal, cast

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        validate_default=True,
    )

    app_name: str = Field(..., description="Stable service name used in logs and deployment assets.")
    app_home: Path = Field(..., description="Absolute application root for runtime assets.")
    app_env: Literal["dev", "test", "prod"] = Field(
        ..., description="Deployment environment for the current process."
    )
    app_host: str = "127.0.0.1"
    app_port: int = Field(default=8080, ge=1, le=65535)
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    mcp_gateway_url: str = "http://127.0.0.1:9090"
    mcp_allowed_servers: Annotated[list[str], NoDecode] = Field(
        default_factory=list,
        description="Allowlist for future MCP registry wiring.",
    )
    mcp_require_readonly_by_default: bool = True
    enable_human_approval: bool = True
    enable_pii_redaction: bool = True
    enable_prompt_injection_filter: bool = True
    @field_validator("app_home", mode="before")
    @classmethod
    def _coerce_app_home(cls, value: object) -> Path:
        if isinstance(value, str):
            return Path(value).expanduser()
        return cast(Path, value)

    @field_validator("app_home")
    @classmethod
    def _validate_app_home(cls, value: Path) -> Path:
        if not value.is_absolute():
            raise ValueError("APP_HOME must be an absolute path.")
        return value

    @field_validator("mcp_allowed_servers", mode="before")
    @classmethod
    def _parse_allowed_servers(cls, value: object) -> list[str]:
        if value is None or value == "":
            return []
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        if isinstance(value, list):
            return value
        raise TypeError("MCP_ALLOWED_SERVERS must be a comma-separated string or list.")

    @property
    def logs_path(self) -> Path:
        return self.app_home / "logs"

    @property
    def audit_log_path(self) -> Path:
        return self.app_home / "var" / "audit"

    @property
    def object_store_path(self) -> Path:
        return self.app_home / "var" / "object-store"

    @property
    def tmp_path(self) -> Path:
        return self.app_home / "var" / "tmp"

    def ensure_runtime_paths(self) -> None:
        for path in (self.logs_path, self.audit_log_path, self.object_store_path, self.tmp_path):
            path.mkdir(parents=True, exist_ok=True)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
