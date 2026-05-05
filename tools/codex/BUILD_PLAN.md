# Codex Build Plan

Use this scaffold as the starting repository. Build incrementally and keep each PR small.

## Phase 1: Foundation

- Add FastAPI health, readiness, and version endpoints.
- Add structured logging with trace IDs.
- Add settings validation for `/mnt/apps/end-state-architecture`.
- Add CI lint, type checks, and tests.

## Phase 2: MCP Gateway

- Implement MCP client transport.
- Load `config/mcp/servers.yaml`.
- Enforce read-only default and server/tool allowlists.
- Add contract tests with mocked MCP servers.

## Phase 3: Agent Runtime

- Implement agent registry from `config/agents/agent_catalog.yaml`.
- Implement Orchestrator planning loop.
- Implement specialist agent input/output contracts.
- Route all cross-agent calls through Orchestrator.

## Phase 4: RAG

- Implement document ingestion contracts.
- Implement chunking for requirements, mappings, policy docs, schema metadata, and domain knowledge.
- Require citations and freshness metadata.
- Add retrieval evaluation suite.

## Phase 5: Governance

- Implement Policy Guardrail Agent.
- Add prompt-injection tests.
- Add PII detection/redaction stubs.
- Implement Human Approval Agent and approval queue.

## Phase 6: Domain Agents

- DBA Agent for Oracle metadata and SQL.
- TA Agent for requirement-to-implementation analysis.
- Documentation Agent for design docs and runbooks.
- Domain agents for underwriting, claims, compliance, CRM, pricing, operations, and third-party data.

## Phase 7: Production Readiness

- systemd deployment.
- audit-log rotation.
- metrics endpoint.
- dashboards and alerts.
- backup/restore runbooks.
