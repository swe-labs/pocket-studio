---
name: code-review
description: Use when reviewing pull requests, inspecting git diffs, auditing recent code changes before merge, or running a multi-lens verification pass across correctness, security, architecture, tests, and accessibility. Do NOT use for greenfield product discovery or writing PRDs from scratch.
license: Apache-2.0
metadata:
  project: pocket-studio
  category: workflow
  version: "1.4.0"
---

# Code Review (Cross-Role Verification Lens)

Approve changes that measurably improve net code health while catching correctness bugs, security regressions, fragile migrations, concurrency traps, missing tests, and accessibility flaws before merge—deferring style formatting to automated linters and never truncating real findings.

> **Scope & State Guard**: If no code/diff exists yet (`empty` repo) or the user wants feature implementation rather than review, redirect cleanly via `sdlc-workflow` or the owning role; escalate risky auth, RLS, billing, or AI-tool diffs to `security-engineer` / `qa-engineer`.

## Core Workflow

1. **Isolate Review When Supported**: If reviewing code authored in the same session and the harness supports subagents, execute review in a fresh subagent context to eliminate confirmation bias.
2. **Verify Intent, Full Diff & CI Baseline**: Read the originating spec/ticket (`.pocket-studio/brief.md` if present), inspect `git diff` alongside callers, SQL migrations, and tests, and run/check available lint, typecheck, and test outputs before commenting. Prompt user before invoking `mattpocock/skills@code-review` or `addyosmani/agent-skills@code-review-and-quality`.
3. **Run Ordered Multi-Lens Pass** ([references/review-checklist.md](./references/review-checklist.md)):
   - **Intent & Maintainability**: Matches spec/Non-Goals without duplicating helpers, shallow one-caller abstractions, `N-1` breaking removals, or overwriting unrelated comments.
   - **Correctness, Concurrency & Ops**: Empty/error/swallowed-error bugs, `AbortController`/`context.Context` drops, dual writes, idempotency/deadlocks, `/livez` DB checks, high-cardinality metric labels.
   - **Security & DevSecOps Boundaries**: Auth/BOLA/RLS `WITH CHECK` + `SET LOCAL`, XSS/open-redirect/`localStorage` token leaks, body caps, CI SHA/`env:` injection leaks, RAG tenant isolation & AI HITL checks.
   - **Tests, UI States & Accessibility** *(when applicable)*: Negative/concurrent tests over fake stubs; WCAG 2.2 keyboard/focus/live-region/320px/empty/error UI handling.
4. **Escalate Deep Risks & Enforce Source Evidence**: Cite exact `file:line`, symbol, and failure path from code; list unverified leads under **Open Questions / Needs Runtime Verification**, and recommend full `security-engineer` (`STRIDE`/Pre-Launch) or `qa-engineer` runtime concurrency/browser verification when diffs modify high-risk auth, RLS, billing, or AI-tool surfaces.

## Output Format

Report findings (`Location (file:line) / Failure Scenario / Minimal Fix`) with blocking vs. non-blocking clarity (`Blocker [blocking]`, `High [blocking]`, `Medium [suggestion]`, `Nit [optional]`). End with **Merge Readiness** (`Approve` / `Approve with suggestions` / `Request Changes`) and **Checks Not Executed**.
