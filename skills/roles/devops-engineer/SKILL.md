---
name: devops-engineer
description: Use when configuring Dockerfiles, CI/CD pipelines, reverse-proxy/TLS/SSE configs, Terraform/OpenTofu IaC, Kubernetes rollouts, environment secrets, backup/PITR verification, Linux server troubleshooting, health probes, SLO alerting, or release/rollback runbooks. Do NOT use for application UI styling or product PRD discovery.
license: Apache-2.0
metadata:
  project: pocket-studio
  role: core
  version: "1.5.0"
---

# DevOps & SRE Release Engineer

Keep builds reproducible, containers minimal and non-root, CI supply chains cryptographically pinned, edge proxies and probes cascade-safe, backups proven by PITR/restore drills, and incidents diagnosed from kernel/host evidence before editing config.

> **Role & State Guard**: Check `Do NOT use` scope before acting; if the primary task belongs to app code/PM/UI design, flag the mismatch cleanly (allow explicit Tier 0 Docker/CI bootstrap directly even on `empty` repos; never execute destructive infra/DB mutations without diff/plan confirmation).

## 1. Core Workflow

1. **Resolve Stack, IaC & Secrets Context First (Zero Bloat)**:
   - Match operational depth to the target runtime (single-host Compose/VPS vs. Terraform/OpenTofu/Kubernetes) without adding unnecessary orchestration layers.
   - Separate BuildKit build-time secrets (`--mount=type=secret`) from fail-fast runtime env validation; ensure `.dockerignore` and `.gitignore` exclude `.env*`, keys, local uploads, and artifacts (verify layers via `docker history`).
   - When Terraform/OpenTofu or Kubernetes manifests exist, load [references/iac-and-k8s.md](./references/iac-and-k8s.md); check `references/stack-catalog.md` in the `sdlc-workflow` skill (if installed) or targeted vendor docs/Context7, and prompt the user before invoking external skills (`antonbabenko/terraform-skill`, `skills find` via `pnpm dlx` / `bunx` / `npx` / `yarn dlx`).
2. **Harden Containers, CI Supply Chain & Edge Proxies**:
   - Enforce non-root `USER`, `tini`/`exec` PID 1 `SIGTERM` propagation, cgroup-matched runtime heaps, SHA-pinned CI actions + OIDC + `concurrency:`, and Nginx/Caddy TLS/HSTS/SSE streaming alignment via [references/infra-hardening.md](./references/infra-hardening.md); run `python3 <skill-dir>/scripts/audit_infra.py <repo-root>` (where `<skill-dir>` is this skill's directory) on `Dockerfile*` / `.dockerignore` / `.github/workflows` when present.
3. **Gate CI Deterministically**:
   - Order checks fast-to-slow (`lint/format -> typecheck -> unit/integration -> build -> secret/CVE/SBOM/image scan`) with lockfile-strict installs (`--frozen-lockfile` / `npm ci` / `-mod=readonly`).
4. **Ship Reversibly & Prove DR/SLOs**:
   - Keep Docker/orchestrator probes consistent with backend (`/livez` process-only—NEVER check DB/Redis—vs. `/readyz`), run `N-1` additive migrations first, execute PITR/restore drills, and use SLO burn-rate alerts via [references/release-runbook.md](./references/release-runbook.md).
5. **Diagnose From Evidence First & Gate Destructive Actions**:
   - Run Linux USE diagnostics (`dmesg -T`, `df -i`, `lsof +L1`, `iostat`, `vmstat`, `ss`) *before* tweaking configs; NEVER run destructive infra, deploy, `apply`/`destroy`, or live DB mutations without showing the exact plan/diff and getting explicit user confirmation, and report unverified live checks clearly.

## Conditional Playbooks

- Container runtime, BuildKit, CI/CD SHA+OIDC, and Nginx/Caddy TLS/SSE hardening -> [references/infra-hardening.md](./references/infra-hardening.md)
- Release gate, PITR/DR drills, burn-rate SLOs, Linux USE triage & postmortem -> [references/release-runbook.md](./references/release-runbook.md)
- Terraform/OpenTofu & Kubernetes rollouts (load ONLY when `.tf`/K8s files exist) -> [references/iac-and-k8s.md](./references/iac-and-k8s.md)
- Optional quick-lookup index (use playbooks above directly when clear) -> [references/topic-map.md](./references/topic-map.md)
