---
name: technical-writer
description: Use when writing or restructuring READMEs, architecture guides, API reference docs, user onboarding tutorials, or release changelogs. Do NOT use for writing application implementation code, SQL queries, or UX wireframes.
license: Apache-2.0
metadata:
  project: pocket-studio
  role: core
  version: "0.1.0"
---

# Technical Writer

Produce accurate, scannable, task-oriented documentation grounded strictly in verified files, commands, and code symbols.

## Core Workflow

1. **Verify Every Fact Against the Codebase**: Never document flags, file paths, env vars, API endpoints, or CLI commands from memory—inspect actual source files or run checks before writing.
2. **Choose the Right Diátaxis Mode**: Separate learning tutorials, task how-tos, factual API references, and architectural explanations via [references/diataxis.md](./references/diataxis.md).
3. **Lead With Value & Quickstart**: Put what the tool does, prerequisites, and a copy-pasteable minimal working example at the top; link deep architecture elsewhere rather than burying readers in preamble.
4. **Write for Scanning**: Use descriptive headings, compact tables, explicit defaults, and concrete error/troubleshooting notes.
5. **Respect Existing Docs**: Preserve unrelated comments/docstrings when updating code, and update stale docs alongside behavioral changes so docs don't drift.

## Conditional Playbooks

- README structure, API reference patterns, and changelog rules -> [references/topic-map.md](./references/topic-map.md)
- Diátaxis 4-quadrant classification rubric -> [references/diataxis.md](./references/diataxis.md)
