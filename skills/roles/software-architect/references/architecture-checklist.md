# Software Architecture Review Checklist (C4, FMEA, TCO & Capacity)

Load when designing systems, external integrations, failure boundaries, or evaluating build-vs-buy trade-offs.

## 1. C4 Boundaries & Domain Ownership

- **C4 Levels 1–3**: Map System Context (actors + external systems), Containers (deployable apps/DBs/queues with explicit protocols), and logical Components only where helpful—skip persistent Level 4 class diagrams.
- **Single Source of Truth & CQS**: Each core table/invariant belongs to one module/service; separate command/write invariant enforcement from read-query projections (without jumping prematurely to full Event Sourcing); never let two services mutate the same tables directly.
- **Dependency Direction (Policy vs. Detail)**: Keep domain policy independent of transport/framework glue; separate public edge, app runtime, and private DB trust boundaries.

## 2. Measurable NFRs & Trade-Off Targets (ISO 25010 / Well-Architected)

State explicit measurable targets *before* choosing technologies or trade-offs (*Security vs. Latency*, *Reliability vs. Cost*, *Modularity vs. Network Hops*):
- **Latency & Throughput**: `p95` / `p99` response targets, expected vs. peak RPS, read/write ratio, bandwidth (`RPS × payload`).
- **Availability, RTO/RPO & Storage**: Uptime target, PITR backup/restore RTO/RPO targets, 1-year / 3-year data growth, retention/archival triggers, and DB `max_connections` / pool budget.

## 3. Eliminating Dual Writes & Cascading Failures (`FMEA`)

- **Dual-Write Elimination**: Never commit a DB transaction and then fire Kafka/Stripe/email/queue writes blindly outside it—use the **Transactional Outbox** pattern (write business row + outbox event in one ACID transaction) or explicit Saga compensation.
- **Event Ordering, Poison Pills & Saga Choice**:
  - Partition ordered streams by deterministic keys (`tenant_id`/`user_id`); prevent head-of-line queue stalls from **poison pills** via bounded max-retry counts -> Dead-Letter Queue (DLQ) + offset commit + alert.
  - Use **Saga Choreography** only for simple 2–3 step event fan-outs; prefer **Orchestration / Durable Execution** for multi-step financial or order workflows requiring clear state and compensation.
- **Anti-Amplification & Stampede Guards**:
  - **Retry Budgets**: Bound total retries (e.g., `<= 10%` extra outgoing traffic) with exponential backoff + jitter so retries never self-DDoS recovering downstreams.
  - **Singleflight & Cache Protection**: Coalesce duplicate concurrent hot-key misses (`singleflight`), jitter TTLs, or serve stale-while-revalidate.
  - **Bulkheads & Load Shedding**: Isolate worker/DB pools for critical vs. background traffic; return `429`/`503 Retry-After` under queue saturation before OOM kills the node.

### Required FMEA Table (For Type 1 / External Dependencies)

| Dependency / Path | Failure Mode | Blast Radius | Timeout / Breaker / Retry Budget | Graceful Fallback / Kill Switch |
| :--- | :--- | :--- | :--- | :--- |
| `<e.g., Payment / SMTP / Cache>` | `Timeout / 5xx / Partition` | `<Affected journeys>` | `<e.g., 3s timeout, breaker, 10% retry budget>` | `<Queue/outbox retry, cached read, feature flag disable>` |

## 4. Contract-First APIs, Cost & AI/LLM Gateways

- **Explicit Contracts**: Define request/response/error schemas (OpenAPI/Protobuf/RFC 7807 errors), cursor pagination, versioning, and `Idempotency-Key` rules before coding.
- **Build-vs-Buy TCO & Cloud Egress**: Compare *build + maintain + on-call + security patches + compliance* vs. *vendor cost + rate limits + lock-in exit path*. Watch hidden cross-AZ/egress costs (co-locate chatty services/DBs, cache locally, use private links, shield origins behind CDNs, set storage lifecycle rules).
- **AI / LLM Gateway Boundaries** *(when building AI features)*: Isolate model calls behind a gateway handling token budgets/rate limits, semantic/prompt caching, provider fallback on `429`/`503`/timeout, and regional PII data-residency routing.

## Intentionally Out of Scope (Corporate / Non-Code Tasks)

Do not invent TOGAF enterprise architecture boards, vendor procurement RFPs, legacy SOAP/ESB integration boilerplate, or multi-year portfolio governance decks.
