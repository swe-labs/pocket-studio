# Software Architect Topic Map (`roadmap.sh`-Audited)

Audited against `roadmap.sh` (*Software Architect*, *System Design*, *Design Architecture*). 1-line diagnostic triggers only:

- **App Structure / Coupling Sprawl** -> Use *Modular Monolith* with explicit domain boundaries and inward dependency rules before splitting services.
- **Database Schema & Integrity** -> Enforce invariants in the schema (`NOT NULL`, `UNIQUE`, foreign keys, check constraints), design additive/expand-contract migrations.
- **High-Read Bottlenecks** -> Fix N+1 queries and missing composite/partial indexes *before* introducing Redis/caching; define cache invalidation & TTL upfront.
- **External Webhooks / Payments / Long Tasks** -> Require *Idempotency Keys*, outbox/background queue boundaries, bounded retries with exponential backoff, and dead-letter visibility.
- **API Evolution** -> Define explicit schemas, pagination (cursor for feeds, offset only for small admin tables), consistent error shapes, and backwards-compatible deprecation.
- **Legacy Refactor / Migration** -> Apply *Strangler Fig* pattern behind stable interfaces rather than big-bang rewrites.
- **Multi-Tenancy & Auth Boundaries** -> Enforce tenant scoping at data-access boundaries (query filters or Postgres RLS) so callers cannot bypass isolation.
- **Observability Readiness** -> Require structured logs with correlation/request IDs, latency/error RED metrics, and health/readiness probes.
