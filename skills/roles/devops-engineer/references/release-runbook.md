# Release, PITR Backups, SRE Alerting & Incident Runbook

Load when planning releases, verifying backups/DR, diagnosing Linux/container outages, or configuring alerts and rollbacks.

## 1. Pre-Release & Drain Gate

1. Confirm all fast-to-slow CI tests, lockfile builds, and secret/CVE/image checks pass on the exact release commit.
2. Verify required env vars match startup validation before shifting traffic.
3. Run additive `N-1` Expand DB migrations *before* deploying code readers/writers; ensure LB deregistration delay + drain windows exceed max active request duration.

## 2. Backups, PITR & Verified DR Drills

- **Offsite + Immutable**: Automate offsite backups/snapshots in an isolated account/bucket with WORM/Object Lock where available. For PostgreSQL, combine base backups (`pg_basebackup` or consistent snapshots) with continuous WAL archiving for Point-in-Time Recovery (PITR).
- **Restore Drills (Measure Real RTO/RPO)**: Never treat a dump exit code as proof. Run repeatable restore verification scripts (`mktemp` scratch dirs, checksums, isolated staging WAL replay, row/schema sanity checks) and record actual **RTO** and **RPO**.

## 3. Probes, Burn-Rate Alerting & Linux USE Diagnostics

- **Cascade-Safe Probe Alignment**: Point Docker `HEALTHCHECK` and orchestrator liveness to **`/livez`** (process responsiveness ONLY—never DB/Redis!) and traffic readiness to **`/readyz`** so brief DB slowdowns don't trigger pod restart loops.
- **Symptom & Burn-Rate SLO Alerting**: Alert on multi-window error-budget burn rate (`5xx` error ratio, readiness/latency SLO breaches over coupled short+long windows like `5m`/`1h` page vs. `24h` ticket), not raw CPU spikes.
- **Linux USE Method Triage (Evidence First)**: Inspect Utilization/Saturation/Errors before changing config:
  - `uptime` & `vmstat 1` (load vs. CPU cores, run queue `r`/`b`), `free -m` (`MemAvailable`), `dmesg -T | tail` (OOMKiller/kernel errors)
  - `df -h`, **`df -i`** (inode exhaustion), `du -sh`, **`lsof +L1`** (deleted files still held open holding 100% disk!), `iostat -xz 1` (`await`/`%util`)
  - `ss -tulpn` / `ss -s` / `ulimit -n` (ports, socket states, FD exhaustion), `journalctl`, and `dig`/`resolvectl` (DNS)

## 4. Smoke, Rollback & Blameless Postmortem

- **First 5 min**: Verify `/readyz` returns `200`, zero `5xx`/burn-rate surge, and core auth/read flows work.
- **Rollback Trigger**: On error spikes, failed readiness, or p99 regression, revert the app artifact first while leaving additive DB columns intact.
- **Postmortem (4 Lines)**: **Impact & Duration** / **Root Trigger** / **Fix & Detection Gap** / **Concrete Prevention Guardrail**.
