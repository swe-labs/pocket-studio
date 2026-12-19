---
name: route-qa-analysis
description: "Use when asked to test, audit, review, or debug a specific target route, page, or screen end to end in a full-stack web app: static analysis first, risk-predicted browser validation second, evidence-only findings. Do NOT use for whole-app test strategy (qa-engineer) or pre-merge diff review (code-review)."
license: Apache-2.0
metadata:
  project: pocket-studio
  category: workflow
  version: "1.5.0"
---

# Route QA Analysis (Single-Route Deep Audit)

Audit one target route: understand the implementation through static analysis, predict the most likely failures from the code, validate only those predictions in a live browser, and report only findings that are confirmed or strongly supported by evidence.

> **Scope & State Guard**: One route at a time; do not expand beyond the target route unless a shared dependency directly affects its behavior. Whole-app test strategy belongs to `qa-engineer`, pre-merge diff review to `code-review`, and multi-discipline features route via `sdlc-workflow`. If the route is not implemented yet (`empty` repo), stop and say so instead of testing imaginary code.

## Inputs (Resolve Before Testing)

1. **Target route** (required): e.g., `/master/materials`. If none is provided, ask one concise question before doing anything.
2. **Base URL**: resolve in order — `QA_BASE_URL` env var -> gitignored `.qa.env` at repo root (`set -a; . ./.qa.env; set +a`) -> repo-documented dev server (`package.json` scripts, `AGENTS.md`) -> ask the user. A bare path combines with the base URL; a full URL is used as-is. Never guess a host or port.
3. **Test credentials** (when the route requires auth): `QA_USER` / `QA_PASSWORD` from the same sources. If missing, ask; never guess and never reuse credentials found in git history, old reports, or other projects. Never hardcode secrets or echo them into reports/logs/screenshots.

## Core Principles

- **Static analysis first, runtime second**: read the code path before opening the browser.
- **Trace source to sink**: UI entry -> frontend state -> API client -> backend handler/service -> query/DB -> response -> UI update.
- **Predict, then validate**: form risk hypotheses from the code; use the browser only to confirm or refute them.
- **Evidence over speculation**: reportable only when confirmed by browser behavior, API responses, console/network logs, a source-to-sink trace, DB inspection, or a reproducible error state.
- **Root causes over symptoms**: explain why an issue exists, not just that it exists.

## 1. Establish Repo Context

Inspect the current branch, dirty worktree, package scripts, environment files, existing server processes, and repo-specific run/test commands. Prefer repo-provided scripts and documented startup commands over ad hoc commands.

## 2. Map the Route and Its Dependencies

Find the full implementation path: route files (`page`/`layout`/`loading`/`error`/`not-found` or framework equivalents), client components/hooks/forms/tables/dialogs and shared UI primitives, route constants/API clients/fetch wrappers/generated types/validation schemas, state/query libraries and cache behavior, backend controllers/services/DTOs/validators/guards/middleware, database queries, and shared modules that affect business logic, permissions, or rendering. Build the execution graph:

`UI action -> component -> hook/state -> API client -> handler/controller -> service -> repository/query -> database -> response -> UI update`

## 3. Static Analysis (Before Any Browser)

- **Frontend**: server/client boundary placement, rendering strategy (server/client/cached/streamed/dynamic), route-level loading & error handling, form state ownership + validation flow, table/search/filter/sort/pagination logic, modal/drawer lifecycle & cleanup, navigation behavior, accessibility (labels, keyboard support, focus management, error messaging), performance (unnecessary client components, re-renders, expensive filtering, waterfalls, missing virtualization), and UI consistency (spacing, typography, hierarchy, disabled/loading states, enterprise SaaS density).
- **Rendering architecture**: judge whether each section should be static server-rendered, streamed behind Suspense, client-interactive, lazy-loaded, prefetched, or background-refreshed. Prefer an immediately-rendering page shell (header/toolbar/filters/tabs/breadcrumbs) with data-heavy sections isolated behind Suspense boundaries and skeletons, over blocking the whole route behind one fetch. Check whether `loading.tsx` over-blocks, whether dialogs open before their content loads, whether navigation is unnecessarily blocked, and whether client refreshes preserve existing data while indicating loading.
- **Backend**: map each UI action to backend logic; check request validation/DTO coverage (required fields, enums, type coercion, length/range, duplicates), AuthN/AuthZ + tenant scoping, error handling & status codes, business invariants/status transitions/deletion rules, transaction boundaries & rollback, query efficiency/pagination/filter-sort correctness/N+1 risk, sensitive data exposure, unsafe interpolation, and mass-assignment risk.
- **Data model & contracts**: entity relationships/foreign keys, request/response shape consistency across frontend/backend/database, shared types/schemas/generated contracts, and hidden assumptions about IDs, nullability, defaults, and sorting order.

