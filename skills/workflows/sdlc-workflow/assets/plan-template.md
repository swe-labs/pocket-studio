# Implementation Plan & Contract Freeze: <Feature / System>

> **Project State**: `empty` | `scaffolded` | `brownfield` · **Tier**: `Tier 1` | `Tier 2` · **Brief**: `.pocket-studio/brief.md`

## 1. Frozen API, Event & Auth Contracts
- **Endpoints / Mutations**: `<METHOD /path -> request/response, auth scope (tenant_id/role), Idempotency-Key, RFC 9457 / envelope errors>`
- **Async Events / Streams**: `<outbox topic, retry/DLQ policy, SSE/WebSocket abort rules>`

## 2. Frozen Database & Migration Plan (`N-1` Safe)
- **Schema / Index Changes**: `<expand DDL, lock_timeout, CONCURRENTLY/NOT VALID steps, partial uniques, RLS policy>`
- **Backfill / Rollback Path**: `<batched cursor backfill + reversible N-1 downgrade notes>`

## 3. Frozen UI States, Flows & WCAG 2.2 Contract
- **Screens / Components**: `<layout hierarchy, Default/Loading/Empty/Error/Denied states, exact copy, token intent>`
- **Accessibility**: `<focus return, live region, 2.5.7/3.3.7/3.3.8, 320px reflow>`

## 4. Parallel Ownership & Execution Order
- **Serial Pre-Reqs**: `<schema/types merged or brief settled before build lanes>`
- **Disjoint Lanes (`go-hypermedia` sequential/feature-sliced)**:
  - `backend-engineer`: `<paths / handlers / migrations>`
  - `frontend-engineer`: `<paths / UI components / tests>`
  - `devops-engineer`: `<Dockerfile / CI / proxy / IaC paths>`

## 5. Verification Gate & Open Risks
- **Must Verify Before Done**: `<unit/concurrency races, real-DB RLS, browser/a11y sweep, audit_infra.py>`
- **Key Risks & Trade-Offs**: `<rejected alternative + fallback>`
