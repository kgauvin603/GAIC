from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "end-state-architecture"
    app_home: str = "/mnt/apps/end-state-architecture"
    app_env: str = "dev"
    app_host: str = "127.0.0.1"
    app_port: int = 8080
    log_level: str = "INFO"
    mcp_gateway_url: str = "http://127.0.0.1:9090"
    mcp_require_readonly_by_default: bool = True
    enable_human_approval: bool = True
    enable_pii_redaction: bool = True
    enable_prompt_injection_filter: bool = True
