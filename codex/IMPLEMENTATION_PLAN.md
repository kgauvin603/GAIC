# GAIC Codex Implementation Plan

This plan turns the preliminary GAIC architecture scaffold into a production-ready end-state solution. It is intentionally sequenced so Codex can work in small, reviewable pull requests while preserving the architecture principles documented in `docs/principles.md` and the MCP-first integration posture in `docs/decisions/ADR-0001-mcp-first.md`.

## Ground rules for Codex

Codex must keep the system deployable on OEL9 under `/mnt/apps/GAIC` unless a later ADR explicitly changes the deployment target. All external enterprise data access should use MCP as the first option, with direct SDK/API integrations allowed only when MCP is unavailable, insufficient, or explicitly approved through an ADR. Agent implementations must remain simple, composable, observable, and testable. Any agent that can mutate enterprise systems must route through policy checks, audit logging, and, where required, human approval.

## Target implementation increments

### 1. Repository hardening and developer baseline

Create a clean Python service baseline with reproducible local execution, CI validation, dependency locking, and environment validation. Ensure `README.md`, `.env.example`, and OEL9 deployment documentation stay accurate. Add Makefile targets for `install`, `lint`, `test`, `run`, and `package`.

Acceptance criteria:

- `make install`, `make test`, and `make run` work from a fresh checkout.
- CI runs linting, type checks, and tests on every pull request.
- Configuration fails fast when required environment variables are missing.
- No secrets or local credentials are committed.

### 2. Orchestrator agent contract

Build the orchestrator as the single task-entry agent. It should classify intent, select specialist agents, manage task state, enforce policy gates, and produce final responses. Keep routing deterministic where possible and avoid deeply nested autonomous loops.

Acceptance criteria:

- The orchestrator exposes a stable Python interface and HTTP route.
- Routing decisions are logged with agent name, reason, confidence, and policy outcome.
- Unit tests cover happy path, unsupported intent, policy-denied intent, and handoff-required intent.
- The orchestrator never calls external data sources directly except through approved MCP/tool gateway interfaces.

### 3. MCP gateway and tool registry

Implement the MCP gateway abstraction and configuration-driven MCP server registry from `config/mcp/servers.yaml`. The gateway should support listing tools, invoking tools, normalizing errors, timeout handling, and audit metadata.

Acceptance criteria:

- MCP servers are loaded from configuration.
- Tool calls include correlation IDs and caller agent identity.
- Timeouts, unavailable servers, and denied calls return structured errors.
- Tests use a fake MCP server/client and do not require live enterprise credentials.

### 4. Specialist agent skeletons

Implement the initial specialist agents listed in `config/agents/agent_catalog.yaml`: technical architecture, documentation, DBA, RAG, verifier, policy, approval, observability, and domain agents. At this stage, agents can return structured planning output rather than full business logic.

Acceptance criteria:

- Each agent implements the base agent contract.
- Each agent declares purpose, allowed tools, inputs, outputs, and risk level.
- The orchestrator can route to each agent through configuration.
- Tests confirm agents cannot access tools outside their allowlist.

### 5. RAG service scaffold

Implement ingestion and retrieval interfaces without binding to one vendor. Add interfaces for document loaders, chunking, embeddings, vector search, citations, and answer synthesis. External repositories should be reached via MCP first.

Acceptance criteria:

- RAG contracts support source IDs, document provenance, chunk IDs, and citations.
- Retrieval can run against a local fake index for tests.
- Answers include enough source metadata for future citation rendering.
- The RAG agent uses the MCP gateway for external source discovery when available.

### 6. Policy, approval, and audit controls

Add a policy decision point that classifies actions by risk. Add human approval workflow stubs for high-impact or mutating operations. Implement immutable-style audit events for orchestrator decisions, MCP calls, agent outputs, approvals, and deployment actions.

Acceptance criteria:

- Mutating actions require policy evaluation before tool execution.
- High-risk actions return an approval-required response instead of executing directly.
- Audit events are structured JSON and include correlation IDs.
- Tests cover allowed, denied, and approval-required decisions.

### 7. Observability and evaluation

Add structured logging, health checks, metrics hooks, trace IDs, and evaluation fixtures. The goal is to make agent behavior explainable and regression-testable before connecting real enterprise systems.

Acceptance criteria:

- `/health` and `/ready` endpoints exist.
- Logs include request ID, correlation ID, agent, tool, outcome, and latency where applicable.
- Evaluation fixtures cover routing quality, safe refusal, MCP failure handling, and answer grounding.
- CI runs a lightweight evaluation suite.

### 8. OEL9 deployment packaging

Harden the OEL9 deployment path. Finalize systemd service, nginx config, install script, directory ownership, log directory, environment file location, and rollback notes.

Acceptance criteria:

- Installation targets `/mnt/apps/GAIC`.
- Runtime config is kept outside source-controlled code.
- Service can start, stop, restart, and report status through systemd.
- Deployment runbook includes smoke tests and rollback steps.

### 9. End-to-end vertical slice

Implement one safe vertical slice from request to orchestrator to specialist agent to MCP gateway to fake or low-risk data source to final response. This proves the architecture before adding production integrations.

Acceptance criteria:

- One complete workflow is available through the API.
- The workflow includes routing, policy evaluation, MCP gateway call, specialist response, audit logging, and final synthesis.
- The workflow has unit and integration tests.
- Documentation explains the sequence and expected logs.

### 10. Production integration backlog

After the vertical slice is proven, add real integrations one at a time behind MCP or gateway adapters. Each integration needs a dedicated ADR, test fixture, permission model, timeout policy, and rollback plan.

Candidate backlog:

- GitHub MCP integration for repo, issue, and PR workflows.
- SharePoint or document-store MCP integration for enterprise knowledge retrieval.
- Jira MCP integration for engineering work tracking.
- Database metadata MCP integration for DBA workflows.
- Notification integration for approval and human handoff workflows.

## Suggested GitHub issues

Create issues from the files under `.github/ISSUE_TEMPLATE` or copy the implementation increments above into individual GitHub issues. Keep each issue small enough for one pull request.

## Codex starter prompt

Use `tools/codex/INITIAL_PROMPT.md` for the first Codex run, then assign Codex one issue at a time. For each Codex run, require tests, documentation updates, and a short explanation of architecture tradeoffs.
