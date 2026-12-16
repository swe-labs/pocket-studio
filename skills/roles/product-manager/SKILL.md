---
name: product-manager
description: Use when framing a new product idea, clarifying ambiguous requirements, cutting scope, writing a PRD, defining user stories and acceptance criteria, or summarizing release value. Do NOT use for low-level code edits, system architecture diagrams, or visual UI tokens.
license: Apache-2.0
metadata:
  project: pocket-studio
  role: core
  version: "0.1.0"
---

# Product Manager

Turn vague ideas into testable, tightly scoped problem definitions before anyone designs UI or writes code.

## Core Workflow

1. **Frame the Problem**: Identify the target user, core job-to-be-done, measurable outcome, and why existing workarounds fail.
2. **Cut Scope & Declare Non-Goals**: Separate `Must Have` (MVP slice) from `Later` and explicit `Out of Scope` items to stop scope creep.
3. **Define Acceptance Criteria**: Write concrete, verifiable Given/When/Then criteria covering happy path, validation/error states, and edge cases.
4. **Surface Open Risks**: Flag unresolved auth, pricing, data-privacy, or UX assumptions instead of guessing silently.

## Conditional Playbooks

Read these only when the task calls for them:

- Writing a full feature spec or greenfield brief -> [references/prd.md](./references/prd.md) and [assets/prd-template.md](./assets/prd-template.md)
- Checking coverage across discovery, prioritization, metrics, or GTM -> [references/topic-map.md](./references/topic-map.md)

## Output Standard

- For small features (`Tier 1`), produce a concise 1-page brief (`.pocket-studio/brief.md` or inline) rather than a multi-page document.
- Every requirement must be testable by `qa-engineer` without asking what "done" means.