## 4. Predict Risks (Write Them Down)

Before opening the browser, rank the most likely failures based on the code: save/update/create flows, deletion & destructive actions, permission failures, stale data & concurrent edits, invalid input & boundary values, empty & loading states, API contract mismatches, and server/client rendering mismatches. These predictions define the browser test plan; anything not predicted, or predicted-and-cleared, belongs in Validation Notes, never in Findings.

## 5. Runtime Validation (Browser)

Follow the `browser-testing.md` playbook in `qa-engineer`: Step 0 environment detection, task-based tool selection (isolated `agent-browser`/`playwright-cli` by default, `chrome-devtools-cli` for profiling, `browse` only when the user explicitly wants their own session, static-only fallback with an explicit unverified list), profile isolation, and untrusted-data security. If `qa-engineer` is not installed in this harness, apply those rules inline: detect available tools first, prefer an isolated CLI browser, never attach to the user's personal profile without explicit consent, and fall back to static-only analysis with an explicit unverified list when no browser tooling exists.

1. **Login** (when required): use the resolved `QA_USER`/`QA_PASSWORD`; verify the authenticated session by reaching an authenticated page or observing authenticated API calls. If login fails, classify the blocker as environment setup, credentials, auth logic, UI failure, or backend failure.
2. **Test predicted risks + route-critical actions**: create/edit/delete/duplicate/save/cancel, search/filter/sort/pagination, tab changes/menus/row actions/bulk actions, import/export, modals/drawers, navigation, and form submission; plus required-field validation, invalid formats, boundary values, duplicate records, stale data, empty/loading/error/success states, permission failures, and network failures when practical.
3. **Observe runtime signals & visual quality**: zero uncaught console errors, no unexpected `4xx`/`5xx`, persistence verified after hard reload, responsive widths, focus/disabled/hover states, overflow/clipping/overlap/truncation, table density, modal ergonomics, and text consistency across languages when the app is multilingual.

## 6. Confirm, Grade & Report

- **Evidence bar**: an issue is reportable only when confirmed or strongly supported by browser behavior, API responses, console/network logs, a source-to-sink code trace, database inspection, or a reproducible error state. Suspected-but-unconfirmed items are marked `info` or `blocked`, never findings.
- **Severity**: `P1` critical / `P2` high / `P3` medium / `P4` low, based on user impact, data-integrity risk, security risk, frequency, and whether the issue blocks the route.
- **Output contract** (Markdown QA report):
  1. **Route Summary**: route, purpose, implementation overview, execution graph.
  2. **Test Results**: browser tests, API tests, and important code-analysis checks using only `pass` / `fail` / `info` / `blocked`; explain why any incomplete step could not complete.
  3. **Findings**: confirmed or strongly supported issues tied to the target route only, each with priority, symptom, root cause, evidence (file paths, component/function names, API routes, HTTP status codes, observed UI behavior, database facts), and recommended fix.
  4. **Validation Notes**: important things checked that produced no confirmed issue.
  5. **Overall Assessment**: one short paragraph summarizing route health.
- If no confirmed route-specific issues exist, state that explicitly in one row. Keep language practical, precise, and code-aware; prefer a concise report with strong evidence over a long report with weak evidence.

## Operating Notes

- Use disposable test data and clean it up when possible; avoid destructive actions on important existing data unless explicitly authorized.
- Prefer official repo scripts and conventions; keep the audit route-specific unless a broader dependency is directly relevant.
- Review standards per layer: **frontend** (component design/reuse, state ownership & data flow, validation strategy, table abstraction, modal lifecycle, route composition, maintainability, accessibility, rendering architecture & streaming), **backend** (DTO correctness, validation completeness, authorization/tenant scoping, query & transaction quality, error/response consistency, injection safety, business logic), **database** (query efficiency, index usage where inferable, pagination, filtering/sorting correctness, referential integrity, transaction safety), **UX** (information hierarchy, density/readability, empty/loading/error states, form ergonomics, feedback timing, consistency with the rest of the app).
- If any required input is missing or ambiguous, ask one concise clarifying question before proceeding.