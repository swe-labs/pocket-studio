# Design System & W3C DTCG Token Specification

Load when creating/auditing design tokens, typography/elevation scales, or UI component contracts.

## 1. Token Hierarchy (W3C DTCG Aligned — Never Hardcode Raw Values)

1. **Primitive Tokens**: Raw palette scales (OKLCH/hex), font families, spacing (`4px` grid), radii, motion durations.
2. **Semantic Tokens**: Intent-mapped aliases across explicit **light, dark, and `forced-colors` modes** (never invert palettes blindly): `surface-base`, `surface-elevated`, `text-primary`, `text-muted`, `border-subtle`, `accent-primary`, `status-success/warning/error`, `focus-ring`.
3. **Component Tokens**: Isolated overrides only when necessary (e.g., `btn-height-md`).
4. **Scale Discipline**: Use fluid `clamp()` display scales, **`font-variant-numeric: tabular-nums`** for money/counts/tables, documented **z-index tiers** (`base -> sticky -> dropdown -> modal -> toast`), and explicit compact vs. editorial density.

## 2. Component Spec Contract

Document every new/refactored component without writing framework CSS code:
- **Purpose & Variants**: (e.g., `primary`, `secondary`, `ghost`, `destructive`)
- **Required Interactive & Async States**: `default`, `hover`, `focus-visible`, `active`, `disabled`, `loading` (matched-dimension zero-CLS skeleton/spinner), `empty`, `error`
- **Responsiveness & i18n**: Mobile (`320px+`) vs. container adaptation, wrapping/truncation (`min-w-0`), and `+30%` text expansion tolerance
- **A11y Contract**: Role, accessible name, keyboard keys (`Enter`/`Space`/`Escape`/arrows), ARIA live feedback, and focus restoration target
