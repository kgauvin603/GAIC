# Architecture Scaffold

## Source diagram interpretation

The uploaded end-state diagram shows three central agents:

- TA Agent
- Documentation Agent
- DBA Agent

It also shows four major source clusters:

1. Oracle platform data: Oracle metadata, Oracle SQL, Oracle data.
2. Snowflake-side operational feeds: UC4 data, ServiceNow data, FF data.
3. Requirements and mapping content: requirements, mapping documents, CCM.
4. RAG/domain content: requirements, policy and coverage documents, underwriting knowledge, claims data, regulatory and compliance, customer and CRM data, product and pricing, internal operations, and third-party or external data.

This scaffold preserves those agents and adds the control-plane agents needed for a production-grade, Claude-style agentic architecture.

## Target architecture

```mermaid
flowchart TB
  User[User / API Client] --> API[FastAPI Service]
  API --> Orchestrator[Orchestrator Agent]
  Orchestrator --> Policy[Policy & Compliance Guardrail Agent]
  Orchestrator --> MCP[MCP Gateway Agent]
  Orchestrator --> TA[TA Agent]
  Orchestrator --> Docs[Documentation Agent]
  Orchestrator --> DBA[DBA Agent]
  Orchestrator --> RAG[RAG & Knowledge Agent]
  Orchestrator --> Verify[Verifier / Evaluator Agent]
  Orchestrator --> Human[Human Approval Agent]

  MCP --> Oracle[(Oracle MCP Server)]
  MCP --> Snowflake[(Snowflake MCP Server)]
  MCP --> ServiceNow[(ServiceNow MCP Server)]
  MCP --> UC4[(UC4 MCP Server)]
  MCP --> Documents[(Documents MCP Server)]
  MCP --> GitHub[(GitHub MCP Server)]
  MCP --> External[(Approved External MCP Servers)]

  RAG --> Vector[(Vector Store)]
  RAG --> Object[(Object Store)]
  Verify --> Audit[(Audit / Evaluation Store)]
  Policy --> Audit
  MCP --> Audit
```

## Control plane

The control plane coordinates work and enforces policy.

- **Orchestrator Agent**: decomposes tasks, chooses specialists, tracks state, and prevents uncontrolled cross-agent chatter.
- **MCP Gateway Agent**: centralizes external tool discovery, namespacing, credentials, read-only defaults, and audit logging.
- **Policy Guardrail Agent**: checks access policy, PII, prompt injection, regulatory constraints, and data minimization.
- **Verifier / Evaluator Agent**: checks whether outputs are grounded, complete, cited, and schema-conformant.
- **Human Approval Agent**: requires explicit approval before writes, deletes, privileged queries, or material business decisions.
- **Observability Agent**: monitors traces, failures, token use, latency, evaluation drift, and operational health.

## Specialist plane

The specialist plane maps to the source diagram and business domains.

- **TA Agent**: requirements, mapping, technical-analysis, and solution-impact work.
- **Documentation Agent**: architecture docs, decisions, runbooks, and traceable summaries.
- **DBA Agent**: Oracle metadata, SQL, schema impact, lineage, and performance concerns.
- **Oracle Source Agent**: normalizes Oracle facts for downstream specialists.
- **Snowflake Source Agent**: normalizes UC4, ServiceNow, FF, and analytics data.
- **Document Intake Agent**: ingests requirements, mapping docs, CCM, policy, coverage, and compliance documents.
- **RAG & Knowledge Agent**: retrieval, chunking, citation packaging, freshness checks, and index maintenance.
- **Domain Agents**: underwriting, claims, regulatory/compliance, customer/CRM, product/pricing, operations, and third-party data.

## Data plane

All outside systems should be reached through MCP where practical. Direct SDK or database access is a fallback that must be justified by an ADR.

Read-only access is the default. Writes require policy checks, audit logging, and human approval.

## Runtime on OEL9

The service root should be `/mnt/apps/end-state-architecture`. Persistent runtime directories should be placed under:

```text
/mnt/apps/end-state-architecture/var/audit
/mnt/apps/end-state-architecture/var/object-store
/mnt/apps/end-state-architecture/var/tmp
```

Use systemd for process supervision and an approved reverse proxy pattern when exposing the API.
