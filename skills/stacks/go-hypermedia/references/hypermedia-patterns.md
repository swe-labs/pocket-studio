# Go Hypermedia Implementation Patterns

## 1. Templ Component Organization & Security Guards

- **Pages vs. Partials**: Keep full document shells (`Layout(title string, body templ.Component)`) separate from reusable fragment components (`UserRow`, `InviteForm`), passing typed structs or primitives rather than `*http.Request` or DB handles. Never hand-edit `*_templ.go`; always run `templ generate` before `go test ./...`.
- **Safe URLs, HTML & Handlers**: Remember **`templ.SafeURL(...)` bypasses Templ's automatic `javascript:` sanitizer**—always validate `http://`, `https://`, or single-slash `/` (`!strings.HasPrefix(u, "//")`) *before* wrapping stored URLs. Sanitize rich HTML (`bluemonday.UGCPolicy()`) before `@templ.Raw(...)`. Pass dynamic values via `data-*` attributes and `$el.dataset.*` instead of formatting strings into `templ.ComponentScript.Call` or `@click`.
- **CSP Nonces**: Attach per-request CSP nonces via `r.Context()` in middleware so inline `<script nonce={ nonce }>` tags inside both shells and HTMX fragments pass strict non-`unsafe-inline` policies.

## 2. HTMX Patterns

- **`Vary: HX-Request` Cache Protection**: Whenever the same URL serves a full layout on direct requests and a partial fragment on `HX-Request: true`, set `w.Header().Set("Vary", "HX-Request")` so browser Back-button / proxy caches never display fragments without the layout shell.
- **422 Validation Swap & Decoupling**: Configure `response-targets` (`hx-target-422`) or `htmx:beforeSwap` so `422` responses re-render forms with preserved values and field errors. Use `hx-swap-oob="true"` / `HX-Trigger` for multi-region updates and `HX-Redirect` for auth/navigation switches.
- **CSRF**: Inject CSRF tokens globally once on `<body>` via `hx-headers='{"X-CSRF-Token": "..."}'` or standard hidden inputs.

## 3. Alpine.js Boundary

- Keep `x-data` small and ephemeral (`{ open: false }`); move JSON fetching or server state synchronization back to Go + HTMX/Datastar.
- When strict CSP forbids `'unsafe-eval'`, load Alpine's `@alpinejs/csp` build cleanly.

## 4. Datastar v1 Signals & SSE (`github.com/starfederation/datastar-go/datastar`)

- Bind client state with `data-signals` / `data-bind` and read payloads on the Go server via `datastar.ReadSignals(r, &signals)`.
- Stream authoritative DOM/signal updates over `datastar.NewSSE(w, r)` using **`PatchElements` / `PatchFragmentTempl`** (`datastar-patch-elements`) and **`PatchSignals`** (`datastar-patch-signals`) over `200 OK` SSE—report form/validation errors via SSE signal/element patches rather than dropping the stream with HTTP `422`.
- Never interpolate untrusted inputs into `data-on:*` expressions (use signals cleanly), pass CSRF tokens via `{ headers: { 'X-CSRF-Token': $csrf } }`, add `<html data-nonce="...">` under strict CSP, set `X-Accel-Buffering: no` + `Cache-Control: no-cache, no-transform`, and terminate cleanly on `r.Context().Done()`.
