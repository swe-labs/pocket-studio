# DevOps & SRE Topic Map (`roadmap.sh`, OWASP & SRE-Audited)

Audited against `roadmap.sh` (*DevOps*, *Linux*, *DevSecOps*), OWASP Docker/CI security, and Google SRE. 1-line triggers only:

- **Bloated / Leaky / OOMKilled Containers** -> `.dockerignore`, BuildKit `--mount=type=secret`, non-root, `tini`/`exec` PID 1 `SIGTERM`, `GOMEMLIMIT`/heap caps, `--cap-drop=ALL` -> [infra-hardening.md](./infra-hardening.md).
- **CI Supply Chain & Deploy Races** -> 40-char SHA pinning (`# vX.Y.Z`), OIDC `id-token`, `env:`-bound PR inputs, zero untrusted `pull_request_target`, `concurrency:`, `audit_infra.py`, Trivy/SBOM -> [infra-hardening.md](./infra-hardening.md).
- **Reverse Proxy, Spoofed IPs & Broken SSE** -> TLS 1.3, staged HSTS ramp, edge `X-Forwarded-*` CIDRs, Nginx `proxy_buffering off` / Caddy `flush_interval -1` + `no-transform` -> [infra-hardening.md](./infra-hardening.md).
- **Backups, DR & Burn-Rate Alerting** -> Offsite WORM + Postgres WAL PITR tested via `mktemp` restore drills; page on multi-window SLO burn rate -> [release-runbook.md](./release-runbook.md).
- **Linux / Runtime Incident** -> USE evidence first (`dmesg -T`, `vmstat 1`, `iostat -xz`, `df -i` inodes, `lsof +L1` open deleted files, `ss -s`/`ulimit -n`, `journalctl`) -> [release-runbook.md](./release-runbook.md).
- **Terraform / Kubernetes Clouds** -> Locked remote state, `prevent_destroy`, `plan -out`, K8s `preStop` > LB drain + `terminationGracePeriodSeconds`, `/livez` vs. `/readyz` -> [iac-and-k8s.md](./iac-and-k8s.md).

## Intentionally Out of Scope (Corporate / Non-Code Tasks)

Do not invent multi-team Kubernetes platform governance committees, enterprise FinOps billing reviews, or manual datacenter hardware logistics.
