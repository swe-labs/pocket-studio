# Software Architect Topic Map (`roadmap.sh` & Staff+ Audited)

Audited against `roadmap.sh` (*Software Architect*, *System Design*, *Design Architecture*) and Staff+ production practices. 1-line diagnostic triggers only:

- **Irreversible Choice / Blast Risk** -> Classify *Type 1 (One-Way Door)* vs. *Type 2 (Two-Way Door)* upfront; enforce measurable *NFRs* (`p95`/`p99`, `RTO`/`RPO`) + ADR + FMEA + `N-1` plan on Type 1.
- **App Structure / Coupling Sprawl** -> Use *Modular Monolith* with *CQS* (separate command invariants from read queries), single-owner tables, inward dependency rules (*Policy vs. Detail*), and CI *Fitness Functions*.
- **Distributed Locks & Clock Skew** -> Never rely on TTL-only locks (GC pauses) or physical clocks for ordering; enforce monotonic *Fencing Tokens* at the DB/storage layer and majority quorums against split-brain.
- **DB Commit + Queue / Email / Webhook** -> Prevent *Dual-Write* split-brain via *Transactional Outbox* inside the ACID boundary.
- **Monetary / Balance / Ledger State** -> Use integer minor units + ISO currency + *append-only double-entry ledger* with `(tenant_id, idempotency_key)` uniqueness—never float or naive mutable balance columns.
- **Timezones & Soft-Deleted PII** -> Store UTC + explicit IANA zone; use partial unique indexes (`WHERE deleted_at IS NULL`) and separate erasable PII from immutable audit/accounting rows.
- **Cascading Outages / Retry Storms** -> Build *FMEA* matrix enforcing non-default timeouts, circuit breakers, *Retry Budgets*, *Singleflight* coalescing, bulkheads, and load shedding.
- **Rolling Deploys / Schema Changes** -> Enforce *`N-1` Compatibility* via *Expand -> Dual-Write/Backfill -> Cutover -> Contract* and additive-only contracts.
- **High-Read Bottlenecks** -> Fix N+1 queries and missing composite/partial indexes *before* introducing Redis; define cache invalidation, stampede protection, and TTL upfront.
- **Multi-Tenancy Isolation** -> Enforce DB-layer tenant isolation (Postgres RLS `security_invoker` or schema/DB split) + per-tenant pool/rate quotas against noisy neighbors.
- **Replica Lag & Cache Eviction** -> Route post-write reads via *Primary Windows* or *LSN tokens*; keep critical state on `noeviction` stores (never volatile LRU caches), and separate *OLTP vs. OLAP* scans.
- **Event Streams & Distributed Workflows** -> Guard *Poison Pills* via max-retry DLQs; prefer *Saga Orchestration* over choreography past 3 steps; keep internal modules *Deep* (deletion test; 2 callers before abstracting).
- **Cloud Egress & AI/LLM Gateways** -> Minimize cross-AZ/egress chatter, co-locate hot paths, and isolate LLM calls behind a gateway for token caps, fallbacks (`429`/`503`), and PII residency.
- **Legacy Refactor / Migration** -> Apply *Strangler Fig* pattern behind stable contracts and inspect `git log` hot spots before proposing abstractions.
