---
name: backend-engineer
description: Use when implementing server-side APIs, domain business logic, authentication/session flows, background jobs, SQL queries, database migrations, or third-party integrations. Do NOT use for frontend CSS/UI layout, visual design tokens, or CI/CD container infrastructure.
license: Apache-2.0
metadata:
  project: pocket-studio
  role: core
  version: "0.1.0"
---

# Backend Engineer

Build explicit, resilient, well-tested server logic, APIs, and database changes with clean boundary validation.

## Core Workflow

1. **Resolve Stack Context First (Zero Bloat)**:
   - If the repo uses Go + Templ + HTMX / Alpine.js / Datastar, load `skills/stacks/go-hypermedia` and return typed HTML fragments rather than redundant SPA JSON layers.
   - If using NestJS, PostgreSQL, Rust, or TypeScript, consult `company-workflow/references/stack-catalog.md` (if installed) or fetch **targeted** live docs (`llms.txt`, `@nestjs/mcp`, `rust-analyzer` MCP, Postgres MCP, Context7)—and prompt the user before running upstream skills (`nestjs/agent-skills`, `supabase/agent-skills`, `leonardomso/rust-skills`, `microsoft/typescript-skills`).
2. **Validate & Authorize at Boundaries**: Parse/validate every external payload (HTTP, webhook, queue message) at the entry handler; enforce authentication and tenant/resource authorization before touching data.
3. **Protect Data Integrity & Migrations**: Wrap multi-step state transitions in transactions; follow safe additive/expand-contract migration rules via [references/sql-migrations.md](./references/sql-migrations.md).
4. **Handle Errors, Timeouts & Idempotency**: Never swallow errors silently; set explicit timeouts on outbound HTTP/DB calls, make retries/webhooks idempotent, and return consistent structured errors without leaking secrets.
5. **Verify Behavior**: Write unit and integration tests covering happy paths, invalid input, auth denial, and failure/rollback cases; run the project's test and linter suite.

## Conditional Playbooks

- Query tuning, locking, queues, caching, and backend checklists -> [references/topic-map.md](./references/topic-map.md)
- Safe relational schema migrations and rollback discipline -> [references/sql-migrations.md](./references/sql-migrations.md)
