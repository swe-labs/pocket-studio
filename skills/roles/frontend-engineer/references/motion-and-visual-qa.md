# Motion Choreography & Studio Visual QA Playbook

Load **ONLY** when implementing marketing/brand sites, editorial layouts, custom scroll sequences, or rich UI motion. Skip on static docs, internal CRUD views, and standard SaaS forms.

## 1. Scroll-Engine & Choreography Discipline

- **Right Tool Per Layer**: Use CSS transitions/keyframes for hover, focus, press, and stateful micro-interactions; reserve **GSAP + ScrollTrigger** (or native CSS Scroll-Driven Animations) for pinned sequences, scrubbed timelines, and coordinated staggers.
- **Single Smooth-Scroll Engine**: Use at most **one** smooth-scroll engine (e.g., Lenis *or* Locomotive Scroll—never both), and wire scroll-position sync cleanly into ScrollTrigger without hijacking native keyboard/anchor scrolling or `bfcache`.
- **Composited Properties Only**: Animate strictly `transform`, `opacity`, and compositor-safe clip-paths—never trigger layout thrash (`top`, `left`, `width`, `height`, `margin`) or wrap `100vh` without `dvh`.

## 2. Accessible Splits, Reduced Motion & Static First Frame

- **Preserve Unsplit Accessible Names**: When splitting headlines into word/character `<span>` nodes for staggered reveals, set an explicit `aria-label` on the heading (or `sr-only` text) with `aria-hidden="true"` on visual fragments so screen readers never spell letters one by one.
- **Reduced Motion Parity**: Under `prefers-reduced-motion: reduce` (e.g., `gsap.matchMedia()`), skip scrubbed scroll/translate entrance delays and reveal content immediately at final crisp opacity/position.
- **Complete Static First Frame**: Render above-the-fold typography, hero media, and primary CTAs cleanly before/without JS hydration or WebGL initialization so progressive failure never leaves a blank hero (`opacity: 0` trap).
- **Dynamic Escalation**: If deep GSAP/Lenis patterns are needed, consult Context7 (`ctx7` via `pnpm dlx` / `bunx` / `npx` / `yarn dlx`) or local `gsap-*` skills when installed.

## 3. Studio Visual Self-Critique Gate (`1440px` + `375px`)

When a browser runtime exists (`agent-browser`, Playwright, or browser subagent), never sign off on first render:
1. Capture rendered screenshots at **Desktop (`1440px`)** and **Mobile (`375px`)** plus inspect scroll/entrance smoothness under **`4x` CPU throttle** (and `prefers-reduced-motion: reduce`).
2. Audit visibly for clipped `> 48px` headline descenders, `dvh` above-the-fold framing, cramped section rhythm (`~120px` desktop / `~60px` mobile target on editorial bands), contrast against photography/gradients, and alignment glitches.
3. Fix visual defects iteratively before closing; if no headless browser/subagent runtime exists, explicitly report **`Visual screenshot QA at 1440px/375px Unverified at Runtime`** rather than assuming layout accuracy.
