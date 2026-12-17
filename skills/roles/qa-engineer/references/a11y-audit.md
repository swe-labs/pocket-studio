# Runtime Accessibility Audit Checklist (WCAG 2.2 AA)

Run on every UI feature or frontend change (via browser subagent/Playwright when available, or static DOM/component tests + explicit disclosure when headless):

1. **Automated + Manual Split**: Run `@axe-core/playwright` (`wcag2a`, `wcag2aa`, `wcag22aa`) when Playwright is available, explicitly pairing it with keyboard/manual sweeps (automation catches ~30–50% of WCAG criteria; reading order, focus occlusion, and cognitive flow require interactive checks).
2. **Keyboard Sweep & `2.4.11` Focus Not Obscured**: Reach every control with `Tab`/`Shift+Tab`, activate via `Enter`/`Space`, verify high-contrast `:focus-visible` outlines, and confirm sticky headers, floating chat bubbles, or banners never hide focused elements.
3. **Modals (`inert`) & Pre-Mounted Live Errors**: Open modals/drawers and confirm background DOM is unreachable (`<dialog>` / `inert`), `Escape` dismisses with opener focus return, and invalid submissions announce cleanly via pre-mounted `aria-live="polite"` / `role="alert"` (`aria-describedby`) while preserving inputs.
4. **Targets (`2.5.8`), Drag Alternatives (`2.5.7`) & Flows (`3.3.7` / `3.3.8`)**: Confirm `>= 24×24 CSS px` interactive hit targets, visible single-pointer click controls (`Up`/`Down`/buttons) on any draggable/slider widget, allowed password `paste` (`3.3.8`), and carried-forward multi-step form data (`3.3.7`).
5. **Semantics, `320px` Reflow (`1.4.10`) & Motion**: Verify single `<h1>`, sequential headings, `<label>` pairs, `<button>` vs. `<a>` semantics, zero horizontal overflow (`scrollWidth <= innerWidth`) at both `320px`/`375px` mobile and `1280px` desktop widths, and `prefers-reduced-motion` support.
