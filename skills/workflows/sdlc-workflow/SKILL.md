---
name: sdlc-workflow
description: Use when a task spans multiple software disciplines (such as planning, UX/UI design, architecture, frontend/backend implementation, security, or QA), when entering an empty/unfamiliar repo without knowing role order, or when starting a new feature or greenfield project. Do NOT use for single-discipline bug fixes, quick lookups, or isolated code edits that one role skill can handle directly.
license: Apache-2.0
metadata:
  project: pocket-studio
  version: "1.5.0"
---

# SDLC Workflow (Multi-Role Router)

Route work by **project lifecycle state + change complexity** rather than guessing roles randomly. Keep single-role tasks direct, run discovery/contracts linearly before coding, parallelize cleanly only behind frozen interfaces, and isolate verification.

## 1. Project-State, Stack & Complexity Intake (Always Run First)

Inspect the repo before planning or picking roles:

1. If shell access exists, run `python3 <skill-dir>/scripts/detect_stack.py <repo-root>` (where `<skill-dir>` is this skill's directory) or inspect root files directly to classify BOTH **Project State** (`empty` / `scaffolded` / `brownfield`) and **Complexity** ([references/complexity-tiers.md](./references/complexity-tiers.md)):
   - **Tier 0 — Quick / Single-Role**: Bug fix, isolated query/UI tweak, doc edit, or PR review in a known context. **Exit `sdlc-workflow`** and execute with the single owning role. Write zero disk artifacts.
   - **Tier 1 — Multi-Role Feature**: Cross-boundary change (schema + API + UI + tests). Select only the **2–5 needed roles**; store scratch handoffs in `.pocket-studio/` (gitignored).
   - **Tier 2 — Greenfield / Architectural Change**: New app/service on an `empty`/`scaffolded` directory or major rewrite. Follow full scoped SDLC stages; promote durable specs/ADRs to `docs/specs/` and `docs/adr/`.
2. Consult [references/routing-and-execution.md](./references/routing-and-execution.md) for the **Empty vs. Scaffolded vs. Brownfield Hierarchy**, **Quick Role Picker**, and **Wrong-Role / Override Protocol**.

## 2. 3-Tier Zero-Bloat Stack & Playbook Resolution

Using `detect_stack.py` and [references/stack-catalog.md](./references/stack-catalog.md):

- **Tier 1 (Local)**: Load the `go-hypermedia` skill *only* for Go + Templ / HTMX / Alpine.js / Datastar repos. Load surface-conditional role playbooks (`ai-*`, `iac-and-k8s`, `performance-and-ssr`, `workers-and-observability`, `api-and-ai-docs`) *only* when triggered by the actual task/repo.
- **Tier 2 (Auto Live Docs)**: Fetch **targeted** sections via `llms.txt` index (never dump full `llms-full.txt`), framework MCPs (`@sveltejs/mcp`, `next-devtools-mcp`, `@nestjs/mcp`, `shadcn`, `rust-analyzer`), or Context7 (`ctx7` via `pnpm dlx` / `bunx` / `npx` / `yarn dlx` matching `package_manager`).
- **Tier 3 (Prompted External Skill)**: Search via `skills find <topic>` (`pnpm dlx` / `bunx` / `npx` / `yarn dlx` matching `package_manager`) or `stack-catalog.md`, then **prompt the user** before running transiently (`skills use`) or installing (`skills add`).

## 3. Linear Gates, Parallel Lanes & Conflict Precedence

Select only relevant stages from [references/lifecycle-stages.md](./references/lifecycle-stages.md):

1. **Serial Discovery -> Contract-Locked Parallelism**: Freeze scope (`.pocket-studio/brief.md`) and API/UI/schema contracts (`.pocket-studio/plan.md` via [assets/plan-template.md](./assets/plan-template.md)) serially *before* concurrent `backend-engineer`/`frontend-engineer`/`devops-engineer` build lanes (keep `go-hypermedia` sequential/feature-sliced). Fall back to topological serial execution when no subagents exist.
2. **Isolated Parallel Verification**: When subagents exist, run `qa-engineer`, `security-engineer`, and `code-review` concurrently in fresh isolated contexts; fall back cleanly and disclose unverified checks explicitly.
3. **Conflict Precedence** ([references/conflict-resolution.md](./references/conflict-resolution.md)):
   `Security & Data Integrity > User/Product Acceptance Criteria > Accessibility (WCAG 2.2 AA) > Architectural Maintainability > Visual Polish`
4. **Two-Tier Artifacts**: Keep active scratch files (`brief.md`, `plan.md`, `handoff.md` via [assets/handoff-template.md](./assets/handoff-template.md), `qa-report.md`, `security-notes.md`) inside gitignored `.pocket-studio/`; promote durable `Tier 1/2` specs/ADRs to `docs/specs/` and `docs/adr/`.
