# ADR-0002: Orchestrator-worker multi-agent pattern

## Status
Accepted for scaffold

## Decision
Use one Orchestrator Agent to plan, route, supervise, and assemble results. Specialist agents must have bounded responsibilities and structured outputs.

## Consequences
- Agent responsibilities are easier to reason about.
- Policy and verification can be centralized.
- Cross-agent communication should go through the orchestrator, not peer-to-peer.
