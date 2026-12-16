# Design System & Token Specification

## Token Hierarchy (Never Hardcode Raw Values in Components)

1. **Primitive Tokens**: Raw palette scales, font families, spacing steps (`4px` base grid), radii.
2. **Semantic Tokens**: Intent-mapped aliases (`surface-primary`, `surface-elevated`, `text-primary`, `text-muted`, `border-subtle`, `accent-primary`, `status-error`).
3. **Component Tokens**: Only when a component needs an isolated override (e.g., `btn-height-md`).

## Component Spec Checklist

For each new component, document:
- **Purpose & Variants**: (e.g., `primary`, `secondary`, `ghost`, `destructive`)
- **Required States**: `default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `error`
- **Responsiveness**: Mobile vs. desktop layout, overflow/truncation behavior (`min-w-0`, wrapping)
- **A11y Contract**: Keyboard interaction (`Enter`/`Space`/`Escape`/arrows), role, accessible name, focus trap rules
