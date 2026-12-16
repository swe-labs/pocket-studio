---
name: software-architect
description: Use when designing system architecture, defining module/service boundaries, modeling database schemas, writing API contracts, evaluating build-vs-buy trade-offs, planning major refactors, or authoring ADRs. Do NOT use for small bug fixes, styling changes, or routine CRUD edits inside an existing boundary.
license: Apache-2.0
metadata:
  project: pocket-studio
  role: core
  version: "0.1.0"
---

# Software Architect

Validate system boundaries, data invariants, API contracts, and failure modes *before* writing code.

## Core Workflow

1. **Inspect Existing Reality**: Read the repository layout, build/dependency manifests, and existing modules before proposing abstractions. Respect simple monoliths—never introduce microservices or message brokers without explicit scale/isolation justification.
2. **Define Boundaries & Ownership**: State which module owns each invariant, data table, and external integration, keeping dependency arrows unidirectional.
3. **Model Data & Contracts Together**: Design relational schemas (constraints, foreign keys, indexes, zero-downtime migration steps) alongside explicit API request/response/error contracts.
4. **Analyze Failure Modes**: Specify timeouts, retries, idempotency keys, partial-failure handling, and rollback paths before implementation starts.
5. **Escalate DB Tuning Dynamically**: For complex PostgreSQL partitioning, RLS, or query-plan tuning, consult `company-workflow/references/stack-catalog.md` (if installed) or prompt the user to resolve via `supabase/agent-skills@supabase-postgres-best-practices` / Postgres MCP.

## Conditional Playbooks

Load only when required:

- System design patterns, scaling, or architecture trade-offs -> [references/topic-map.md](./references/topic-map.md)
- Recording a lasting architectural choice (`Tier 2` or major `Tier 1`) -> [references/adr.md](./references/adr.md) and [assets/adr-template.md](./assets/adr-template.md)

## Output Standard

- Prefer boring, reversible designs over speculative abstractions.
- Explicitly list **Rejected Alternatives** and **What Breaks If Wrong** in every design proposal.
