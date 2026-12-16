# Accessibility Design Specification (WCAG 2.2 AA Built-In)

Accessibility is part of the design spec—not an optional post-launch patch.

## Mandatory Spec Checks

1. **Color & Contrast**: Text `>= 4.5:1` (`>= 3:1` for large text `18pt+` / `14pt bold+` and UI icons/borders); never convey state by color alone (pair with icon, label, or pattern).
2. **Focus & Keyboard Flow**: Specify visible `:focus-visible` rings, logical Tab order, `Escape` dismissal on modals/popovers, and focus restoration back to the trigger element on close.
3. **Touch & Hit Targets**: Minimum `24×24 CSS px` (WCAG 2.2 AA), targeting `44×44 px` for primary touch actions with adequate spacing.
4. **Forms & Errors**: Every input has a persistent visible `<label>` (never placeholder-only); errors describe the problem and fix clearly near the field.
5. **Motion & Cognitive Load**: Respect `prefers-reduced-motion`, avoid auto-playing distraction, and allow users to pause/dismiss dynamic updates.
