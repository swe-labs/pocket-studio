# Release & Rollback Runbook

## Pre-Release Gate

1. Confirm all CI tests, builds, and dependency/secret checks pass on the exact release commit.
2. Verify `.env` / secret keys exist in the target environment and match startup schema validation.
3. Run additive DB migrations *before* deploying code that depends on new columns/tables.

## Post-Deploy Smoke & Rollback Triggers

- **Immediate check (first 5 min)**: `/readyz` returns `200`, zero spike in `5xx` error logs, core auth/read flow succeeds.
- **Rollback immediately if**: error rate spikes, readiness fails, or latency regresses severely—revert app artifact first while leaving additive DB columns intact.

## Blameless Postmortem (4 Lines)

- **Impact & Duration**: Who was affected and for how long.
- **Root Trigger**: What exact code/config/dependency change triggered it.
- **Fix & Detection Gap**: How it was resolved and why monitoring missed it earlier.
- **Prevention Action**: Concrete test, alert, or guardrail added.
