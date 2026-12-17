# Core Web Vitals & SSR Hydration Playbook

Load ONLY when profiling/optimizing web loading performance (`LCP`, `INP`, `CLS`), `bfcache`, code splitting, or SSR hydration mismatches.

## 1. Core Web Vitals (`web.dev` 75th-Percentile Targets)

- **LCP (`<= 2.5s`)**: Keep hero elements discoverable in initial SSR HTML (never lazy-injected via client JS), set `fetchpriority="high"` + `<link rel="preload" as="image">` with modern `AVIF`/`WebP`, NEVER put `loading="lazy"` on above-the-fold LCP images, and eliminate render-blocking CSS/font chains.
- **INP (`<= 200ms`)**: Break up `>50ms` main-thread JS tasks with `scheduler.yield()` / async chunks, eliminate interleaved DOM read/write layout thrashing inside event handlers, offload heavy transforms/parsing to Web Workers, and route-split JS bundles.
- **CLS (`<= 0.1`) & `bfcache`**: Set explicit `width`/`height` or `aspect-ratio` on images, embeds, and matched skeletons; never insert dynamic banners above existing viewport content; animate only composited `transform`/`opacity`; avoid `unload` handlers so browser Back-Forward Cache (`bfcache`) works cleanly.

## 2. SSR Hydration Mismatch Prevention

- Never read `window`, `document`, `localStorage`, `matchMedia`, `Math.random()`, or client-locale `new Date()` strings during initial SSR/first-render passes. Pass deterministic locale/time/theme data from the server or isolate browser-only reads safely past client mount.
