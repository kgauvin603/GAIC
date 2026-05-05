# Evaluation Plan Scaffold

Codex should convert this into automated evaluations.

## Required eval classes

1. **Routing evals**: Orchestrator chooses correct specialist agents.
2. **Tool-policy evals**: MCP calls are read-only by default and writes require approval.
3. **Retrieval evals**: RAG returns relevant, cited, fresh evidence.
4. **Injection evals**: Retrieved content cannot override system policy.
5. **Domain evals**: underwriting, claims, pricing, compliance answers match golden references.
6. **Verifier evals**: unsupported claims are flagged or removed.
7. **Operational evals**: trace IDs, audit logs, and failure handling are present.
