"""Orchestrator Agent scaffold.

Responsibilities:
- Decompose user goals into explicit steps.
- Select specialist agents and MCP tools using least privilege.
- Maintain plan state and provenance.
- Route risky or irreversible actions to Human Approval Agent.
- Require Verifier/Evaluator Agent review before final response.
"""

from __future__ import annotations

from app.agents.base import AgentRequest, AgentResponse


class OrchestratorAgent:
    name = "orchestrator"

    async def run(self, request: AgentRequest) -> AgentResponse:
        return AgentResponse(
            summary="Orchestrator scaffold only. Implement planning, routing, and approval gates.",
            actions=[{"next": "implement planner and agent registry"}],
        )
