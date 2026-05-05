# End-State Agentic Architecture Scaffold

Preliminary GitHub repository scaffold for the agentic architecture shown in `docs/diagrams/source-end-state-architecture.png`.

The intended runtime host is Oracle Enterprise Linux 9 under:

```bash
/mnt/apps/end-state-architecture
```

This scaffold is intentionally implementation-light. It provides the directory structure, contracts, configuration patterns, agent boundaries, MCP-first integration approach, and engineering documentation needed for Codex or another coding agent to build the full solution.

## Architecture intent

The design uses a coordinator-worker pattern:

- **Orchestrator Agent** plans the work, routes tasks, manages state, and gates tool access.
- **Specialist Agents** handle domain-specific work: TA, documentation, DBA, Oracle data, Snowflake/UC4/ServiceNow, underwriting, claims, compliance, CRM, pricing, and third-party data.
- **MCP Gateway** is the preferred boundary for external systems and data sources.
- **RAG & Knowledge Agent** owns retrieval, citations, chunking, and index freshness.
- **Verifier / Evaluator Agent** checks factuality, coverage, testability, and safety before outputs are returned.
- **Policy & Compliance Guardrail Agent** enforces access controls, PII handling, audit requirements, and domain compliance.
- **Human Approval Agent** escalates high-risk actions and irreversible writes.

## Quick start for developers

```bash
cd /mnt/apps
sudo mkdir -p /mnt/apps/end-state-architecture
sudo chown -R $USER:$USER /mnt/apps/end-state-architecture

git clone <repo-url> /mnt/apps/end-state-architecture
cd /mnt/apps/end-state-architecture
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
python -m app.main --check-config
```

## Repository map

```text
app/                 Application code scaffold
config/              Declarative agent, MCP, RAG, and security configuration
deploy/              OEL9 deployment assets, systemd unit, nginx placeholder, install scripts
docs/                Architecture, principles, decisions, runbooks, and source diagram
tests/               Unit, integration, and evaluation test skeletons
tools/codex/         Prompts and build plan for Codex implementation
.github/workflows/   CI placeholder
```

## Build order

1. Implement configuration loading and runtime settings.
2. Implement MCP gateway client and source registry.
3. Implement orchestrator planning and routing loop.
4. Implement read-only source agents first.
5. Implement RAG ingestion and retrieval with citation requirements.
6. Add verifier/evaluator and policy gates.
7. Add human approval path for write actions.
8. Add observability, audit logs, and evaluation suites.
9. Harden OEL9 deployment, systemd, secrets, and backup procedures.

See `docs/architecture.md`, `docs/principles.md`, and `tools/codex/BUILD_PLAN.md`.
