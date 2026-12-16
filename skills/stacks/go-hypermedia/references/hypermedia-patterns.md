# Go Hypermedia Implementation Patterns

## 1. Templ Component Organization

- **Pages vs. Partials**: Keep full document shells (`Layout(title string, body templ.Component)`) separate from reusable fragment components (`UserRow`, `InviteForm`).
- **Component Props**: Pass explicit typed structs or primitive params into Templ components rather than `*http.Request` or DB handles—components stay pure presentation.
- **Generated Files**: Never hand-edit `*_templ.go`; always re-run `templ generate` (or `go generate ./...`) before `go test`.

## 2. HTMX Patterns

- **422 Validation Swap**: By default HTMX does not swap non-2xx responses. Either configure `htmx.config.responseTarget` / `response-targets` extension or return `422 Unprocessable Entity` with explicit swap config so form errors re-render inline with preserved input values.
- **Cross-Widget Updates**: Prefer `hx-swap-oob="true"` or `HX-Trigger` custom events over tight JS coupling.
- **Full-Page Redirects After Mutation**: Set `HX-Redirect` header for login/logout or major navigation transitions rather than returning broken nested layouts.
- **CSRF**: Inject CSRF tokens globally once on `<body>` via `hx-headers='{"X-CSRF-Token": "..."}'` or standard form hidden inputs.

## 3. Alpine.js Boundary

- Keep `x-data` small and inline (`{ open: false }`).
- If `x-data` starts fetching JSON, caching arrays, or managing server sync, move that flow back to HTMX/Datastar + Go handlers.

## 4. Datastar SSE Boundary

- Treat `data-signals` as the lightweight client signal bridge and drive authoritative updates from Go SSE handlers (`MergeFragments`, `MergeSignals`).
- Keep SSE streams bounded with context cancellation (`r.Context().Done()`) so disconnected tabs clean up goroutines immediately.
