---
name: frontend-engineer
description: Use when building or refactoring UI components, client state, forms, API clients, routing, responsive layouts, SSR hydration, Core Web Vitals performance, or WCAG 2.2 / WAI-ARIA web accessibility. Do NOT use for backend APIs, database migrations, or DevOps CI/CD pipelines.
license: Apache-2.0
metadata:
  project: pocket-studio
  role: core
  version: "1.5.0"
---

# Frontend Engineer

Implement WCAG 2.2 accessible, fast, race-safe, XSS-clean user interfaces that faithfully honor design specs and backend API contracts across every UI state.

> **Role & State Guard**: Check `Do NOT use` scope and repo readiness before acting; if another role fits better or an empty/scaffolded repo lacks upstream product/UI/API contracts on an ambiguous Tier 1/2 build, flag it and recommend `sdlc-workflow` catch-up first (honor explicit low-risk overrides with a caveat; never silently bypass Security/A11y gates).

## 1. Core Workflow

1. **Resolve Stack, Design & API Contracts First (Zero Bloat)**:
   - If the project uses Go + Templ + HTMX / Alpine.js / Datastar, load the `go-hypermedia` skill and keep state server-driven (avoid injecting SPA routers).
   - Honor upstream `product-designer` state/token/WCAG 2.2 specs and `backend-engineer` API contracts (`Idempotency-Key` on mutation retries, RFC 9457 / repo error envelopes, `429 Retry-After`, SSE aborts).
   - For Svelte/SvelteKit, React/Next.js, Tailwind/shadcn, TypeScript, or brand/editorial motion, consult `references/stack-catalog.md` in the `sdlc-workflow` skill (if installed) or fetch **targeted** live docs (`llms.txt` index, `@sveltejs/mcp`, `next-devtools-mcp`, `shadcn`, Context7)—and prompt the user before invoking external skills (`sveltejs/ai-tools@svelte-code-writer`, `vercel-labs/agent-skills@vercel-react-best-practices`, `@web-design-guidelines`, `anthropics/skills@frontend-design`, `microsoft/typescript-skills`).
2. **Enforce Semantic HTML, WCAG 2.2 & WAI-ARIA APG**: Use native `<button>`, `<a>`, `<label>`, `<dialog>`, and `inert` before custom ARIA; wire roving `tabindex` / `aria-activedescendant`, `scroll-margin-top`, `2.5.7` drag click-alternatives, and pre-mounted `aria-live` containers via [references/accessibility-impl.md](./references/accessibility-impl.md).
3. **Engineer Race-Safe State, API Clients & DOM Security**: Attach `AbortController`, preserve form inputs/drafts, prevent XSS (`data-*`, `DOMPurify`, `/path`-only redirects, no `localStorage` tokens), isolate failures with Error Boundaries, and test `320px` + `dvh` layouts via [references/ui-patterns.md](./references/ui-patterns.md).
4. **Optimize Core Web Vitals, Motion & SSR Hydration**: Load [references/performance-and-ssr.md](./references/performance-and-ssr.md) when optimizing LCP/INP/CLS, `bfcache`, or hydration; load [references/motion-and-visual-qa.md](./references/motion-and-visual-qa.md) **only** for brand/scroll/animated sites (single smooth-scroll engine, GSAP/ScrollTrigger, accessible unsplit names, static first frame, `1440px`/`375px` visual critique).
5. **Verify Behavior Empirically**: Reproduce failing bug tests first (Red -> Green: observe failure before editing), follow the 4-step root-cause loop (observe -> isolate -> **STOP after 2 failed patches**; pin legacy components before refactoring via `references/debugging-and-legacy.md` in `qa-engineer`), then run typecheck/lint/build and accessible-role component tests (`getByRole`, `getByLabelText`, `userEvent`); verify in an isolated browser session (`agent-browser` CDP or `playwright-cli`) and clearly disclose if runtime browser checks could not run.

## Conditional Playbooks

- Async races, API clients, forms, XSS/redirect hygiene, state ownership & responsive traps -> [references/ui-patterns.md](./references/ui-patterns.md)
- WAI-ARIA APG focus patterns, `inert`, live regions & WCAG 2.2 implementation -> [references/accessibility-impl.md](./references/accessibility-impl.md)
- Core Web Vitals (`LCP`/`INP`/`CLS`), `bfcache` & SSR hydration (perf/SSR tasks only) -> [references/performance-and-ssr.md](./references/performance-and-ssr.md)
- Motion choreography, GSAP/Lenis, static first frame & `1440px`/`375px` visual QA (animated/brand UI only) -> [references/motion-and-visual-qa.md](./references/motion-and-visual-qa.md)
- Optional quick-lookup index (use playbooks above directly when clear) -> [references/topic-map.md](./references/topic-map.md)
