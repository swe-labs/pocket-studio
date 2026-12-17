# Adversarial Threat Audit Checklist

Use when auditing changes, auth/payment flows, multi-tenant APIs, uploads, or pre-launch readiness:

1. **Auth, OAuth/JWT & Session Lifecycle**:
   - Can a disabled, deleted, or demoted user still use existing sessions, JWTs, or API keys?
   - Can expired, revoked, or already-used invite/reset/OTP tokens be replayed or raced (`TOCTOU`)?
   - Are JWTs verified with an explicit `alg` allowlist (never `none`), `iss`/`aud`/`exp`, and strong keys; are OAuth flows protected with `state` + PKCE?
2. **Access Control & Data Isolation (IDOR / BOLA / RLS)**:
   - Does altering an ID in path, query, JSON, or multipart payload expose or mutate another tenant's record?
   - Are all admin/internal routes wrapped in fail-closed RBAC middleware? Do PostgreSQL views respect caller RLS (`security_invoker = true`)?
   - Are struct/ORM bindings protected against mass assignment (`role`, `is_admin`, `tenant_id`, `verified_at`)?
3. **Hypermedia, SSR, Parsers & Injection**:
   - Are `HTMX` / `Templ` / `Svelte` / `React` fragments escaped by default? Check `@templ.Raw`, `templ.SafeURL`, single-quoted JS interpolation (`onclick`/`@click`), `{@html}`, `dangerouslySetInnerHTML`, and email HTML bodies (`html.EscapeString`).
   - Do file paths check containment (`filepath.Rel` / symlink checks) and archive extractors prevent `ZipSlip` (`../`)? Do regexes/XML/YAML/CSV parsers avoid ReDoS, XXE, and formula injection?
4. **Uploads & Untrusted Storage**:
   - Do presigned uploads enforce exact `Content-Length`, `Content-Type`, and server-side magic-byte checks before activation?
   - Are uploaded files (especially `.svg`, `.html`, `.pdf`) served from an isolated domain or forced with `Content-Security-Policy: sandbox` and `Content-Disposition: attachment`?
5. **Asymmetric CPU / Disk / Memory DoS**:
   - Do multipart/upload routes wrap `r.Body` in hard byte limits (`MaxBytesReader`) before `ParseMultipartForm`?
   - Can unauthenticated inputs trigger O(N) PDF/image rendering, password hashing, expensive queries, or decompression bombs?
6. **Proxy Trust, Headers & Sensitive Caching**:
   - Do IP/rate-limit/audit helpers read the rightmost untrusted hop in `X-Forwarded-For` (never leftmost client-spoofable entry) and validate `X-Forwarded-Host` against trusted proxies?
   - Do cookie-authenticated mutations verify CSRF tokens or fail closed when `Origin`/`Referer` are missing?
   - Do PII/auth/download/verification responses emit `Cache-Control: private, no-store`, and production routes emit `HSTS` + baseline `CSP`?
7. **Seeded Defaults, Secrets & Crypto Hygiene**:
   - Are hardcoded default passwords absent from auto-run migrations/seeds?
   - Are tokens generated via CSPRNG (`crypto/rand`, never `math/rand`), verified in constant time, enforced to safe secret lengths (`>= 32` bytes), and free of hardcoded fallback keys?
8. **CI/CD, Containers & Supply Chain**:
   - Are `.dockerignore` and `.gitignore` excluding `.env`, keys, and local uploads/artifacts? Are containers running as non-root with pinned bases?
   - Are CI workflows protected against untrusted `pull_request_target` execution, unpinned third-party Actions, and excessive `GITHUB_TOKEN` scopes?
9. **TOCTOU, Race Conditions & Rate Limits**:
   - Can concurrent requests bypass invite caps, balance deductions, coupon limits, or login/OTP/public-POST throttling?
10. **Fail-Open Errors & Audit Logging**:
    - Do timeouts, panics, or error paths fail closed rather than granting access? Are `500` responses sanitized while auth/admin/billing mutations emit tamper-evident audit logs free of secrets?
