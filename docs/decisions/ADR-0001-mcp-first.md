# ADR-0001: MCP-first source integration

## Status
Accepted for scaffold

## Context
The target architecture depends on several outside systems: Oracle, Snowflake, UC4, ServiceNow, document repositories, GitHub, CRM, pricing, and external datasets.

## Decision
Use MCP as the first-choice integration boundary for outside data sources. Direct SDKs, direct database drivers, or bespoke APIs are allowed only when an approved MCP server does not exist or cannot meet a required control.

## Consequences
- Source access is easier to govern and audit.
- Tool namespacing and read-only defaults are consistent.
- Some custom MCP wrappers may need to be built.
- Integration testing must include MCP server contract tests.
