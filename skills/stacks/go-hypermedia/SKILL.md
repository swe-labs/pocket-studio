---
name: go-hypermedia
description: Use when building or refactoring Go web applications that use Templ, HTMX, Alpine.js, or Datastar v1 for server-driven HTML fragments and SSE hypermedia. Do NOT use for SPA React/Next.js/SvelteKit apps or pure backend JSON/gRPC APIs with no HTML rendering.
license: Apache-2.0
metadata:
  project: pocket-studio
  category: stack
  version: "1.5.0"
---

# Go Hypermedia Stack (Go + Templ + HTMX + Alpine.js + Datastar)

Keep HTML rendering, domain state, and authorization on the Go server. Prevent client-side SPA/JSON bloat and hypermedia XSS/cache traps from leaking into server-driven apps.

> **Stack Fit Guard**: If the project is a non-Go SPA (React/Svelte/Next) or pure headless JSON/gRPC API without HTML rendering, flag the mismatch and hand off cleanly to `frontend-engineer` / `backend-engineer`.

## Core Boundary Rules

1. **Server Owns State**: Render typed `templ.Component` fragments directly from Go HTTP handlers. Never introduce client-side routers, Redux-style stores, or JSON-to-DOM template duplication unless an explicit public JSON API is needed.
2. **Choose One Reactive Pattern per Interaction**:
   - **HTMX**: Use for declarative HTML fragment swaps (`hx-get`, `hx-post`, `hx-target`, `hx-swap`), out-of-band updates (`hx-swap-oob`), and URL history (`hx-push-url`).
   - **Alpine.js**: Keep *strictly* to ephemeral local UI state (dropdown toggles, tabs, modal focus, copy buttons). Never mirror database entities inside `x-data`.
   - **Datastar v1**: Use when reactive signals (`data-signals`, `data-bind`) + SSE patches (`PatchElements`, `PatchSignals`) handle live multi-part updates cleanly—do not stack redundant HTMX + Alpine on the same Datastar interaction.
3. **Full Shell vs. Fragment & Cache Safety**: Check `HX-Request` or Datastar headers cleanly, and always emit **`Vary: HX-Request`** when one route returns either a full shell or a partial fragment so browser history/CDNs never serve a bare partial on Back navigation.
4. **Validation Swaps**: Configure HTMX `response-targets` / `beforeSwap` explicitly so `422` validation fragments swap into forms cleanly; in Datastar v1, push validation updates via SSE `PatchSignals`/`PatchElements` (`200 OK` SSE) instead of breaking streams with HTTP `422`.
5. **Templ, Alpine & Datastar Security Hygiene**: Never pass untrusted HTML to `@templ.Raw` (`bluemonday` first) or unvalidated DB/user URLs into `templ.SafeURL` (validate `http://`/`https://`/single-`/` scheme first). Never interpolate dynamic strings into `templ.ComponentScript`, `@click`, or `data-on:*` (`data-*` + `$el.dataset.*` or Datastar signals), propagate request CSP nonces (`<html data-nonce="...">` / `r.Context()` / `@alpinejs/csp`), and verify CSRF headers (`X-CSRF-Token`) before processing handlers.

## Dynamic Upstream References & Verification

- Search targeted sections of `https://templ.guide/llms.md` (never ingest the ~60k-token file whole), `https://htmx.org`, or `https://data-star.dev` (or Context7).
- Prompt user before running `skills use` (`pnpm dlx` / `bunx` / `npx` / `yarn dlx`): `samber/cc-skills-golang@golang-code-style` (`@golang-testing`, `@golang-error-handling`).
- Deep fragment, Datastar v1 & CSP/XSS patterns -> [references/hypermedia-patterns.md](./references/hypermedia-patterns.md)
- Always run `templ generate` followed by `go test ./...` after `.templ` changes.
