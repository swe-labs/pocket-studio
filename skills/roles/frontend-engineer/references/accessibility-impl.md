# Frontend Accessibility Implementation Checklist

## Semantic Controls First

- Use `<button type="button|submit">` for actions and `<a href>` for navigation—never `<div onclick>`.
- Pair every `<input>`, `<select>`, and `<textarea>` with `<label for="...">` (avoid placeholder-only inputs).
- Maintain single `<h1>` per view with non-skipping heading levels (`h1 -> h2 -> h3`).

## Keyboard & Focus Management

- Ensure every interactive control is reachable via `Tab` and preserves visible `:focus-visible` styling (never `outline: none` without a high-contrast replacement).
- Modals/drawers: trap focus while open, close on `Escape`, and restore focus to the opener button on close.
- Dynamic updates (toast notifications, validation summaries, HTMX/Svelte live updates): use `aria-live="polite"` (or `role="alert"` for urgent errors).
- Respect `@media (prefers-reduced-motion: reduce)` for transitions and animations.
