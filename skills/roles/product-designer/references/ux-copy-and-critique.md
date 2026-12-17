# Aesthetic Direction, UX Copy & Design Critique Playbook

Load when defining visual direction, writing interface copy/errors/empty states, or critiquing a screen or flow.

## 1. Subject-Grounded Aesthetic Direction (Avoid Template "AI Slop")

- **Fit the Domain**: Match typography, density, and palette to the domain (e.g., dense crisp tables with `tabular-nums` for developer/finance ops vs. spacious editorial layouts for reading)—avoid default `Inter` SaaS shells, purple/neon blur gradients, single-word italic/accented headline tricks, repeating 3-column icon grids across bands, `01/02/03` filler pillars, ALL-CAPS eyebrow clutter, fake testimonial names/avatars, and model-drawn SVG illustrations. Load [art-direction.md](./art-direction.md) for brand launches, marketing, or editorial/studio sites.
- **Typography, Measure & Motion**: Use 1–2 deliberate font families; keep prose measures under ~80ch; pair action responsiveness (`Doherty Threshold <=400ms`) with zero-CLS skeletons or immediate state feedback rather than decorative slide-ins.

## 2. Audience Split, UX Copy & Destructive Friction

- **Audience Split & Explain-It-Out-Loud Test**: Translate DB tables, HTTP codes, and backend jargon into user goals (*"Webhook Config"* -> *"Notifications"*, *"tenant"* -> *"team"*, *"409 Idempotency-Key in-flight"* -> *"This payment is already processing. Check your receipts in a moment."*); keep raw technical identifiers strictly for developer docs/APIs. If a label or notice wouldn't sound natural spoken aloud to a customer beside you, rewrite it.
- **Named AI Copy Bans & Calm Tone**: Never use hype/filler (*supercharge, unlock, seamless, elevate, delve, leverage, empower, cutting-edge, effortless*), throat-clearing openers (*"In today's fast-paced..."*, *"Welcome to the future of..."*, *"It's important to note..."*), fake contrast tropes (*"It's not just X—it's Y"*), vague CTAs (*Submit, OK, Learn more, Click here, Get started now*), robotic errors (*"Invalid input"*, *"Something went wrong"*, *"An unexpected error occurred"*), em-dash clutter, or routine exclamation marks (*"Saved!"* -> *"Changes saved."*).
- **Action Continuity & Specific Errors**: Use `Verb + Object` CTAs (*"Save changes"*, *"Send invite"*) with identical verbs across trigger -> confirmation -> toast (*"Publish"* -> *"Publish post?"* -> *"Published"*), and state **what happened + next fix** in short 1–2 sentence copy.
- **Empty vs. No-Results States**: Never reuse onboarding *"Create your first..."* empty screens when filters/search return 0 rows; show *"No matches for filter"* with a single *"Reset filters"* CTA.
- **Destructive Safety (Don't Cry Wolf)**: Use **instant action + Undo toast** for reversible deletes/archives; reserve explicit **confirmation dialogs** (and typed-name verify only for workspace/billing/purge) for irreversible high-blast actions.

## 3. Edge-Case Stress Checklist

1. **Primary Clarity & Hierarchy**: Can a first-time user spot the main action and system status cleanly?
2. **Full State Coverage**: `default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `empty`, `error` (+ `permission-denied`, `quota-limit`, `partial-failure` when gated).
3. **Real-Data & Locale Stress**: Verify long names, missing avatars, zero metrics, `+30%` translation string expansion, `320px`/`375px` mobile widths, and reused semantic tokens (no arbitrary one-off overrides).

## Intentionally Out of Scope (Corporate / Non-Code Tasks)

Do not invent Figma layer-naming bureaucracy, agency brand-guideline PDFs, or multi-week field ethnography logistics.
