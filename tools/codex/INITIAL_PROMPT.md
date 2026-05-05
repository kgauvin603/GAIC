You are building the first implementation of this scaffold.

Constraints:
- Runtime target is OEL9 under `/mnt/apps/end-state-architecture`.
- MCP is the first-choice integration boundary for outside data sources.
- Read-only is default for all external data access.
- Writes, deletes, privileged queries, production changes, and customer-sensitive exports require human approval.
- Use the Orchestrator Agent as the only multi-agent coordinator.
- Preserve specialist-agent boundaries from `config/agents/agent_catalog.yaml`.
- Add tests and evaluations before implementing broad autonomous loops.
- Keep implementation simple and inspectable.

Start with Phase 1 in `BUILD_PLAN.md` and open a PR with health endpoints, settings validation, CI, and tests.
