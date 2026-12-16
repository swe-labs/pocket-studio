# Runtime Accessibility Audit Checklist (QA)

Run on every UI feature or frontend change (via browser MCP when available, or static DOM/component tests + explicit disclosure when headless):

1. **Keyboard-Only Smoke Pass**: Reach every interactive element using `Tab` / `Shift+Tab`, activate with `Enter`/`Space`, and confirm visible `:focus-visible` indicator at every stop.
2. **Focus Traps & Dialogs**: Open modals/drawers, verify `Tab` stays inside, press `Escape` to close, and confirm focus returns to the trigger button.
3. **Forms & Live Errors**: Submit invalid forms—verify error messages link via `aria-describedby` or live region (`role="alert"` / `aria-live="polite"`) and user input is preserved.
4. **Landmarks & Semantics**: Verify one `<h1>`, logical headings, labeled inputs, `<button>` vs `<a>` semantics, and no unlabeled icon-only buttons.
5. **Viewport & Motion**: Check `375px` mobile and desktop widths for horizontal overflow (`scrollWidth <= innerWidth`) and confirm animations honor `prefers-reduced-motion`.
