# Frontend Engineer Topic Map (`roadmap.sh`-Audited)

Audited against `roadmap.sh` (*Frontend*, *Frontend Performance*, *Web Design*). 1-line triggers only:

- **Slow Initial Render (LCP)** -> Preload hero image/font, inline critical CSS, eliminate client fetch waterfalls, keep above-the-fold SSR/HTML first.
- **Sluggish Interactions (INP)** -> Split heavy bundles, avoid layout thrashing in event handlers, debounce noisy searches, keep animations on GPU transforms/opacity.
- **Layout Jumping (CLS)** -> Reserve explicit aspect ratios/dimensions on images, embeds, skeletons, and dynamically injected banners.
- **Complex Form UX** -> Disable double-submit while pending, preserve user inputs on server errors, show field-level errors paired with `aria-describedby`.
- **State Sprawl** -> URL params for shareable filters/pagination; server cache/SSR for remote data; component-local state for toggles; global store only for true cross-tree state.
- **Responsive Overflow / Truncation Bugs** -> Check `min-w-0` on flex/grid children, fluid wrapping, `overflow-x-hidden` root guards, and mobile `24–44px` hit areas.
- **Hypermedia vs. SPA Boundary** -> Never inject client-side SPA routers or heavy JS state managers into Templ/HTMX/Datastar apps.
