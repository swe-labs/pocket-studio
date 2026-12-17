# Multi-Lens Code Review Checklist & Severity Rubric

Load when inspecting pull requests, branch diffs, or pre-merge changes.

## 1. Severity & Conventional Comment Rubric

- **`Blocker` [`issue (blocking)`]**: Data loss, auth/BOLA/RLS bypass, SQL/XSS/CI injection, lock-blocking migration without `lock_timeout`/`CONCURRENTLY`, broken build, or failing core test. Must fix before merge.
- **`High` [`issue (blocking)`]**: Concurrency/race bug, missing `(tenant_id, idempotency_key)`/`request_hash`, swallowed errors, DB check inside `/livez`, broken WCAG focus/keyboard flow, or missing tests on core logic. Must fix before merge.
- **`Medium` [`suggestion (non-blocking)`]**: Maintainability hazard, `N+1` query risk, shallow wrapper/duplicate helper bloat, missing loading/empty/error UI state, or high-cardinality metric label risk.
- **`Nit` [`nit (optional)`]**: Optional clarity polish—favor approving once net code health improves (Google Engineering Practices) when automated linters pass.

## 2. Cross-Role Diff Landmines (What Automated Linters Miss)

1. **Spec, Architecture & Cleanliness**: Satisfies ticket/Non-Goals without silent scope creep; avoids breaking `N-1` schema/API contracts; reuses existing helpers (`Deletion Test`); preserves unrelated docs/comments.
2. **Backend, SQL & Workers**: Checks `SET LOCAL lock_timeout`, `CREATE INDEX CONCURRENTLY`, `NOT VALID` FKs, PgBouncer `SET LOCAL` (no session `SET`), sorted-ID locking (`40P01`), short TXs (zero outbound HTTP inside TX), `(tenant_id, idempotency_key)` + `request_hash`, transactional outbox + Poison Pill DLQs, rightmost `X-Forwarded-For`, DB-free `/livez`, and templated-route metric labels.
3. **Security & CI/IaC**: Server-derived `tenant_id`/price/role, RLS `USING`+`WITH CHECK` & non-`BYPASSRLS`, `data-*` over JS string interpolation, `DOMPurify`, single-slash `/path` redirects blocking `//host`, 40-char Action SHAs + `env:` PR bindings + BuildKit secrets, `tenant_id`-filtered RAG & AI tool schema/HITL gates.
4. **Frontend & WCAG 2.2**: `AbortController`, preserved form inputs, zero `localStorage` tokens, `<dialog>`/`inert`, `scroll-margin-top` (`2.4.11`), pre-mounted `aria-live`, `2.5.7` click alts, `dvh` + `320px` reflow, no `window`/`Date()` SSR hydration divergence.
5. **Tests & Escalation**: Regression/negative/parallel concurrency coverage against real DB/boundaries (not fake repo mocks); escalate risky auth/RLS/payment/AI diffs to `security-engineer` or `qa-engineer` runtime sweeps.
