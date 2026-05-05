---
name: Codex implementation task
about: Small implementation task for Codex-generated PRs
title: "[Codex] "
labels: codex, implementation
assignees: ''
---

## Objective

Describe the smallest useful increment to implement.

## Architecture constraints

- Preserve OEL9 deployment under `/mnt/apps/GAIC`.
- Use MCP first for external enterprise data sources.
- Keep agent workflows simple, composable, observable, and testable.
- Route mutating or high-risk actions through policy, audit, and approval gates.

## Acceptance criteria

- [ ] Implementation is covered by tests.
- [ ] Configuration and documentation are updated.
- [ ] No secrets, tokens, or local credentials are committed.
- [ ] CI passes.
- [ ] The PR explains the architecture tradeoffs.

## Notes for Codex

Reference `codex/IMPLEMENTATION_PLAN.md`, `docs/principles.md`, and the ADRs under `docs/decisions/` before changing the architecture.
