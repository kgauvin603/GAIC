from __future__ import annotations

from fastapi.testclient import TestClient

from app.core.settings import Settings
from app.main import create_app


def test_service_routes_expose_baseline_status() -> None:
    settings = Settings(
        app_name="gaic",
        app_home="/tmp/gaic",
        app_env="test",
        mcp_allowed_servers=["github", "documents"],
        _env_file=None,
    )
    client = TestClient(create_app(settings))

    root_response = client.get("/")
    health_response = client.get("/health")

    assert root_response.status_code == 200
    assert root_response.json()["service"] == "gaic"
    assert root_response.json()["mcp_first"] is True
    assert health_response.status_code == 200
    assert health_response.json() == {"status": "ok"}
