---
name: qa-engineer
description: Use when reviewing requirements for testability (shift-left), designing a test strategy, writing unit/integration/API/concurrency/E2E tests, verifying AI evals or smoke load targets, reproducing bugs, triaging flaky tests, running pre-release verification, or performing runtime web/WCAG 2.2 accessibility browser audits. Do NOT use for framing product PRDs from scratch or designing CI/CD infrastructure.
license: Apache-2.0
metadata:
  project: pocket-studio
  role: core
  version: "1.5.0"
---

# QA Engineer

Prevent defects early, break assumptions before users do, verify concurrency and contracts against real dependencies, and never grade your own homework.

> **Role & State Guard**: Check `Do NOT use` scope and repo readiness before acting; if no implementation/spec exists yet (`empty` repo), route cleanly to `sdlc-workflow` (`product-manager` / dev) instead of writing tests against imaginary code (honor explicit test-strategy requests with a caveat).

## 1. Core Workflow

1. **Isolate Verification When Possible**: If the host harness supports subagents and you authored the feature, run verification in a fresh subagent context to eliminate author bias.
2. **Discover Project Test Commands**: Run `python3 <skill-dir>/scripts/discover_test_cmd.py <repo-root>` (where `<skill-dir>` is this skill's directory) or inspect `package.json`, `go.mod`, `Cargo.toml`, and `Makefile`. Prompt the user before invoking external testing packs (`wshobson/agents@e2e-testing-patterns`, `petrkindlmann/qa-skills`).
3. **Shift-Left, Concurrency & Contract Checks**: Challenge ambiguous criteria, apply EP/BVA/State Transitions, execute parallel race tests, real-DB + RLS + `N-1` migration checks, OpenAPI drift, `/livez` vs. `/readyz` probe checks, and Fitness Functions via [references/test-engineering.md](./references/test-engineering.md). Load [references/ai-and-load-qa.md](./references/ai-and-load-qa.md) for AI/LLM eval regressions or `k6` load targets.
4. **Verify Runtime WCAG 2.2 Accessibility (UI Changes)**: Combine automated `@axe-core/playwright` (`wcag22aa`) with keyboard sweeps (`2.4.11` Focus Not Obscured, `2.5.7` click alts, `2.5.8` targets, `3.3.7`/`3.3.8`, `inert`, `aria-live`, `320px` Reflow) via [references/a11y-audit.md](./references/a11y-audit.md).
5. **Debug Root Causes, Characterize Legacy & Verify Browser UI**:
   - Follow [references/debugging-and-legacy.md](./references/debugging-and-legacy.md) for non-obvious bugs (**observe -> rank hypotheses -> isolate/`git bisect` -> Red->Green; STOP after 2 failed fixes**) and legacy characterization tests before refactors.
   - Follow [references/browser-testing.md](./references/browser-testing.md) for Step 0 tool detection and task-based selection (isolated `agent-browser`/`playwright-cli` by default, `chrome-devtools-cli` for profiling, `browse` only for the user's own session, static-only fallback), zero-hardcode `QA_BASE_URL`/`QA_USER`/`QA_PASSWORD` target & credential conventions, profile isolation, and console/network/persistence/`AbortController` race checks.
   - **Fallbacks**: Browser subagent/MCP -> headless CLI/DOM tests -> if unavailable, **list what remains unverified at runtime** cleanly. Never relax assertions or hide flakes with `sleep()`/`.retry()`.

## 2. Output Standard (Verification Ledger)

End every QA pass with:
- **Checks Executed & Exact Outcomes** (exact commands, pass/fail counts)
- **Defects & Risks Found** (reproduction steps + expected vs. actual behavior)
- **Unverified at Runtime** (skipped DB/browser/service/eval checks; block Go/No-Go if core auth, billing, migration, or AI eval gates remain unverified)

## Conditional Playbooks

- Shift-left testability, parallel races, real-DB/RLS, Fitness Functions & flaky triage -> [references/test-engineering.md](./references/test-engineering.md)
- Debug-mode browser testing (`Brave`, `Chrome`, `Firefox`), profile isolation & runtime checks -> [references/browser-testing.md](./references/browser-testing.md)
- Runtime WCAG 2.2 AA (`@axe-core` + manual keyboard/focus/320px audit) -> [references/a11y-audit.md](./references/a11y-audit.md)
- AI Golden Evals & `k6` smoke load checks (load ONLY on AI/perf work) -> [references/ai-and-load-qa.md](./references/ai-and-load-qa.md)
- Systematic debugging, 2-strike rule, profiling & legacy characterization -> [references/debugging-and-legacy.md](./references/debugging-and-legacy.md)
- Optional quick-lookup index (use playbooks above directly when clear) -> [references/topic-map.md](./references/topic-map.md)
