# Complexity Tiers & Project-State Entry Gate

Use the lightest tier that prevents avoidable rework, calibrated to whether the codebase already exists.

| Tier | Signals | Roles Invoked | Artifacts Written |
| :--- | :--- | :--- | :--- |
| **Tier 0: Quick** | Single bug, 1-file refactor, isolated query fix, doc update, single-tool bootstrap (even in empty dir) | **1 owning role directly** (bypass `sdlc-workflow`) | None |
| **Tier 1: Feature** | Multi-file feature across schema/API/UI in a `brownfield` or `scaffolded` repo | **2–5 roles** (e.g., PM delta -> Architect/Designer only if touched -> Dev -> Isolated Verification) | `.pocket-studio/brief.md`, `.pocket-studio/plan.md`; promote spec only if long-lived |
| **Tier 2: Greenfield / Rewrite** | Brand-new app/service in `empty`/`scaffolded` repo, auth/billing overhaul, major redesign | Full scoped SDLC DAG (skip irrelevant specialists) | `.pocket-studio/*` scratch + durable `docs/specs/*.md` and `docs/adr/*.md` |

## Escalation & Brownfield Rules

- Start at the lowest plausible tier. Upgrade Tier 0 -> Tier 1 if inspection reveals cross-boundary risk (schema/migration, auth/RLS boundary, shared tokens, or breaking API change).
- On `empty` or `scaffolded` repos with ambiguous multi-file builds, never skip straight to coding—run a fast `product-manager` -> `software-architect` catch-up first. On `brownfield` repos, inspect existing patterns/tests before choosing roles.
