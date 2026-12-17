# Production SQL, Locking, Pooling & Zero-Downtime Migrations

Load when designing relational schemas, transactions, connection pools, high-concurrency queries, or live production migrations.

## 1. Zero-Downtime Expand-Contract Migrations

- **N-1 Expand -> Backfill -> Cutover -> Contract**: Add nullable/default targets or dual-write columns first so old `N-1` instances stay compatible during rolling deploys; switch readers/writers after deploy; drop old columns only in a follow-up release.
- **Defuse the Lock Queue Trap (`lock_timeout` + `statement_timeout`)**: An unguarded `ALTER TABLE` (`ACCESS EXCLUSIVE`) blocks behind a single slow `SELECT` and queues *all* subsequent `SELECT`/write traffic behind it. Wrap every DDL change in `SET LOCAL lock_timeout = '2s'–'5s'` + retry backoff on `lock_not_available` and a bounded `statement_timeout` (reset after session DDL).
- **Non-Blocking Indexes & Constraints (PostgreSQL)**:
  - Run `CREATE INDEX CONCURRENTLY` / `DROP INDEX CONCURRENTLY` **outside** transaction blocks (disable migration TX wrapper where needed); clean up `INVALID` indexes after any failed concurrent build before retrying.
  - Never run a bare `ADD CONSTRAINT ... FOREIGN KEY` or `CHECK` on a large live table (`SHARE ROW EXCLUSIVE` locks writes for a full scan). Follow the 3-step sequence: (1) `CREATE INDEX CONCURRENTLY` on referencing FK column(s) first (PostgreSQL does not auto-index FKs; missing FK indexes trigger sequential scans on parent `DELETE`/`UPDATE`), (2) `ADD CONSTRAINT ... NOT VALID`, (3) `VALIDATE CONSTRAINT ...` (non-blocking `SHARE UPDATE EXCLUSIVE`). Use the same `NOT VALID` -> `VALIDATE` pattern for deferred `NOT NULL` enforcement.
- **Chunked Backfills & MVCC `xmin` Horizon**: Backfill large tables via **keyset chunks** (`WHERE id > $last_id ORDER BY id LIMIT 1000`) across short committed transactions—never a single massive `UPDATE` that bloats dead tuples, stalls replicas, or freezes the `xmin` horizon for `VACUUM`. Enforce `idle_in_transaction_session_timeout`.
- Pair every forward migration with either a clean reversible `down` script or an explicit forward-fix note when drops are destructive.

## 2. Isolation Levels, Concurrency & Deadlock Prevention

- **Ban `READ COMMITTED` Read-Then-Write Updates**: Replace check-then-act sequences in app memory with single-statement atomic mutations (`UPDATE accounts SET balance = balance - $1 WHERE id = $2 AND balance >= $1 RETURNING balance`), optimistic `WHERE version = $expected`, or `SELECT ... FOR UPDATE`.
- **`REPEATABLE READ` / `SERIALIZABLE` Retries**: Any transaction running above `READ COMMITTED` MUST retry on `SQLSTATE 40001` (`serialization_failure`) from `BEGIN` with capped backoff + jitter.
- **Deterministic Lock Ordering (`40P01` Deadlock Fix)**: Whenever locking or updating multiple rows in one transaction (e.g., wallet transfers, batch reservations), sort entity IDs ascending (`ORDER BY id ASC`) before acquiring locks.
- **Queue Claiming**: Run `SELECT ... FOR UPDATE SKIP LOCKED` under **`READ COMMITTED`** (running `SKIP LOCKED` under `REPEATABLE READ`/`SERIALIZABLE` triggers `40001` collisions under worker contention).

## 3. Connection Pools, PgBouncer & Production Types

- **Pool Sizing Math**: Keep total open connections across all app instances near `(DB CPU cores * 2) + effective_spindle_count` (`0` on NVMe/SSD) or Little's Law (`RPS * hold_time`)—never size by app thread count. Place PgBouncer in front when horizontal pods outgrow that budget.
- **PgBouncer Transaction-Pooling Safety**: Never issue session-level `SET` (leaks tenant `search_path`/timeouts across pooled backends!), session `pg_advisory_lock()`, `LISTEN/NOTIFY`, or unmanaged `PREPARE` over transaction pooling. Use `SET LOCAL` inside `BEGIN...COMMIT`, transaction locks (`pg_advisory_xact_lock()`), PgBouncer `max_prepared_statements` (or driver disable-prepare), and route `CREATE INDEX CONCURRENTLY` migrations via a direct/session connection string.
- **Keys, Money, Time & Multi-Tenancy**:
  - Prefer monotonic `BIGINT` (`GENERATED ALWAYS AS IDENTITY`) or time-ordered **`UUIDv7`** primary keys over random `UUIDv4` to avoid B-tree page-split fragmentation and excess WAL.
  - Store money as integer minor units (`BIGINT`) or `NUMERIC` append-only ledger rows (never floats); store timestamps in `TIMESTAMPTZ` (UTC) + explicit user IANA timezone; enforce partial unique indexes on soft-deleted rows (`WHERE deleted_at IS NULL`).
  - For multi-tenant DBs, pair `SET LOCAL` RLS (`security_invoker = true` views, non-`BYPASSRLS` app role) with explicit `WHERE tenant_id = $x` query scoping; verify heavy queries with `EXPLAIN (ANALYZE, BUFFERS)` and replace deep `OFFSET` with keyset tuples `(created_at, id) < ($1, $2)`.
