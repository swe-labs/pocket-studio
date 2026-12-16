# Safe SQL & Migration Guidelines

## Expand-Contract (Zero-Downtime) Rule

1. **Additive First**: Add new nullable columns or default-populated columns before updating application writers.
2. **Backfill in Batches**: Backfill existing rows in bounded chunks rather than a single giant `UPDATE` lock.
3. **Drop Last**: Remove deprecated columns/tables only in a follow-up deploy after old code is no longer reading or writing them.

## Production Safety Checks

- Always inspect lock impact (`ALTER TABLE` rewrites, non-concurrent index creation in PostgreSQL—use `CREATE INDEX CONCURRENTLY` where supported outside transaction blocks).
- Pair every forward migration with either a clean reversible `down` step or an explicit forward-fix note when destructive drops exist.
- Enforce invariants in the database (`NOT NULL`, `FOREIGN KEY`, `UNIQUE`, `CHECK`) instead of relying purely on application memory.
