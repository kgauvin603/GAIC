# Workflows

Codex should implement deterministic workflows before autonomous behavior where possible:

- source discovery
- read-only retrieval
- evidence synthesis
- verifier pass
- human approval for write actions
- audit logging

Prefer explicit workflow state machines for predictable tasks and reserve autonomous agent loops for ambiguous, multi-step tasks.
