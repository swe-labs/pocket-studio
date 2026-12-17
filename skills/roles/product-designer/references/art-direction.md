# Creative Art Direction, Anti-Slop & Asset Honesty Playbook

Load **ONLY** for brand sites, marketing/landing pages, product launches, portfolios, or requests asking for editorial/studio-grade visual craft. Skip on internal dashboards, admin CRUD, and standard form utilities.

## 1. Pre-Code Visual Thesis (5 Lines Max Before Wireframes)

Commit to one cohesive aesthetic thesis before designing screens—no raw CSS/JS code:
1. **Hero Blueprint**: Pick one committed focal structure (*asymmetric editorial split*, *full-bleed kinetic stage*, *typographic poster*, or *product artifact showcase*) anchored inside the initial desktop/mobile viewport.
2. **Typography Pairing**: Pair a deliberate display family with a legible body family; specify descender-safe line-height (`>= 1.05–1.15`) and negative tracking budgets on `> 48px` display headlines so tails (`g`, `j`, `p`, `q`, `y`) never clip.
3. **Named Palette (`4–6` Values)**: Define surface, elevated surface, primary/muted ink, accent, and hairline border in OKLCH/hex—never rainbow clutter or ungrounded neon glows.
4. **Section Rhythm**: Specify deliberate breathing room (`~100–140px` vertical desktop cadence, `~56–72px` mobile) and asymmetric cadence shifts between adjacent bands.
5. **Signature Interaction + Rejected Pattern**: Name the *one* domain-authentic motion/scroll signature and explicitly state which cliché pattern is being rejected.

## 2. Named "AI Slop" Bans (Brand & Launch Surfaces)

- Never default to unconfigured `Inter`/system-UI SaaS shells with purple/cyan blur blobs behind centered hero text.
- Never apply single-word italic or accent-color highlighting inside every headline.
- Never stack tracked ALL-CAPS eyebrow pills above every section heading.
- Never repeat identical 3-column icon-on-top cards across consecutive bands or insert `"01 / 02 / 03"` filler pillars.
- Never fabricate placeholder testimonials (made-up names/initials, fake avatars) or fake customer logo walls.
- Apply the prose clichés/anti-slop bans in [ux-copy-and-critique.md](./ux-copy-and-critique.md) to all hero headlines and narrative sections (*no hype verbs, fake contrast tropes, or throat-clearing intros*).

## 3. Honest Media & Asset Rules

- Specify curated photography, product screenshots, or commissioned brand visuals with explicit `aspect-ratio`, crop focal point (`object-position`), `AVIF`/`WebP` optimization targets, and meaningful alt text.
- Reserve icon libraries (`Lucide` / `Iconify`) strictly for compact UI chrome/controls—never blow UI icons up into decorative hero art.
- **Ban model-drawn SVG illustrations** (characters, scenes, pseudo-isometric diagrams) as substitutes for real art or WebGL/shader stages.
- For deeper one-off brand exploration, prompt the user before escalating via `skills use` (`anthropics/skills@frontend-design`).
