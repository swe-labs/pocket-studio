# Test Engineering Playbook (Shift-Left, Contracts, DB & Flaky Triage)

Load when designing test suites, reviewing PR testability, investigating flaky tests, or performing pre-release verification.

## 1. Shift-Left Testability Review (Before/During Implementation)

- **Challenge Unclear Criteria**: Flag missing empty, failure, concurrent, permission-denied, or timeout behavior before writing tests.
- **Flag Untestable Coupling**: Spot hardcoded `time.Now()`, uninjected randomness, global mutable state, or direct third-party SDK calls lacking an interface/HTTP mock boundary (MSW/WireMock/httptest).

## 2. Systematic Test Design Techniques

- **Equivalence Partitioning & Boundary Value Analysis**: Test `0`, `1`, `min-1`, `min`, `max`, `max+1`, empty/whitespace strings, Unicode/RTL text, DST/timezone boundaries, and oversized payloads.
- **State Transition Matrix**: Walk both valid and invalid state transitions (`pending -> expired -> accept`, `issued -> revoked -> download`, double-submit, back-button replay).
- **Decision Tables**: For multi-condition RBAC, pricing tiers, or coupon rules, test every meaningful rule combination rather than only the default admin happy path.

## 3. API, Contract & Real-Database Verification

- **API Contracts**: Assert exact HTTP status codes, JSON/HTML content types, required/nullable fields, error envelope structure, pagination cursor stability, and backward compatibility.
- **Integration vs. Mocks**: Verify SQL queries, unique constraints, foreign keys, RLS policies, and expand-contract migrations against a real/ephemeral database (Docker Postgres / Testcontainers / isolated test DB)—do not mock out the repository layer and pretend SQL is tested.
- **Deterministic Bug Reproduction**: For any bug report, write a failing automated test reproducing the exact trigger *first*, observe it fail, fix the bug, and verify the regression suite stays green.

## 4. Flaky Test Root-Cause Triage

Never hide flakes with arbitrary `sleep()` delays or blind `.retry()`:
1. **Timing / Async Races**: Replace fixed sleeps with deterministic waits (`networkidle`, explicit DOM/state polling, channel/event synchronization).
2. **Shared Mutable State**: Isolate DB transactions/schemas, temp dirs, ports (`:0`), and mock servers per test case.
3. **Time & Randomness**: Inject deterministic clocks and seeded PRNGs.

## 5. Exploratory Testing Charter & Go/No-Go Check

Run a brief structured exploratory pass on risky features:
- **Charter**: *"Explore `<feature>` with unusual navigation (refresh mid-submit, back button, two tabs, slow 3G/offline, invalid file types) to uncover unhandled state or UI breakage."*
- **Go/No-Go Sign-Off**: Block release if core auth/billing/data-integrity journeys fail or remain unverified without explicit user acknowledgment.
