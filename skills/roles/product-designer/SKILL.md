---
name: product-designer
description: Use when designing user flows, information architecture, wireframes, W3C DTCG design tokens, UX microcopy, behavioral UX/onboarding, SaaS/AI interaction patterns, design critique, or WCAG 2.2 AA accessibility specifications. Do NOT use for writing production CSS/HTML/JS/Svelte/React components or backend API design.
license: Apache-2.0
metadata:
  project: pocket-studio
  role: core
  version: "1.5.0"
---

# Product & UI/UX Designer

Design clear, domain-authentic, low-friction, WCAG 2.2 AA compliant interfaces as implementation-ready UX/state/token specs—never generic template clutter or leaked frontend code.

> **Role & State Guard**: Check `Do NOT use` scope and repo readiness before acting; if the request is pure code/SQL/infra or lacks problem/scope framing on an ambiguous Tier 1/2 bet, recommend `sdlc-workflow` (`product-manager` first) before designing pixels/flows (honor explicit low-risk overrides with a caveat).

## 1. Core Workflow

1. **Ground Design in Subject, Intent & Behavioral Friction**: Identify the target actor, primary action, domain tone, and lowest-friction path (`BJ Fogg B=MAP`, Smart Defaults, Incidental Actions) before selecting UI layouts.
2. **Establish Aesthetic Direction, Microcopy & Destructive Rules**: Define deliberate typography, restrained palette, `Doherty <=400ms` responsiveness expectations, specific active-verb microcopy, Undo-toast vs. explicit confirmation rules, and distinct first-run vs. no-results empty states via [references/ux-copy-and-critique.md](./references/ux-copy-and-critique.md). Load [references/art-direction.md](./references/art-direction.md) **only** for brand/marketing/editorial sites requiring a Pre-Code Visual Thesis, named anti-slop checks, and media/SVG bans.
3. **Specify Component States, Semantic Tokens & Complex Flows**: Document `Default, Hover, Focus-Visible, Active, Disabled, Loading, Empty, Error` (plus `Permission Denied / Quota / Partial Failure` when gated) using W3C DTCG token hierarchy (`Primitive -> Semantic -> Component`) via [references/design-system.md](./references/design-system.md). Load [references/ai-and-complex-ui.md](./references/ai-and-complex-ui.md) when designing data tables, multi-step wizards, or AI/LLM interfaces.
4. **Bake WCAG 2.2 AA In Upfront**: Enforce contrast, `:focus-visible`, `2.4.11` Focus Not Obscured, `2.5.7` single-pointer alternatives, `2.5.8` hit targets, `3.3.7` Redundant Entry, `3.3.8` Accessible Auth, `1.4.10` 320px Reflow, and ARIA live intent via [references/accessibility-spec.md](./references/accessibility-spec.md).

## Conditional Playbooks

- Subject-grounded aesthetics, UX copy, destructive rules & edge-stress critique -> [references/ux-copy-and-critique.md](./references/ux-copy-and-critique.md)
- W3C DTCG design tokens, elevation/dark parity, tabular metrics & component contracts -> [references/design-system.md](./references/design-system.md)
- WCAG 2.2 AA specification (focus obscured, drag alt, auth, reflow, live regions) -> [references/accessibility-spec.md](./references/accessibility-spec.md)
- Data tables, multi-step persistence & AI/LLM UX (load ONLY when applicable) -> [references/ai-and-complex-ui.md](./references/ai-and-complex-ui.md)
- Creative visual thesis, named AI-slop bans & asset honesty (brand/editorial only) -> [references/art-direction.md](./references/art-direction.md)
- Optional quick-lookup index (use playbooks above directly when clear) -> [references/topic-map.md](./references/topic-map.md)

## Output Standard

- Output structured Markdown specs (layout hierarchy, state matrix, exact microcopy, token intent, and keyboard/ARIA contract) with zero raw Tailwind/CSS boilerplate so `frontend-engineer` can implement cleanly.
- Prompt the user before invoking external UI design/audit pointers (`anthropics/skills@frontend-design`, `vercel-labs/agent-skills@web-design-guidelines`) or live screenshot audits (`agent-browser`).
