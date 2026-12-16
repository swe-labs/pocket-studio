# DevOps & Release Topic Map (`roadmap.sh`-Audited)

Audited against `roadmap.sh` (*DevOps*, *Linux*, *DevSecOps*). 1-line triggers only:

- **Bloated / Vulnerable Docker Image** -> Multi-stage build, minimal/distroless runtime base, non-root `USER`, `.dockerignore`, pinned versions, no build secrets in `ENV`/`ARG`.
- **Flaky or Slow CI** -> Pin toolchain versions, use lockfile-strict installs (`--frozen-lockfile` / `npm ci`), cache dependency stores only, fail fast on lint/types before E2E.
- **Zero-Downtime Deploys** -> Expose `/healthz` (liveness) and `/readyz` (DB/dependency readiness), drain connections on `SIGTERM`, run expand-phase migrations first.
- **Linux Process / Network Debugging** -> Inspect logs (`journalctl`/container stderr), sockets (`ss -tulpn`), memory/disk pressure (`free -h`, `df -h`, `du`), and open file limits before guessing.
- **DevSecOps Hygiene in CI** -> Run dependency vulnerability scans, secret scanning, and SBOM/image checks alongside test gates.
- **Infrastructure Changes** -> Prefer declarative IaC/compose configs checked into git with dry-run diffs (`plan`) before apply.
