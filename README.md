# GAIC Repository Baseline

GAIC is a Python service scaffold for an MCP-first, orchestrator-worker agent system. This increment implements only the repository hardening and developer baseline from [codex/IMPLEMENTATION_PLAN.md](/Users/keithgauvin/Projects/GAIC/codex/IMPLEMENTATION_PLAN.md:1): reproducible local setup, strict configuration validation, CI checks, OEL9 deployment assets, and baseline packaging.

The intended runtime host is Oracle Enterprise Linux 9 under:

```bash
/mnt/apps/GAIC
```

The application remains intentionally light on business behavior. Real enterprise integrations are deferred until later increments and should enter through MCP boundaries first.

## Architecture intent

The design uses a coordinator-worker pattern:

- **Orchestrator Agent** plans the work, routes tasks, manages state, and gates tool access.
- **Specialist Agents** handle domain-specific work: TA, documentation, DBA, Oracle data, Snowflake/UC4/ServiceNow, underwriting, claims, compliance, CRM, pricing, and third-party data.
- **MCP Gateway** is the preferred boundary for external systems and data sources.
- **RAG & Knowledge Agent** owns retrieval, citations, chunking, and index freshness.
- **Verifier / Evaluator Agent** checks factuality, coverage, testability, and safety before outputs are returned.
- **Policy & Compliance Guardrail Agent** enforces access controls, PII handling, audit requirements, and domain compliance.
- **Human Approval Agent** escalates high-risk actions and irreversible writes.

## Developer workflow

```bash
git clone <repo-url> /mnt/apps/GAIC
cd /mnt/apps/GAIC
make install
make lint
make test
make run
```

`make install` creates `.venv`, installs pinned dependencies from `requirements-dev.lock`, and copies `.env.example` to `.env` when needed. Configuration is validated on startup and with:

```bash
.venv/bin/python -m app.main --check-config
```

The checked-in `.env.example` is optimized for local development and uses `/tmp/gaic` as the default writable runtime root. OEL9 deployment assets override `APP_HOME` to `/mnt/apps/GAIC`.

## Packaging

```bash
make package
```

This creates `dist/gaic-0.1.0.tar.gz` for OEL9 deployment.

## Repository map

```text
app/                 Service baseline, contracts, and agent scaffolding
config/              Declarative agent, MCP, RAG, and security configuration
deploy/              OEL9 deployment assets, systemd unit, nginx config, install script
docs/                Architecture, principles, decisions, and runbooks
tests/               Unit and evaluation test scaffolding
.github/workflows/   Pull request validation
```

## Notes

- External enterprise integrations are not implemented in this increment.
- MCP remains the required first boundary when those integrations are added.
- Runtime secrets should stay outside version control and outside the repository checkout in production.
