# IaC (Terraform/OpenTofu) & Kubernetes Guardrails

Load ONLY when the project contains Terraform/OpenTofu (`.tf`/`.tofu`) or Kubernetes/Helm manifests. Do NOT force these onto single-node Docker Compose apps.

## 1. Terraform / OpenTofu Production Safety

- **Remote Locked State**: Always configure an encrypted, versioned remote state backend with native state locking (never local `.tfstate` or git-committed state). Restrict production `apply` strictly to CI after PR review.
- **Protect Stateful Resources**: Isolate stateful layers (databases, VPCs, primary buckets) from stateless app deploys and attach `lifecycle { prevent_destroy = true }` on critical stateful resources so renames never silently drop data.
- **Plan-Before-Apply & Drift Detection**: Run `fmt`, `validate`, and saved binary plans (`plan -out=tfplan`) on PRs, inspect every `-/+ destroy and replace` diff carefully, apply only reviewed plans (`apply tfplan`), and schedule `plan -detailed-exitcode` jobs to surface console drift. Watch managed NAT gateway, cross-AZ, and egress costs.

## 2. Kubernetes Zero-Downtime Rollouts & Bounds

- **Eliminate LB Deregistration `502`s**: Because `SIGTERM` races cloud ALB/Ingress endpoint removal, pair `/readyz` shutdown flipping with a `lifecycle.preStop` sleep (`15s`–`20s` matching LB deregistration latency) and enforce `terminationGracePeriodSeconds > preStop_sleep + max_request_drain + buffer`.
- **Probe Discipline**: Set `livenessProbe` strictly to `/livez` (never hit DB/Redis), use `startupProbe` for slow initializers, and route traffic gating strictly through `readinessProbe` (`/readyz`).
- **Bounds & Resiliency**: Set explicit CPU requests and memory limits synced with container heap caps (`GOMEMLIMIT`/`--max-old-space-size`), PodDisruptionBudgets (`minAvailable`), and non-root/read-only `securityContext` (`allowPrivilegeEscalation: false`, `capabilities: { drop: ["ALL"] }`).
