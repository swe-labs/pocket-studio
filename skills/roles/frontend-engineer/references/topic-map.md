# Frontend Engineer Topic Map (`roadmap.sh` & `web.dev`-Audited)

Audited against `roadmap.sh` (*Frontend*, *Frontend Performance*, *Accessibility*), `web.dev` CWV, and W3C WAI-ARIA APG. 1-line triggers only:

- **LCP / INP / CLS & Hydration** -> `fetchpriority="high"`, no lazy hero, `scheduler.yield()`, explicit `aspect-ratio`, `bfcache`, no `window`/`Date()` SSR divergence -> [performance-and-ssr.md](./performance-and-ssr.md).
- **Brand Motion & Studio Visual QA** -> CSS vs. GSAP ScrollTrigger, single smooth-scroll engine, unsplit heading A11y name, static fallback, `1440px`/`375px` screenshot + `4x` throttle critique -> [motion-and-visual-qa.md](./motion-and-visual-qa.md).
- **WAI-ARIA Widgets & WCAG 2.2** -> Native `<dialog>`/`inert`, roving `tabindex` vs. `aria-activedescendant`, `scroll-margin-top`, `2.5.7` click alts, pre-mounted `aria-live` -> [accessibility-impl.md](./accessibility-impl.md).
- **Async Races, Forms & API Clients** -> `AbortController`, preserved drafts (`3.3.7`), `Idempotency-Key`, RFC 9457 error handling, `429 Retry-After`, Error Boundaries -> [ui-patterns.md](./ui-patterns.md).
- **Client Auth & XSS Hygiene** -> No `localStorage` tokens, `data-*` over inline strings, `DOMPurify`, `/path` open-redirect guard (reject `//host`) -> [ui-patterns.md](./ui-patterns.md).
- **State, Mobile & Overflow Traps** -> URL/cache/local/store tiers, `dvh` over `100vh`, `tabular-nums`, `min-w-0`, `overscroll-behavior: contain`, `320px` reflow -> [ui-patterns.md](./ui-patterns.md).
- **Hypermedia vs. SPA Boundary** -> Never inject client-side SPA routers or heavy JS state stores into Templ/HTMX/Datastar apps (`go-hypermedia`).
