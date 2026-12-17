# PRD, Discovery & Feature Framing Guide

Use [assets/prd-template.md](../assets/prd-template.md) when framing a `Tier 1` feature or `Tier 2` product slice. Match depth to risk—skip SaaS checks below when a small task does not touch them.

## 1. Discovery & Framing Discipline

- **Problem Before Implementation**: Never prescribe UI components or DB tables before stating user pain, Opportunity Solution Tree link, and desired outcome. For greenfield `Tier 2` bets, test the riskiest assumption with the cheapest falsifiable experiment first (concierge test, prototype, or waitlist) alongside a clear Working Backwards user value claim.
- **Shape Up Appetite & Rabbit Holes**: Fix the appetite (e.g., 2-day slice vs. 2-week cycle), expose technical/edge rabbit holes early, cut scope instead of extending timelines, and state `>= 3` explicit **Non-Goals**.
- **SVPG Four Big Risks Gate**: Explicitly check **Value** (will users adopt it?), **Usability** (can they figure it out?), **Feasibility** (cost/time/stack bounds), and **Business Viability** (margins, compliance, abuse).

## 2. Conditional SaaS Edge Checks (Only When Touched)

- **RBAC & Multi-Tenant Permissions Matrix**: Define who can view, create, edit, delete, export, or bill across workspace roles (`Viewer` / `Member` / `Admin` / `Owner`) and cross-tenant boundaries.
- **Billing, Trial & Quota Lifecycles**: Clarify plan tier gating, mid-cycle upgrade/downgrade behavior, trial expiry lock vs. grace read-only access, dunning windows, and hard vs. soft seat/usage quota UX.
- **Data Lifecycle, Retention & GDPR Deletion**: Specify whether delete means soft-delete, hard-purge, or PII anonymization separate from immutable ledger/audit rows; clarify parent-child cascade rules, exports, and timezone/locale handling.
- **Safe Rollout & Existing-User Migration**: Specify feature flag / kill-switch needs, beta cohort vs. gradual rollout criteria, and onboarding/backfill impact for existing users.

## 3. Instrumentation, Guardrails & Role Handoffs

- **Events & Guardrail Counter-Metrics**: Specify key event names to track, 1 North Star / Activation signal, and concrete **Guardrail Metrics** (`5xx` error ceiling, API `p99`, support-ticket spike, immediate churn/downgrade, or unit cost) so teams never optimize conversion by breaking trust or margins.
- **Handoff Ready**: Pass observable Given/When/Then criteria (happy + empty/invalid/denied/partial-failure states) to `qa-engineer`, goal/state boundaries to `product-designer`, and NFR/scale/compliance questions to `software-architect`.
