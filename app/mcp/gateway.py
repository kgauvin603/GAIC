"""MCP gateway client scaffold.

All outside data-source access should prefer MCP servers where available before custom SDKs or
point integrations. Keep tools namespaced, least-privileged, observable, and testable.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class McpToolCall:
    server: str
    tool: str
    arguments: dict[str, Any]
    readonly: bool = True


class McpGatewayClient:
    def __init__(self, base_url: str) -> None:
        self.base_url = base_url

    async def call_tool(self, call: McpToolCall) -> dict[str, Any]:
        raise NotImplementedError("Implement MCP JSON-RPC/SSE/client transport here.")
