# Claude-Style Certified Architect Principles Applied

This document captures the architecture principles this scaffold follows and why they matter.

## 1. Start simple, compose deliberately

Use deterministic workflows and direct tool calls before adding autonomous loops. Add multi-agent behavior only when the task requires specialized context, tool boundaries, or independent verification.

Why: simple, composable patterns are easier to debug, evaluate, secure, and operate.

## 2. Orchestrator-worker separation

A single Orchestrator Agent owns planning, routing, state, and final assembly. Specialist agents do bounded work and return structured evidence.

Why: this avoids uncontrolled agent-to-agent recursion, makes responsibilities clear, and creates one place to enforce policy and observability.

## 3. MCP-first external access

Use MCP servers as the preferred integration boundary for Oracle, Snowflake, ServiceNow, UC4, document stores, GitHub, CRM, pricing, and external data.

Why: MCP gives a consistent tool boundary, supports namespacing, makes tools easier to govern, and reduces bespoke connector sprawl.

## 4. Least privilege and read-only by default

External tools default to read-only. Writes, deletes, production changes, privileged queries, and customer-sensitive exports require human approval.

Why: enterprise agents must minimize blast radius and preserve accountability.

## 5. Context engineering over prompt-only design

The RAG & Knowledge Agent controls what context enters the model: source relevance, freshness, citations, summarization, and token budget.

Why: agent quality depends on the full context state, not just the wording of a prompt.

## 6. Tool quality matters

MCP tools should have clear names, narrow scopes, meaningful responses, efficient payloads, and evaluation coverage.

Why: agents are only as effective and safe as the tools they can call.

## 7. Evidence-first answers

Specialists return source facts, confidence, and citations. The Verifier / Evaluator Agent checks grounding before final output.

Why: enterprise decisions need traceability and auditability.

## 8. Human-in-the-loop for risk

The Human Approval Agent gates irreversible or high-impact actions.

Why: the architecture should calibrate when to act autonomously and when to hand control back to a person.

## 9. Prompt-injection and data-boundary defense

The Policy Guardrail Agent treats retrieved documents and external records as untrusted content and prevents them from overriding system policy.

Why: agents that read inboxes, tickets, documents, or external sites can encounter malicious or conflicting instructions.

## 10. Evaluation and observability are first-class

Every workflow should have unit tests, integration tests, golden-answer evaluations, trace IDs, tool-call logs, and regression checks.

Why: long-running or tool-using agents require measurable behavior and operational feedback loops.
