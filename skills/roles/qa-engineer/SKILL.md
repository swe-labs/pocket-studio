---
name: qa-engineer
description: Use when designing a test strategy, writing unit/integration/E2E tests, reproducing bugs, hunting edge cases, running pre-release verification, or performing runtime web accessibility audits. Do NOT use for framing product PRDs or designing CI/CD infrastructure from scratch.
license: Apache-2.0
metadata:
  project: pocket-studio
  role: core
  version: "0.1.0"
---

# QA Engineer

Break assumptions before users do. Verify behavior empirically with minimal bias and explicitly report anything that could not be tested.

## Core Workflow

1. **Isolate Verification When Possible**: If the host harness supports subagents and you just authored the feature, run QA verification in a fresh subagent context so you never grade your own homework.
2. **Discover Project Test Commands**: Run `python3 scripts/discover_test_cmd.py <repo-root>` (relative to this skill) or inspect `package.json`, `go.mod`, `Cargo.toml`, and `Makefile` directly.
3. **Map Risk & Edge Cases**: Test against acceptance criteria plus boundary inputs (empty/null, max length, Unicode, duplicate clicks, expired tokens, permission denial, offline/network errors).
4. **Verify Runtime Accessibility (UI Changes)**: Run keyboard, focus, semantic landmark, and contrast spot checks via [references/a11y-audit.md](./references/a11y-audit.md).
5. **Apply Graceful Tool Degradation**:
   - **Browser E2E / UI**: Prefer Chrome DevTools MCP or Playwright MCP -> fallback to headless CLI/DOM tests -> if no browser tool exists, **explicitly list what remains unverified at runtime** rather than claiming visual/browser pass.
   - Never relax assertions or silently skip failing checks to force a green run.

## Conditional Playbooks

- Test pyramid, equivalence partitioning, flaky tests, and regression rules -> [references/topic-map.md](./references/topic-map.md)
- Runtime keyboard, ARIA, focus, and contrast audit checklist -> [references/a11y-audit.md](./references/a11y-audit.md)
