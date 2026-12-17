# Frontend Accessibility Implementation Checklist (WCAG 2.2 + WAI-ARIA APG)

Load when building or reviewing UI markup, custom widgets, modals, forms, or keyboard navigation.

## 1. Semantic Controls & WCAG 2.2 Rules

- Prefer native `<button type="button|submit">`, `<a href>`, `<dialog>`, and `<label for="...">` before custom `div` + ARIA (never placeholder-only inputs or clickable `div`s).
- Keep a single `<h1>` per page with sequential headings (`h1 -> h2 -> h3`).
- **Accessible Auth (`3.3.8`)**: Never block `paste` or password managers in password fields; support passkeys/SSO flows cleanly.
- **Single-Pointer Alternatives (`2.5.7`) & Targets (`2.5.8`)**: Always pair drag-and-drop/slider gestures with visible click buttons (`Up`/`Down`, steppers, menu actions); ensure interactive hit targets are `>= 24×24 CSS px` (`44×44 px` for primary touch actions).

## 2. Focus, WAI-ARIA APG Patterns & Live Regions

- **Focus Visibility & `2.4.11` Clearance**: Preserve high-contrast `:focus-visible` outlines and set **`scroll-margin-top`** greater than sticky headers/toolbars so keyboard focus never hides behind fixed chrome.
- **Modals & Drawers**: Use native `<dialog>.showModal()` or set HTML **`inert`** on background wrappers (preferred over fragile `aria-hidden` hacks), trap focus, close on `Escape`, and restore focus to the triggering element on close.
- **Composite Widgets (APG)**: Implement **roving `tabindex`** (`0` on active item, `-1` on siblings, arrow-key moves) for tabs, menus, toolbars, and radio groups, or **`aria-activedescendant`** (+ programmatic scroll-into-view) on comboboxes/autocomplete listboxes.
- **Live Regions & Motion**: Pre-mount an empty `aria-live="polite"` (or `role="alert"` for urgent errors) container in the initial DOM *before* injecting dynamic status/validation messages so screen readers reliably announce updates; honor `@media (prefers-reduced-motion: reduce)`.
