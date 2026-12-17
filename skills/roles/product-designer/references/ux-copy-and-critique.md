# Aesthetic Direction, UX Copy & Design Critique Playbook

Load when defining visual direction, writing interface copy/errors/empty states, or critiquing a screen or flow.

## 1. Subject-Grounded Aesthetic Direction (Avoid Template "AI Slop")

- **Fit the Domain**: Match typography, density, and palette to the domain (e.g., dense crisp tables with `tabular-nums` for developer/finance ops vs. spacious editorial layouts for reading)—avoid cliché SaaS gradients, repetitive `01/02/03` fluff, and ALL-CAPS eyebrow clutter.
- **Typography, Measure & Motion**: Use 1–2 deliberate font families; keep prose measures under ~80ch; pair action responsiveness (`Doherty Threshold <=400ms`) with zero-CLS skeletons or immediate state feedback rather than decorative slide-ins.

## 2. UX Copy, Empty States & Destructive Friction

- **User Mental Model & Verb Continuity**: Name concepts after user outcomes (*"Notifications"*, not *"Webhook Config"*); use specific active CTAs (*"Save changes"*, *"Send invite"*, never *"OK"* or *"Submit"*) and keep identical verbs across trigger -> confirmation -> toast (*"Publish"* -> *"Publish post?"* -> *"Published"*).
- **Empty vs. No-Results States**: Never reuse onboarding *"Create your first..."* empty screens when filters/search return 0 rows; show *"No matches for filter"* with a single *"Reset filters"* CTA.
- **Destructive Safety (Don't Cry Wolf)**: Use **instant action + Undo toast** for reversible deletes/archives; reserve explicit **confirmation dialogs** (and typed-name verify only for workspace/billing/purge) for irreversible high-blast actions. Explain error cause + next fix clearly in plain language.

## 3. Edge-Case Stress Checklist

1. **Primary Clarity & Hierarchy**: Can a first-time user spot the main action and system status cleanly?
2. **Full State Coverage**: `default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `empty`, `error` (+ `permission-denied`, `quota-limit`, `partial-failure` when gated).
3. **Real-Data & Locale Stress**: Verify long names, missing avatars, zero metrics, `+30%` translation string expansion, `320px`/`375px` mobile widths, and reused semantic tokens (no arbitrary one-off overrides).

## Intentionally Out of Scope (Corporate / Non-Code Tasks)

Do not invent Figma layer-naming bureaucracy, agency brand-guideline PDFs, or multi-week field ethnography logistics.
