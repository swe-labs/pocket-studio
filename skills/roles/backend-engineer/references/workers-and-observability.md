# Background Workers, Health Probes, Observability & Shutdown

Load when implementing outbox relays, async job queues, outbound HTTP/LLM calls, health checks, telemetry, or shutdown hooks.

## 1. Transactional Outbox, Worker Leases & Poison Pill DLQs

- **Eliminate Dual Writes**: Never publish broker messages, enqueue async emails, or fire outbound webhooks alongside an uncommitted DB transition. Write business mutations and an `outbox` row atomically inside the same DB transaction.
- **Visibility Leases & Crash Recovery**: Workers claim batches using a bounded lease (`locked_until`) and `READ COMMITTED` `SELECT ... FOR UPDATE SKIP LOCKED`:
  - Claim rows where `(status = 'pending' OR (status = 'processing' AND locked_until < NOW())) AND next_run_at <= NOW()`.
  - If a worker crashes mid-flight, expired `locked_until` visibility leases automatically return orphaned work for **at-least-once** retry; keep consumers idempotent.
- **Full Jitter Backoff & Poison Pill Quarantine**:
  - Retry transient `429`/`5xx`/network failures with capped exponential backoff + **Full Jitter** (`random(0, min(max_backoff, base * 2^attempt))`), honoring `Retry-After` headers when supplied.
  - Increment `attempt_count` on every lease failure/timeout; once `attempt_count >= max_attempts` or on non-retryable `4xx`/malformed-schema crashes (**Poison Pills**), move the row to **`dead_letter`** with failure context and alert instead of head-of-line blocking healthy jobs.

## 2. Outbound Timeouts, Cancellation & AI/LLM Endpoints

- **Pool & Time-Bound Everything**: Reuse pooled outbound HTTP/gRPC clients (never create clients per request and never hold DB locks across outbound calls) with explicit connect, TLS, response-header, and total timeouts.
- **Propagate Client Disconnect Cancellation**: Pass `r.Context()` / `AbortSignal` / asyncio cancellation checks straight into DB queries and upstream HTTP calls so dropped clients immediately abort expensive work.
- **Streaming & AI/LLM Endpoints**: Propagate SSE/WebSocket client aborts immediately to stop upstream token burn; enforce per-tenant token/spend/concurrency budgets *before* upstream dispatch; validate structured model/tool outputs strictly against schemas before triggering writes.

## 3. Probes, Observability & Graceful `SIGTERM` Drain

- **Separate `/livez` from `/readyz` (Zero Cascade Restarts)**:
  - **`/livez` (Liveness)**: Shallow internal responsiveness check ONLY. **NEVER query Postgres, Redis, or upstream APIs in `/livez`**—a brief DB hiccup fails `/livez` across all replicas, triggering a simultaneous Kubernetes restart storm.
  - **`/readyz` (Readiness)**: Check critical hard dependencies (primary DB) with strict short timeouts (`1s–2s`) and short-TTL result caching (`~5s`) to prevent probe self-DDoS; degrade non-critical dependencies cleanly instead of pulling healthy traffic.
- **`SIGTERM` Drain Order**: Intercept `SIGTERM` -> immediately flip `/readyz` to `503` -> stop accepting new connections while draining in-flight requests within a bounded grace window -> halt queue consumers cleanly after active jobs release/finish -> close DB/Redis pools.
- **Tracing, Structured Logs & Metric Cardinality**:
  - Propagate W3C `traceparent` across HTTP headers and outbox/queue metadata.
  - Emit structured JSON logs (`trace_id`, `request_id`, `route_template`, `status`, `duration_ms`) with secrets, `Authorization`/`Cookie` headers, and PII redacted.
  - **Enforce Low-Cardinality Metrics**: NEVER place `user_id`, `tenant_id`, `request_id`, error messages, or unmasked paths (`/users/123`) in Prometheus/OTel metric labels—use templated routes (`/users/{id}`), and reserve high-cardinality IDs for traces and logs.
