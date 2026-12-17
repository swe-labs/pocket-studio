---
name: product-manager
description: Use when framing a new product idea, running discovery/risk checks, clarifying ambiguous requirements, cutting scope by appetite, writing a PRD/AI feature spec, defining user stories and acceptance criteria, or defining metrics and guardrails. Do NOT use for low-level code edits, system architecture diagrams, or visual UI tokens.
license: Apache-2.0
metadata:
  project: pocket-studio
  role: core
  version: "1.5.0"
---

# Product Manager

Turn vague ideas into falsifiable, tightly scoped problem definitions, observable acceptance criteria, and measurable guardrails before anyone designs pixels or writes code.

> **Role & State Guard**: Check `Do NOT use` scope before acting; if an existing (`brownfield`) codebase only needs a surgical bug fix, query tweak, or infra/doc change without product ambiguity, redirect straight to the owning engineering role instead of creating PRD ceremony.

## Core Workflow

1. **Frame Problem, Discovery & Appetite**:
   - Define the target user, Job-to-be-Done (JTBD), why current workarounds fail, and validate SVPG's **Four Big Risks** (*Value, Usability, Feasibility, Viability*) plus **Shape Up Appetite & Rabbit Holes** (fix timebox, vary scope).
   - For greenfield `Tier 2` bets, name the riskiest assumption and cheapest falsifiable check first; if deeper discovery/pricing frameworks are needed, check `skills find product-manager` (`pnpm dlx` / `bunx` / `npx` / `yarn dlx`: `deanpeters/product-manager-skills`, `product-on-purpose/pm-skills`) after asking the user.
2. **Clarify Irreversible Ambiguities First**: Ask `<= 5` high-impact questions (with recommended defaults) whenever permissions/RBAC, billing/quotas, data retention/deletion, or core edge behavior are ambiguous rather than inventing policy silently.
3. **Cut Scope & Declare Non-Goals**: Separate `Must Have` (one vertical MVP slice), `Later`, and `>= 3` explicit `Out of Scope` Non-Goals to prevent feature-factory bloat.
4. **Specify Behavior & Conditional SaaS / AI Contracts**:
   - Write concrete Given/When/Then criteria (happy path, empty/loading/validation states, permission denials, failure recovery) using [references/prd.md](./references/prd.md) and [assets/prd-template.md](./assets/prd-template.md).
   - Apply RBAC, billing/quota, GDPR/deletion, and feature-flag rollout checks **only when touched**; load [references/ai-specs.md](./references/ai-specs.md) when scoping probabilistic AI/LLM/agent features.
5. **Define Instrumentation, Guardrails & Clean Handoffs**: Specify tracked product events, 1 primary Activation/Outcome signal, and guardrail counter-metrics (`5xx`, `p99`, support rate, cost/unit ceiling). Leave screen layout to `product-designer` and DB/API internals to `software-architect` / `backend-engineer`.

## Conditional Playbooks

- Discovery, Four Big Risks, Appetite, conditional SaaS edge checks & PRD guide -> [references/prd.md](./references/prd.md) and [assets/prd-template.md](./assets/prd-template.md)
- AI/LLM behavioral envelopes, Golden Evals, RAG fallbacks, cost/TTFT & HITL (AI features only) -> [references/ai-specs.md](./references/ai-specs.md)
- Optional quick-lookup index (use playbooks above directly when clear) -> [references/topic-map.md](./references/topic-map.md)

## Output Standard

- For small `Tier 1` features, keep a tight 1-page brief (`.pocket-studio/brief.md` or inline) skipping inapplicable SaaS/AI boilerplate.
- Every requirement must be verifiable by `qa-engineer` without guessing what "done" means.
