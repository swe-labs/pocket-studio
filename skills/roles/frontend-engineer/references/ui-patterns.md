# Frontend Engineering, API Clients & Security Playbook

Load when implementing interactive views, async fetches, forms, state flows, or client API integration.

## 1. Async Races, API Integration & Error Isolation

- **Cancel Stale Requests & Streams**: Attach `AbortController` (or monotonic request sequence IDs) to live searches, filters, tab switches, route transitions, and SSE/LLM streams (paired with an accessible Stop button); ignore intentional `AbortError` cleanly without error toasts.
- **Clean Up Side Effects**: Tear down timers, `ResizeObserver`/`IntersectionObserver`, WebSockets/SSE, and global listeners on unmount.
- **Match Backend Contracts**: Send unique `Idempotency-Key` headers on retried payment/order/invite submissions; parse RFC 9457 (`application/problem+json` `detail`/`code`) or matched repo envelopes and map technical codes to plain user copy (never echo raw `409`/DB jargon directly to end users); respect `429 Retry-After`; wrap independent dashboard/feature trees in localized **Error Boundaries** with inline Retry.

## 2. Forms, Multi-Step Resilience & Optimistic UI

- **Submit Guards & Persistence**: Prevent double submits while pending, preserve user inputs/multi-step drafts across validation errors and reloads (`3.3.7`), and scroll+focus the first invalid control (`aria-describedby` + `aria-invalid="true"`).
- **Optimistic Rollback & Undo**: Snapshot prior state before optimistic mutations and restore cleanly with an inline Retry action on failure; support instant Undo toasts for reversible deletes and confirmation dialogs for irreversible actions.

## 3. Client Auth, DOM & Redirect Security Hygiene

- **No Secrets in Browser Storage**: Never store session tokens/JWTs in `localStorage` or JS-readable storage—rely on `HttpOnly` cookies + `SameSite`/CSRF tokens.
- **Zero Unsafe Interpolation / Raw HTML**: Pass dynamic values into handlers via `data-*` attributes -> `dataset.*`, never formatted `onclick`/`@click`/`ComponentScript` strings. Sanitize unavoidable rich HTML with **DOMPurify** before `dangerouslySetInnerHTML`/`{@html}`/`v-html`/`@templ.Raw`.
- **Safe URLs & Open-Redirect Defense**: Validate `href`/`src` allow only `http://`, `https://`, or `/` (blocking `javascript:`). Validate `redirect`/`returnUrl` parameters strictly as single-slash internal paths (reject `//evil.com` protocol-relative bypasses).

## 4. State Ownership & Modern Layout Traps

- **State Tiers**: URL search params (shareable filters/sort/tabs) / Server or router cache (remote entities) / Local state (ephemeral UI toggles) / Global store (strict cross-tree state like theme/toasts).
- **Layout & Numeric Precision**: Use semantic design tokens + `font-variant-numeric: tabular-nums` on numbers/money tables, prefer **`dvh` over `100vh`** (prevents mobile keyboard/toolbar jumps), apply `min-w-0` + wrapping on flex/grid children, add `overscroll-behavior: contain` on overlays, and verify down to **`320px` width** (`1.4.10`) without horizontal overflow.
