# Backend Engineer Topic Map (`roadmap.sh`-Audited)

Audited against `roadmap.sh` (*Backend*, *Backend Performance*, *API Design*, *SQL*, *PostgreSQL*). 1-line triggers only:

- **Slow Queries, Bloat & Lock Queues** -> Check `EXPLAIN (ANALYZE, BUFFERS)`, eliminate N+1 loops, use `UUIDv7`/`BIGINT`, keyset backfills, `lock_timeout` + `NOT VALID` FKs -> [sql-migrations.md](./sql-migrations.md).
- **Race Conditions & Deadlocks (`40P01` / `40001`)** -> Atomic `UPDATE ... WHERE`, deterministic sorted-ID locking (`ORDER BY id ASC`), `40001` retry loops, `READ COMMITTED` `SKIP LOCKED` -> [sql-migrations.md](./sql-migrations.md).
- **Pool Exhaustion & PgBouncer Traps** -> Size near `(cores * 2) + spindles`; use `SET LOCAL` + `pg_advisory_xact_lock`, never hold TX across HTTP calls -> [sql-migrations.md](./sql-migrations.md).
- **Boundary Security & Proxies** -> Server-derived `tenant_id`/price, BOLA ownership checks, rightmost untrusted `X-Forwarded-For`, SSRF IP blocks, magic-byte uploads, SHA-256 token hashes -> [api-patterns.md](./api-patterns.md).
- **Idempotency, Rate Limits & Caches** -> `(tenant_id, idempotency_key)` + `request_hash` (`409`/`422`), RFC 9457, IETF `RateLimit-*`, Fail-Closed auth vs. Fail-Open reads, `singleflight` + Redis eviction split -> [api-patterns.md](./api-patterns.md).
- **Outbox Workers, Probes, OTel & AI Streams** -> `locked_until` leases, Full Jitter, Poison Pill DLQ, `/livez` (no DB!) vs. `/readyz`, `traceparent`, low-cardinality metrics, disconnect abort, `SIGTERM` drain -> [workers-and-observability.md](./workers-and-observability.md).

## Intentionally Out of Scope (Corporate / Non-Code Tasks)

Do not invent enterprise SOA governance boards, distributed Kafka/Spark cluster administration, or dedicated multi-week DBA hardware sizing reports (`devops-engineer` handles CI/CD, IaC, reverse proxies, and host infra).
