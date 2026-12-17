# Infrastructure, Container, CI/CD & Edge Hardening Playbook

Load when writing Dockerfiles, Compose/deploy configs, CI/CD pipelines, or reverse-proxy rules. Run `python3 <skill-dir>/scripts/audit_infra.py <repo-root>` first for deterministic `file:line` checks on existing `Dockerfile*`, `.dockerignore`, and `.github/workflows`.

## 1. Docker & Container Runtime Hardening

- **`.dockerignore` & BuildKit Secrets**: Exclude `.git`, `.env`, `.env.*`, `uploads/`, `backups/`, `artifacts/`, `tmp/`, `node_modules/`, and local binaries. Never pass secrets via `ARG` or `ENV`; mount transient build secrets with `RUN --mount=type=secret,...` and inspect layers via `docker history`.
- **Minimal & Non-Root**: Multi-stage build into distroless/slim/Alpine runtime pinned by immutable tag/digest; create explicit non-root `USER 10001:10001`; strip shells/package tools from runtime stage where unneeded.
- **PID 1 Signal Propagation & Heap Bounds**: Never launch the app via `CMD ["sh", "-c", ...]` without `exec` or `/sbin/tini`—otherwise PID 1 swallows `SIGTERM` until `SIGKILL`, severing in-flight connections. Size runtime memory/GC flags (`GOMEMLIMIT`, Node `--max-old-space-size`, JVM `-XX:MaxRAMPercentage`) inside container memory limits, and avoid `--oom-kill-disable`.
- **Least Privilege Runtime**: Bind internal/DB ports to `127.0.0.1` behind the edge proxy; apply `--cap-drop=ALL`, `--security-opt=no-new-privileges:true`, `--read-only` root FS with explicit writable `tmpfs`/volumes, CPU/memory limits, and CI image/SBOM scans (`trivy`, `grype`).

## 2. CI/CD Supply Chain Hardening (GitHub Actions / CI)

- **Immutable Action Pinning**: Pin ALL GitHub Actions to 40-character full commit SHAs with `# vX.Y.Z` version comments (tracked by Dependabot/Renovate)—never rely solely on mutable `@vN` / `@main` tags.
- **Keyless OIDC & Least Privilege**: Authenticate cloud deploys via short-lived OIDC tokens (`permissions: id-token: write` scoped by repo/branch/environment) rather than long-lived static IAM keys; keep workflow `GITHUB_TOKEN` default `contents: read`.
- **Script Injection, `pull_request_target` & Race Guards**: Never inline `${{ github.event.* }}` PR titles/branches inside `run:` shell commands (bind via `env:`); never check out or execute untrusted PR code under `pull_request_target`; serialize deploys with `concurrency:` groups; require GitHub Environment reviewers for `production` secrets and scrub secrets from logs.

## 3. Reverse Proxy & Edge Alignment (Nginx / Caddy / Cloudflare)

- **TLS & Staged HSTS Rollout**: Enforce TLS 1.2/1.3, `X-Content-Type-Options: nosniff`, `X-Frame-Options: SAMEORIGIN`/`DENY`, and `CSP` uniformly at Ingress/LB. Roll out HSTS gradually (`max-age=300` -> `31536000`) once TLS + zero-downtime rollouts are verified before enabling `includeSubDomains`/`preload`.
- **Trusted Proxy Real-IP Alignment**: Strip/overwrite spoofable edge headers or chain with `$proxy_add_x_forwarded_for` / Caddy `trusted_proxies` matching the backend's exact trusted proxy CIDRs.
- **SSE / LLM Streaming & Abuse Guards**: Disable response buffering and compression traps on streaming endpoints (Nginx `proxy_buffering off` + app `X-Accel-Buffering: no` + `Cache-Control: no-cache, no-transform`; Caddy `flush_interval -1`) and raise read/send timeouts (`~300s`). Set global body caps, connect timeouts, edge rate limits, and JSON access logs.
