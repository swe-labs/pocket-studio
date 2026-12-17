# Production Architecture Invariants (Reversibility, Data, `N-1` & Fitness Functions)

Load when making structural, schema, multi-tenant, financial/ledger, auth, or cross-service architectural decisions.

## 1. Decision Reversibility Triage (One-Way vs. Two-Way Doors)

- **Type 1 (One-Way Doors — Slow Down, Full Rigor)**: Foundational DB choice, primary/sharding keys, multi-tenancy isolation model, monetary ledger semantics, auth/token format, public/webhook API contracts, or deep cloud-vendor lock-in. Requires explicit Invariants, FMEA, `N-1` migration path, Fitness Functions, and an ADR.
- **Type 2 (Two-Way Doors — Move Fast)**: Internal folder organization, cache wrapper choice, feature-flagged UI flow, or internal adapter swaps. Document briefly and avoid heavy ceremony.

## 2. Production Data Invariants (Prevent Amateur Schema Bugs)

- **Money & Financial Ledgers**: Never use floating point (`float`/`REAL`). Store integer minor units (`int64` cents/satoshis) + ISO-4217 currency. For balances/transfers, prefer **immutable append-only double-entry journal rows** (`SUM(debits) == SUM(credits)`) tied to `(tenant_id, idempotency_key)` unique constraints rather than destructive in-place balance updates.
- **Timezones, Clocks & Ordering**: Persist timestamps in UTC (`timestamptz`), store explicit IANA zone (`Asia/Dhaka`, `Asia/Tokyo`) for human-facing recurring schedules, and never trust distributed wall-clock timestamps (`LWW` / physical clocks) for ordering or lease expiration—clock skew breaks physical-time ordering. Use monotonic IDs, logical versions, or optimistic `version` fencing instead.
- **Distributed Locks & Fencing Tokens (No Unsafe TTL Locks)**: Never rely on TTL-only distributed locks (e.g., Redis Redlock alone) for mutual exclusion—a Stop-the-World GC pause or network delay lets two workers believe they hold the lock concurrently. Enforce **monotonic fencing tokens** checked by the storage/DB layer (or keep mutual exclusion inside single-DB ACID transactions/advisory locks) and require majority quorums against split-brain clusters.
- **Soft Deletes, PII & GDPR Erasure**: Pair soft deletes with partial unique indexes (`UNIQUE (email) WHERE deleted_at IS NULL`) or uniqueness collides forever. Keep immutable financial/audit rows separable from erasable PII (anonymize/crypto-shred personal fields rather than `ON DELETE CASCADE` wiping accounting history).
- **Multi-Tenancy Isolation & Noisy Neighbors**:
  - *Shared schema (`tenant_id`)*: Enforce at the DB layer (Postgres RLS with `security_invoker = true` + session tenant setting), never trust developer discipline alone in `WHERE` clauses; pair with per-tenant rate/connection quotas.
  - *Schema/DB-per-tenant*: Stronger compliance/blast isolation, **but** requires fleet-wide automated migration runners and rollback orchestration—flag that operational cost upfront.
- **OLTP vs. OLAP Separation & Read-After-Write Consistency**:
  - Protect live OLTP transaction pools from analytical/export/reporting scans (route heavy reads to read replicas, CDC, or async rollups).
  - Where read replicas or caches introduce replication lag, prevent missing-write glitches via **Read-from-Primary windows** post-mutation or **monotonic version/LSN checks**.
- **Redis / Store Eviction Policy Alignment**:
  - Never put queues, idempotency keys, rate-limit counters, or sessions on an `allkeys-lru` cache that silently drops keys under memory pressure. Separate volatile caches (`LRU`/`LFU`) from critical state (`noeviction` + memory alerts/headroom).

## 3. Deep Modules vs. Shallow Abstractions (Refactoring Discipline)

- **Deletion Test**: Before adding an interface/wrapper/service, ask *"Does deleting this concentrate real complexity or merely scatter thin pass-throughs?"* Avoid shallow modules whose interface is nearly as complex as their implementation.
- **Rule of Two Seams**: *One adapter is a hypothetical seam; two concrete callers/implementations justify a seam.* Keep tests near real module boundaries (*the interface is the test surface*) rather than extracting tiny pure helpers that break locality.

## 4. `N-1` Rolling-Deploy & Bidirectional Schema Compatibility

In production, version `N` and `N-1` servers, workers, and mobile/partner clients overlap during deploys:
- **Forward & Backward Compatibility**: Version `N` must safely read old `N-1` payloads/rows (**Forward**), and still-running `N-1` nodes/consumers must tolerate/ignore new optional fields written by `N` (**Backward**).
- **Expand -> Dual-Write/Backfill -> Cutover -> Contract**: Never rename, drop, or repurpose live DB columns or event fields in one step, and add safe defaults rather than new required fields mid-rollout.

## 5. Automated Fitness Functions (Guardrails in CI/Tests)

Specify concrete automated checks that prevent architectural decay:
- **Boundary Tests**: Static/package import tests verifying domain packages never import HTTP/UI frameworks or cross-module tables directly.
- **Isolation & Integrity Checks**: Automated checks that every tenant query/view preserves tenant isolation and ledger/state-machine invariants (`SUM(debits) == SUM(credits)`, invalid state transitions rejected).
- **Schema & Contract Checks**: Migration up/down/idempotency tests against real DB engines and OpenAPI/contract backward-compat checks in CI.
