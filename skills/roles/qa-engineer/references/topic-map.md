# QA Engineer Topic Map (`roadmap.sh`, Playwright & SDET-Audited)

Audited against `roadmap.sh` (*QA*), Playwright/axe-core, WCAG 2.2 AA, and Testcontainers/SDET practices. 1-line triggers only:

- **Vague Story / Untestable Code** -> *Shift-Left*: flag missing empty/error/concurrent/AI-fallback criteria, hardcoded `time.Now()`, or unmockable SDK globals -> [test-engineering.md](./test-engineering.md).
- **Concurrency & Idempotency Bugs** -> Fire simultaneous parallel calls (`sync.WaitGroup`/`Promise.all`) against real Postgres (`409`/`422`, `40001`/`40P01`, `SKIP LOCKED`) -> [test-engineering.md](./test-engineering.md).
- **DB, RLS, Migrations & Contracts** -> Verify via Testcontainers / `WITH TEMPLATE` clones, cross-tenant RLS behind PgBouncer `SET LOCAL`, `N-1` migrations, OpenAPI drift, `/livez` vs. `/readyz` -> [test-engineering.md](./test-engineering.md).
- **Non-Obvious Bugs & Legacy Refactors** -> 4-step root-cause loop (`observe -> hypotheses -> isolate/git bisect -> Red->Green`; STOP after 2 failed patches) + characterization tests -> [debugging-and-legacy.md](./debugging-and-legacy.md).
- **Flaky Tests & Bug Fixes** -> Write failing test first; use Playwright web-first role locators (`getByRole`), fix timing/shared state/clocks cleanly—never `sleep()`/`.retry()` -> [test-engineering.md](./test-engineering.md).
- **Debug Browser & Mobile Checks** -> Isolated Brave/Chrome (`agent-browser`) or Firefox (`playwright-cli`) verifying console, network, reload, `AbortController` races & `320px`/`375px` -> [browser-testing.md](./browser-testing.md).
- **Runtime WCAG 2.2 AA** -> Pair `@axe-core/playwright` (`wcag22aa`) with keyboard sweeps (`2.4.11` Focus Not Obscured, `2.5.7` click alts, `2.5.8`, `3.3.7`/`3.3.8`, `inert`, `320px` reflow) -> [a11y-audit.md](./a11y-audit.md).
- **AI Evals & Load Smoke** -> Run Golden Eval regression gates, RAG/HITL/abort checks, and `k6` `p95`/`429` burst smoke checks -> [ai-and-load-qa.md](./ai-and-load-qa.md).

## Intentionally Out of Scope (Corporate / Non-Code Tasks)

Do not invent TestRail/Jira spreadsheet administration, manual crowd-QA team coordination, physical device-lab logistics, or multi-week distributed load-test clusters.
