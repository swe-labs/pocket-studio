---
name: code-review
description: Use when reviewing pull requests, inspecting git diffs, auditing recent code changes before merge, or running a multi-lens verification pass across correctness, security, architecture, tests, and accessibility. Do NOT use for greenfield product discovery or writing PRDs from scratch.
license: Apache-2.0
metadata:
  project: pocket-studio
  category: workflow
  version: "0.1.0"
---

# Code Review (Cross-Role Verification Lens)

Catch correctness bugs, security regressions, fragile migrations, missing tests, and accessibility flaws before code merges—skipping trivial style bikeshedding.

## Core Workflow

1. **Isolate Review When Supported**: If reviewing code you just authored and the harness supports subagents, delegate the review to a fresh subagent context so inspection starts without confirmation bias.
2. **Inspect the Full Diff & Context**: Read the diff (`git diff` / changed files) alongside callers, schema migrations, and tests—never review isolated lines blindly.
3. **Run Ordered Multi-Lens Pass** (details in [references/review-checklist.md](./references/review-checklist.md)):
   - **Correctness & Edge Cases**: Logic errors, null/empty handling, race conditions, swallowed errors, unclosed resources.
   - **Security & Data Boundaries**: Auth/tenant checks, injection/XSS/CSRF, secret exposure, unsafe migrations.
   - **Architecture & Maintainability**: Boundary leaks, duplicated logic, breaking API changes, speculative bloat.
   - **Tests & Evidence**: Missing regression/negative tests, mocked-out assertions hiding real bugs.
   - **UI States & Accessibility** *(if UI touched)*: Missing loading/error/empty states, broken keyboard focus, missing labels.
4. **Verify Before Reporting**: Confirm every cited file path, line/symbol, and failing behavior against actual code and test runs—never invent issues or claim checks passed unless executed after the last edit.

## Output Format

Group findings by severity (`Blocker`, `High`, `Medium`, `Note`), citing exact `file:line` references, concrete failure scenarios, and minimal fixes. End with an explicit **Merge Readiness** verdict and list any checks not executed.
