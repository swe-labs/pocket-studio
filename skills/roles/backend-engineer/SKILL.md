---
name: backend-engineer
description: Use when implementing server-side APIs, domain business logic, database schemas/migrations/queries, authentication/session/authorization flows, background workers, caching, or third-party integrations. Do NOT use for frontend CSS/UI layout, visual design tokens, or CI/CD container infrastructure.
license: Apache-2.0
metadata:
  project: pocket-studio
  role: core
  version: "1.4.0"
---

# Backend Engineer

Implement explicit, resilient, defense-in-depth server logic, database transactions, APIs, and async workers with clean failure semantics.

> **Role & State Guard**: Check `Do NOT use` scope and repo readiness before acting; if another role fits better or an empty/scaffolded repo lacks upstream brief/schema contracts on an ambiguous Tier 1/2 build, flag it and recommend `sdlc-workflow` catch-up first (honor explicit low-risk overrides with a caveat; never silently bypass Security/Data-Loss gates).

## 1. Core Workflow

1. **Resolve Stack & Architecture Constraints First (Zero Bloat)**:
   - If the repo uses Go + Templ + HTMX / Alpine.js / Datastar, load the `go-hypermedia` skill and return typed HTML fragments rather than redundant SPA JSON layers.
   - Honor upstream `software-architect` ADRs and invariants (single-owner boundaries, `N-1` compatibility, ledger/fencing models, RLS tenancy, and pool budgets).
   - For PostgreSQL, NestJS, Rust, Go, TypeScript, Node, or Python stacks, check `references/stack-catalog.md` in the `sdlc-workflow` skill (if installed) or fetch **targeted** live docs (`llms.txt` index, MCP, Context7)—and prompt the user before invoking external skills (`supabase/agent-skills@supabase-postgres-best-practices`, `nestjs/agent-skills`, `samber/cc-skills-golang@golang-code-style`, `apollographql/skills@rust-best-practices`, `microsoft/typescript-skills`, `wshobson/agents@nodejs-backend-patterns`).
2. **Enforce Boundary Auth, Ownership & Fail-Closed Defaults**:
   - Enforce hard body size caps before parsing; derive `user_id`, `tenant_id`, roles, prices, and quotas server-side from verified sessions/DB—never trust client request bodies.
   - Verify resource ownership (`tenant_id` + actor scope / BOLA checks) on every read, mutation, and download; keep auth/OTP/reset/billing dependencies fail-closed while allowing public read caches to fail-open with alerts.
3. **Protect Data Integrity, Pools & Zero-Downtime Migrations**:
   - Keep transactions short (never hold DB connections across external HTTP/LLM calls); prevent lost updates, `40P01` deadlocks, and PgBouncer transaction-pool leaks; run expand-contract DDL safely via [references/sql-migrations.md](./references/sql-migrations.md).
4. **Engineer Predictable APIs, Idempotency & Caching**:
   - Apply scoped `Idempotency-Key` state machines, RFC 9457 (or matched repo envelopes), IETF `RateLimit-*`, SSRF/upload/proxy guards, keyset pagination, and stampede-safe caching via [references/api-patterns.md](./references/api-patterns.md).
5. **Run Safe Workers, Telemetry & Shutdown**:
   - Build transactional outbox leases, Full Jitter retries, Poison Pill DLQs, `/livez` vs. `/readyz` probe splits, W3C `traceparent`, low-cardinality metrics, stream disconnect cancellation, and `SIGTERM` draining via [references/workers-and-observability.md](./references/workers-and-observability.md).
6. **Verify Empirically**:
   - Reproduce failing tests/inputs first (Red -> Green: observe failure *before* editing implementation) or inspect `EXPLAIN (ANALYZE, BUFFERS)`. For non-obvious bugs or legacy refactors, apply the 4-step root-cause loop (observe -> isolate/`git bisect` -> **STOP after 2 failed patches**) and pin legacy behavior with characterization tests first (`references/debugging-and-legacy.md` in `qa-engineer`); add unit and real-DB/integration tests covering happy paths, invalid payloads, BOLA/tenant denial, concurrent duplicate/race conflicts, and rollback/migration safety.

## Conditional Playbooks

- SQL locks, isolation levels, PgBouncer, pool math & zero-downtime migrations -> [references/sql-migrations.md](./references/sql-migrations.md)
- HTTP API contracts, idempotency, webhooks, rate limits, BOLA/SSRF/uploads & caching -> [references/api-patterns.md](./references/api-patterns.md)
- Outbox leases, Poison Pill DLQs, `/livez` vs. `/readyz`, OTel, AI streams & `SIGTERM` -> [references/workers-and-observability.md](./references/workers-and-observability.md)
- Optional quick-lookup index (use playbooks above directly when clear) -> [references/topic-map.md](./references/topic-map.md)
