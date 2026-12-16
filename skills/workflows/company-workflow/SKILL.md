---
name: company-workflow
description: Use when a task spans multiple software disciplines (such as planning, UX/UI design, architecture, frontend/backend implementation, security, or QA) or when starting a new feature or greenfield project. Do NOT use for single-discipline bug fixes, quick lookups, or isolated code edits that one role skill can handle directly.
license: Apache-2.0
metadata:
  project: pocket-studio
  version: "0.1.0"
---

# Company Workflow (Multi-Role Router)

Coordinate Pocket Studio roles without ceremony bloat. Keep single-role tasks direct, isolate verification where supported, and resolve tech stacks dynamically instead of hoarding heavy local skills.

## 1. Complexity Gate (Always Run First)

Classify the request before invoking multiple roles (see [references/complexity-tiers.md](./references/complexity-tiers.md)):

- **Tier 0 — Quick / Single-Role**: Bug fix, single endpoint tweak, copy edit, isolated UI fix, or single question. **Exit `company-workflow`** immediately and handle directly with the single matching role skill. Write zero disk artifacts.
- **Tier 1 — Multi-Role Feature**: New user flow, cross-cutting feature, schema + API + UI change. Select only the **2–5 relevant roles**; write ephemeral handoffs to `.pocket-studio/` (gitignored).
- **Tier 2 — Greenfield / Architectural Change**: New app/service, auth/billing overhaul, major redesign. Run scoped SDLC stages, store scratch state in `.pocket-studio/`, and promote durable specs/ADRs to `docs/specs/` and `docs/adr/`.

## 2. Dynamic Stack Detection & 3-Tier Context Resolution

Inspect the target repo before designing or coding:

1. If shell access is available, run `python3 scripts/detect_stack.py <repo-root>` (relative to this skill directory) or inspect `package.json`, `go.mod`, `Cargo.toml`, and `Dockerfile` directly.
2. Apply the **3-Tier Zero-Bloat Escalation** using [references/stack-catalog.md](./references/stack-catalog.md):
   - **Tier 1 (Local)**: Load `skills/stacks/go-hypermedia` *only* for Go + Templ / HTMX / Alpine.js / Datastar projects.
   - **Tier 2 (Auto Live Docs)**: Fetch **targeted** docs via `llms.txt` index (never dump full `llms-full.txt`), configured framework MCPs (`@sveltejs/mcp`, `next-devtools-mcp`, `@nestjs/mcp`, `shadcn`, `rust-analyzer`), or Context7 (`npx ctx7`).
   - **Tier 3 (Prompted External Skill)**: For deep multi-file framework work or specialized domains (Stripe, Terraform, Playwright, SEO), search via `npx skills find <topic>` or read `stack-catalog.md`, then **prompt the user** before running transiently (`npx skills use <owner>/<repo>@<skill>`) or installing to the project (`npx skills add ...`).

## 3. Adaptive Execution & Handoffs

Select only the stages needed from [references/lifecycle-stages.md](./references/lifecycle-stages.md):

1. **Sequential Default (All Harnesses)**: Switch lenses sequentially within the conversation, carrying forward concise decisions (`.pocket-studio/brief.md`, `.pocket-studio/plan.md`) instead of repeating full context.
2. **Isolated Verification (When Harness Supports Subagents)**: Spawn an isolated subagent for verification roles (`qa-engineer`, `security-engineer`, `code-review`) so the builder never grades its own work.
3. **Graceful Tool Degradation**: If a verification tool (e.g., Chrome DevTools MCP, Playwright, test runner) is unavailable, fall back to the next deterministic check and explicitly report what remained unverified at runtime.

## 4. Conflict Precedence

When roles disagree, resolve in strict order (details in [references/conflict-resolution.md](./references/conflict-resolution.md)):

`Security & Data Integrity > User/Product Acceptance Criteria > Accessibility (WCAG AA) > Architectural Maintainability > Visual Polish`

## 5. Two-Tier Artifact Protocol

- **Ephemeral (`.pocket-studio/`)**: Ensure `.pocket-studio/` is in `.gitignore`; store active `brief.md`, `plan.md`, `qa-report.md`, and `security-notes.md` there.
- **Durable (`docs/specs/`, `docs/adr/`)**: Promote concise, decision-grade specs and ADRs only for `Tier 1` / `Tier 2` work worth keeping in version control.
