---
name: go-hypermedia
description: Use when building or refactoring Go web applications that use Templ, HTMX, Alpine.js, or Datastar for server-driven HTML fragments and SSE hypermedia. Do NOT use for SPA React/Next.js/SvelteKit apps or pure backend JSON/gRPC APIs with no HTML rendering.
license: Apache-2.0
metadata:
  project: pocket-studio
  category: stack
  version: "0.1.0"
---

# Go Hypermedia Stack (Go + Templ + HTMX + Alpine.js + Datastar)

Keep HTML rendering, domain state, and authorization on the Go server. Prevent client-side SPA/JSON bloat from leaking into server-driven hypermedia applications.

## Core Boundary Rules

1. **Server Owns State**: Render typed `templ.Component` fragments directly from Go HTTP handlers. Never introduce client-side routers, Redux-style stores, or JSON-to-DOM template duplication unless an explicit public JSON API is required.
2. **Choose One Reactive Pattern per Interaction**:
   - **HTMX**: Use for declarative HTML fragment swaps (`hx-get`, `hx-post`, `hx-target`, `hx-swap`), out-of-band multi-region updates (`hx-swap-oob`), and URL history (`hx-push-url`).
   - **Alpine.js**: Use *only* for ephemeral local UI state (dropdown toggles, tabs, modal focus, copy buttons). Never mirror database entities inside `x-data`.
   - **Datastar**: Use when reactive signals + Server-Sent Events (`data-signals`, SSE fragment/signal merges) handle live multi-part updates cleanly—do not stack redundant HTMX + Alpine abstractions on top of Datastar for the same interaction.
3. **Full Shell vs. Fragment Detection**: Check `HX-Request` (or Datastar SSE request headers) so full page loads render the layout shell and partial requests return only the updated component.
4. **Validation & Error Swaps**: Return explicit inline validation HTML fragments on errors; configure HTMX error/422 swap handling intentionally so validation errors actually render in the UI.
5. **Security Hygiene**: Rely on Templ's contextual auto-escaping (`@templ.Raw` forbidden on user input), enforce CSRF protection on state-changing requests, and scope auth checks inside Go handlers/middleware before rendering fragments.

## Dynamic Upstream References & Verification

- For latest syntax/APIs, search targeted sections of `https://templ.guide/llms.md` (do not dump the ~60k-token file whole), `https://htmx.org`, or `https://data-star.dev` (or Context7).
- For deep Go concurrency, testing, or idiomatic Go rules, prompt the user before running `npx skills use samber/cc-skills-golang@golang-code-style` (or `@golang-testing`, `@golang-error-handling`).
- Deep fragment/SSE patterns -> [references/hypermedia-patterns.md](./references/hypermedia-patterns.md)
- Always run `templ generate` followed by `go test ./...` after `.templ` changes.
