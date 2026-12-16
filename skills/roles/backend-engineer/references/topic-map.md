# Backend Engineer Topic Map (`roadmap.sh`-Audited)

Audited against `roadmap.sh` (*Backend*, *Backend Performance*, *SQL*, *PostgreSQL*). 1-line triggers only:

- **Slow Queries / High DB CPU** -> Check `EXPLAIN (ANALYZE, BUFFERS)`, eliminate N+1 loops, add selective composite/partial indexes, avoid `SELECT *` on wide rows.
- **Race Conditions / Double Spends / Duplicate Webhooks** -> Use DB unique constraints, atomic `UPDATE ... WHERE` checks, `SELECT ... FOR UPDATE`, or explicit idempotency keys.
- **Connection Exhaustion** -> Configure bounded pool limits, statement/idle timeouts, and transaction scoping (never hold DB transactions across external HTTP calls).
- **Large List Endpoints** -> Enforce bounded page sizes and keyset/cursor pagination for growing feeds; return explicit sort defaults.
- **Auth & Sessions** -> Prefer HTTP-only `SameSite` cookies or short-lived signed tokens; hash secrets/passwords with modern KDFs (Argon2id/bcrypt) and enforce constant-time token comparison.
- **Outbound Integrations / Background Jobs** -> Bound timeouts, retry only transient failures with jittered backoff, and preserve dead-letter context for inspection.
- **Structured Observability** -> Log correlation/request IDs and outcome latency at boundaries without logging credentials, tokens, or PII.
