# Production Backend & API Patterns

Load when designing or implementing HTTP APIs, auth/upload/egress boundaries, webhooks, idempotency, rate limits, pagination, or caches.

## 1. Error Contracts & Request Boundaries

- **Consistent Error Envelopes**: Match an existing repo error contract if established; otherwise default new JSON APIs to **RFC 9457 (`application/problem+json`)** (`type`, `title`, `status`, `detail`, `instance`, plus safe `code` and `request_id`). Exempt server-rendered HTML/hypermedia fragments (`skills/stacks/go-hypermedia`). Never expose raw SQL errors, stack traces, or internal file paths.
- **Hard Body Caps & Trusted Proxies**: Enforce request/multipart payload limits (`http.MaxBytesReader`, framework caps) *before* buffering or parsing. Parse `X-Forwarded-For` / `Forwarded` ONLY when the direct TCP peer belongs to configured trusted proxy CIDRs, reading the **rightmost untrusted hop** (never `parts[0]`).
- **Auth, BOLA, SSRF & Uploads**:
  - Never accept `tenant_id`, `user_id`, roles, prices, or billing statuses from request bodies; derive actor/tenant from verified sessions/tokens and price/state from DB records. Enforce resource ownership (`WHERE id = $1 AND tenant_id = $2`) on every read, mutation, and download (BOLA/IDOR defense).
  - Hash passwords with Argon2id/bcrypt and execute dummy hash verification when accounts are missing (timing oracle defense). Store high-entropy opaque session/API/invite tokens as **SHA-256 hashes** verified via constant-time compare, revoking sessions on password/role/status changes.
  - Guard server-side URL fetchers (webhooks, avatars, link previews) against **SSRF** using strict domain allowlists or dialer-level IP checks blocking loopback, RFC1918, link-local (`169.254.169.254`), and IPv6 local equivalents, with HTTP redirects disabled.
  - Verify uploads by server-side **magic bytes** (`512B` sniff), assign random UUID object keys outside webroot, and prevent active execution (reject SVG/HTML or serve attachments via `Content-Security-Policy: sandbox` + `Content-Disposition: attachment`).

## 2. Idempotency & Webhooks

- **Stripe-Grade Idempotency State Machine**: Support `Idempotency-Key` on retried mutations (`POST`/`PATCH`, billing, invites, orders) scoped strictly by **`(tenant_id, idempotency_key)`** with a normalized SHA-256 `request_hash` and bounded TTL (`24h`–`30d`). Handle three states via RFC 9457:
  - Atomic claim still in flight -> `409 Conflict`
  - Completed key reused with a *different* `request_hash` -> `422 Unprocessable Entity`
  - Completed key with matching hash -> replay cached status & body (including deterministic `4xx`/`5xx` domain failures; **never** cache pre-execution `401`/`429` responses)
- **Webhooks (Inbound & Outbound)**: Verify inbound HMAC signatures over the exact **raw request body** with constant-time compare (`hmac.Equal` / `timingSafeEqual`), check replay timestamps (`<= 5m`), ACK `2xx` fast, and dedup async processing. Sign outbound payloads, bound HTTP timeouts, and dispatch via outbox + DLQ.

## 3. Rate Limiting, Pagination & Cache Safety

- **Throttling & Fail-Open vs. Fail-Closed**: Enforce per-IP/user/tenant limits emitting IETF **`RateLimit-Limit` / `RateLimit-Remaining` / `RateLimit-Reset`** headers plus `Retry-After` on `429 Too Many Requests`. Run distributed checks atomically in Redis Lua (using Redis `TIME`, or token leasing under hot keys). **Fail-Closed** (or fall back to local limiter) on login/OTP/password-reset/billing; **Fail-Open** with alerting on non-critical public reads.
- **Bounded Keyset Pagination**: Ban unbounded `SELECT` queries; cap `limit` (`max_limit <= 100`). Prefer composite-indexed keyset cursors (`(created_at, id)`); validate/sign opaque cursor tokens and whitelist sort fields (never interpolate user input into `ORDER BY`).
- **Cache Failure Guards & Eviction Split**: Protect DBs against **Cache Stampedes** (`singleflight`/request coalescing or lease locks) and **Cache Penetration** (short-TTL negative caching for missing keys). Strictly separate volatile cache instances (`allkeys-lru`) from sessions, rate limits, locks, and queues (`noeviction`).
