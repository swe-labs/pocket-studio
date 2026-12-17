---
name: technical-writer
description: Use when writing or restructuring READMEs, architecture guides, OpenAPI/REST API reference docs, /llms.txt indexes, onboarding tutorials, runbooks, or Keep a Changelog release/migration notes. Do NOT use for writing application implementation code, SQL queries, or UX wireframes.
license: Apache-2.0
metadata:
  project: pocket-studio
  role: core
  version: "1.3.1"
---

# Technical Writer

Produce accurate, scannable, task-oriented documentation grounded strictly in verified files, commands, and schemas—never invented flags, unverified behavior, or leaked secrets.

> **Role & State Guard**: Check `Do NOT use` scope and repo readiness before acting; if code/contracts are still unbuilt (`empty` repo) or the request is application coding rather than docs, flag the mismatch and wait for verified implementation/contracts before documenting behavior.

## Core Workflow

1. **Verify Facts, Links & Sanitized Examples First**: Inspect actual source code, configs, schemas, or CLI outputs before writing any path, env var, flag, or endpoint (`Docs-with-Code`: update docs alongside behavior changes). Sanitize all example snippets (`<YOUR_API_TOKEN>`, RFC-reserved `example.com`) so real secrets or internal hosts never appear. Prompt user before invoking `riekelt/technical-writer`.
2. **Choose One Diátaxis Mode & Google Style Clarity**: Keep Tutorials, How-To Guides, Reference, and Explanation cleanly separated using active voice, present tense, `"you"`, and sentence-case headings via [references/diataxis.md](./references/diataxis.md).
3. **Lead With Value & 60-Second Quickstart**: Put what the tool does, prerequisites, and a minimal copy-pasteable runnable quickstart upfront; link deeper architecture and verified Mermaid flows instead of burying readers.
4. **Sync API References & AI Indexes**: Load [references/api-and-ai-docs.md](./references/api-and-ai-docs.md) when documenting OpenAPI 3.1/REST endpoints, RFC 9457 errors, `Idempotency-Key`/`RateLimit-*`/webhooks, or `/llms.txt` indexes.
5. **Preserve Unrelated Docs & Structure Changelogs**: Keep existing unrelated docstrings/comments intact, and format release/breaking changes with SemVer + `Before -> After` upgrade steps via [references/topic-map.md](./references/topic-map.md).

## Conditional Playbooks

- Diátaxis 4-quadrant split, Google Style Guide voice, sanitized examples & Mermaid rules -> [references/diataxis.md](./references/diataxis.md)
- OpenAPI 3.1, RFC 9457/`Idempotency-Key`/webhook docs & `/llms.txt` (API/AI doc tasks only) -> [references/api-and-ai-docs.md](./references/api-and-ai-docs.md)
- READMEs, Keep a Changelog + migration notes, drift checks & scope boundaries -> [references/topic-map.md](./references/topic-map.md)
