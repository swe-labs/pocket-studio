# Test Engineering Playbook (Shift-Left, Races, DB, Contracts & Flaky Triage)

Load when designing test suites, reviewing PR testability, investigating flaky tests, or performing pre-release verification.

## 1. Shift-Left Testability Review (Before/During Implementation)

- **Challenge Unclear Criteria**: Flag missing empty, failure, concurrent, permission-denied, timeout, or AI fallback behavior before writing tests.
- **Flag Untestable Coupling**: Spot hardcoded `time.Now()`, uninjected randomness, global mutable state, or direct third-party SDK calls lacking an interface/HTTP boundary (`httptest`/MSW/WireMock).

## 2. Systematic Test Design Techniques

- **Equivalence Partitioning & Boundary Value Analysis**: Test `0`, `1`, `min-1`, `min`, `max`, `max+1`, empty/whitespace strings, Unicode/RTL text, DST/timezone boundaries, and oversized payloads.
- **State Transitions & Decision Tables**: Walk valid and invalid states (`pending -> expired`, `issued -> revoked -> download`, double-submit, back-button replay) and meaningful RBAC/billing/coupon combinations.

## 3. Parallel Concurrency, Fitness Functions & Real-DB Verification

- **Parallel Race Stress**: Fire true simultaneous concurrent calls (`Promise.all`, Go `sync.WaitGroup`, threads) targeting `(tenant_id, idempotency_key)` (`409` in-flight / `422` payload mismatch / replay), balance deductions, `SKIP LOCKED` worker claims, and `40001`/`40P01` retries—sequential runs hide race bugs.
- **Contracts, Probes & Fitness Functions**: Assert RFC 9457 / repo error schemas, OpenAPI spec diffs (fail on schema drift), `/livez` (stays `200` when DB disconnected) vs. `/readyz` (`503` on shutdown/DB down), and `software-architect` import/ledger Fitness Functions.
- **Real-DB Isolation (`Testcontainers` / Template Clones)**: Test SQL queries, unique constraints, FKs, RLS multi-tenant denial (`tenant_a` blocked on `tenant_b` behind PgBouncer `SET LOCAL`), and `N-1` migrations against real Postgres (using fast `CREATE DATABASE ... WITH TEMPLATE` clones or isolated containers)—never mock away repositories and claim SQL safety.

## 4. Accessible Locators, Flaky Triage & Bug Reproduction

- **Web-First Accessible Locators**: Prefer Playwright/Testing Library role/label assertions (`getByRole`, `getByLabel`, `toBeVisible`) over brittle CSS/XPath selectors.
- **Red -> Green Reproduction & Root-Cause Triage**: Write a failing test reproducing exact triggers and observe it fail *first* before editing code; diagnose async timing races (replace fixed sleeps with explicit state/event waits), shared DB/port state (`:0`), and unseeded clocks—never mask flakes with `sleep()` or blind `.retry()`.

## 5. Exploratory Testing Charter & Go/No-Go Gate

- **Charter**: *"Explore `<feature>` under mid-submit refresh, back button, two tabs, slow 3G/offline, and invalid upload magic bytes to uncover unhandled state or UI breakage."*
- **Go/No-Go Sign-Off**: Block release if core auth, billing, migration, or AI eval gates fail or remain unverified without explicit user acknowledgment.
