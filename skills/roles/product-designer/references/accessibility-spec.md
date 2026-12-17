# Accessibility Design Specification (WCAG 2.2 AA Built-In)

Accessibility is part of the design spec—never a post-launch patch. Target full **WCAG 2.2 AA** compliance:

## Mandatory Spec Checks

1. **Color Contrast & Non-Color Cues**: Text `>= 4.5:1` (`>= 3:1` for large text `18pt+`/`14pt bold+` and UI icons/borders); never convey error, status, or diff meaning by color alone (pair with icon, label, or pattern).
2. **Focus Visibility & `2.4.11` Focus Not Obscured**: Specify high-contrast `:focus-visible` rings, logical Tab order, `Escape` dismissal on overlays, focus return to trigger on close, and ensure sticky headers, floating chat bubbles, cookie bars, and sticky footers never conceal focused elements (`scroll-padding` specs).
3. **Hit Targets (`2.5.8`) & Dragging Alternatives (`2.5.7`)**: Interactive targets `>= 24×24 CSS px` minimum (`44×44 px` primary touch targets with spacing). Every drag-and-drop, reorder, or slider gesture MUST include a visible single-pointer click/button alternative (`Up`/`Down`, steppers, menu moves).
4. **Forms, Auth & Consistency (`3.3.7`, `3.3.8`, `3.2.6`)**: Every field has a persistent visible `<label>` (never placeholder-only); errors identify the field and fix; **Redundant Entry (`3.3.7`)** carries previously typed flow data forward; **Accessible Auth (`3.3.8`)** allows password pasting, password managers, passkeys, or SSO without cognitive-puzzle CAPTCHAs; **Consistent Help (`3.2.6`)** anchors help/support links consistently.
5. **Reflow (`1.4.10`), Motion & Live Regions**: Layouts reflow cleanly down to `320px` width without horizontal scroll on prose; respect `prefers-reduced-motion`; declare ARIA live intent (`polite` status vs. `assertive` critical alerts) for toasts/async errors.
