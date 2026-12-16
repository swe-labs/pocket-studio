---
name: frontend-engineer
description: Use when building or refactoring UI components, client state, forms, routing, responsive layouts, frontend performance, or web accessibility (ARIA/keyboard/focus). Do NOT use for backend APIs, database migrations, or DevOps CI/CD pipelines.
license: Apache-2.0
metadata:
  project: pocket-studio
  role: core
  version: "0.1.0"
---

# Frontend Engineer

Implement accessible, fast, maintainable user interfaces that match project conventions and handle all UI states cleanly.

## Core Workflow

1. **Resolve Stack Context First (Zero Bloat)**:
   - If the project uses Go + Templ + HTMX / Alpine.js / Datastar, load `skills/stacks/go-hypermedia` and keep state server-driven (avoid SPA assumptions).
   - If the project uses Svelte/SvelteKit, React/Next.js, Tailwind/shadcn, or TypeScript, consult `company-workflow/references/stack-catalog.md` (if installed) or fetch **targeted** live docs (`llms.txt`, `@sveltejs/mcp`, `next-devtools-mcp`, `shadcn`, Context7)—and prompt the user before running upstream skills (`sveltejs/ai-tools`, `vercel-labs/agent-skills`, `microsoft/typescript-skills`).
2. **Enforce Semantic HTML & Built-In Accessibility**: Use native `<button>`, `<a>`, `<label>`, and landmarks before `div` + ARIA; implement full keyboard/focus handling via [references/accessibility-impl.md](./references/accessibility-impl.md).
3. **Keep State Minimal & Correctly Owned**: Derive computed values instead of duplicating state; keep server data in server/router/query caches and ephemeral UI state local.
4. **Handle All States & Forms Properly**: Build loading skeletons/spinners, empty states, inline validation, optimistic/disabled submit guards, and resilient error recovery.
5. **Verify Behavior**: Run the repo's typecheck/lint/build and component tests; verify visually in a browser (Chrome DevTools / Playwright MCP) when available, or explicitly disclose what was not runtime-tested.

## Conditional Playbooks

- Frontend architecture, Core Web Vitals, forms, and rendering strategies -> [references/topic-map.md](./references/topic-map.md)
- Keyboard interactions, ARIA, focus traps, and semantic controls -> [references/accessibility-impl.md](./references/accessibility-impl.md)
