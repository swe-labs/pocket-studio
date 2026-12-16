# Complexity Tiers (Anti-Over-Engineering Gate)

Use the lightest tier that prevents avoidable rework.

| Tier | Signals | Roles Invoked | Artifacts Written |
| :--- | :--- | :--- | :--- |
| **Tier 0: Quick** | Single bug, 1-file refactor, isolated query fix, doc typo, direct tech question | **1 role directly** (bypass `company-workflow`) | None |
| **Tier 1: Feature** | New multi-file feature, schema + API + UI change, auth/payment addition | **2–5 roles** (e.g., PM -> Architect -> Security -> Backend/Frontend -> QA) | `.pocket-studio/brief.md`, `.pocket-studio/plan.md`; promote spec to `docs/specs/` only if long-lived |
| **Tier 2: Greenfield / Major Refactor** | Brand-new app/service, core domain rewrite, multi-surface redesign | Full scoped SDLC subset (skip irrelevant specialists) | `.pocket-studio/*` scratch + durable `docs/specs/*.md` and `docs/adr/*.md` |

## Escalation Rule

Start at the lowest plausible tier. Upgrade from Tier 0 to Tier 1 only if inspection reveals cross-boundary risk (schema change, auth boundary, shared design tokens, or breaking API change).
