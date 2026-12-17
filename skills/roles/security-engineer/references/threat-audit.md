# Adversarial Threat Audit Checklist

Use when auditing changes, auth/payment flows, multi-tenant APIs, uploads, CI/IaC configs, or pre-launch readiness:

1. **Auth, OAuth/OIDC, JWT & Client Token Storage**:
   - Can disabled, deleted, or demoted users continue using active sessions, JWTs, or API keys? Can expired, revoked, or single-use invite/reset/OTP tokens be replayed or raced (`TOCTOU`)?
   - Do JWT verifiers pin an explicit `alg` allowlist (blocking `none` and RS/HS key confusion) plus `iss`/`aud`/`exp`? Do OAuth flows enforce `state`, PKCE, and exact `redirect_uri` match?
   - Do login/reset paths execute constant-time dummy password hashes on missing users, and keep tokens out of `localStorage` (`HttpOnly` cookies)?
2. **Access Control, BOLA/IDOR & PostgreSQL RLS / PgBouncer**:
   - Does altering IDs in path, query, JSON, or multipart payloads read or mutate another tenant's data? Are `tenant_id`, actor, price, and quotas derived server-side with mass-assignment protection (`role`, `is_admin`, `tenant_id`)?
   - Are admin/internal routes fail-closed RBAC wrapped? For PostgreSQL RLS: verify non-owner non-`BYPASSRLS` app role, `FORCE ROW LEVEL SECURITY`, `security_invoker = true` views, **both `USING` and `WITH CHECK` policies**, null-safe `current_setting(..., true)`, and **`SET LOCAL` strictly inside transactions** (never session `SET` leaking tenant context across PgBouncer transaction pooling!).
3. **Hypermedia, Client Markup, Parsers & Redirects**:
   - Check `@templ.Raw`, `templ.SafeURL`, `{@html}`, `dangerouslySetInnerHTML`, `DOMPurify` omissions, JS string formatting inside `onclick`/`@click`/`ComponentScript` (`data-*` expected), and raw email HTML (`html.EscapeString`).
   - Verify client/post-login redirect parameters enforce single-slash `/path` (rejecting protocol-relative `//evil.com`), path traversal (`filepath.Rel`/symlink checks), `ZipSlip`, ReDoS, XXE, YAML, and CSV formula injection.
4. **SSRF, Webhooks & Untrusted Storage/Uploads**:
   - Do outbound URL fetchers defend against SSRF via strict domain allowlists or dialer IP validation (blocking loopback, RFC1918, `169.254.0.0/16`, IPv6 local equivalents, DNS rebinding, and redirects)?
   - Do webhooks verify HMAC over exact raw bodies in constant time with replay timestamp windows? Do presigned/multipart uploads enforce `MaxBytesReader`, `Content-Length`, `Content-Type`, and magic bytes; and serve `.svg`/`.html`/`.pdf` from an isolated domain or with `CSP: sandbox` + `Content-Disposition: attachment`?
5. **Idempotency, Money Ledgers & Race Conditions**:
   - Are `Idempotency-Key` records scoped strictly to `(tenant_id, idempotency_key)` with SHA-256 `request_hash` mismatch checks (`422`), preventing global key leaks and payload tampering? Are balance/quota updates atomic (`UPDATE ... WHERE` / sorted-ID lock order, integer minor units)?
6. **Asymmetric CPU / Disk / Memory DoS**:
   - Can unauthenticated or low-cost requests trigger unbounded multipart spills, `O(N)` PDF/image generation, password hashes, deep `OFFSET` scans, slow regexes, or decompression bombs?
7. **Proxy Trust, CSRF & Browser Security Headers**:
   - Do client-IP helpers trust only explicit proxy CIDRs and read the **rightmost untrusted `X-Forwarded-For` hop** (never leftmost)? Is `X-Forwarded-Host` restricted to trusted proxies?
   - Do cookie-authenticated mutations enforce CSRF tokens or fail-closed `Origin` checks (and avoid reflected `CORS: *` with credentials)? Do PII/auth/download responses set `Cache-Control: private, no-store`, and production edges emit staged `HSTS` + baseline `CSP`?
8. **Seeded Defaults, Secrets & Crypto Hygiene**:
   - Are hardcoded default passwords absent from auto-run migrations/seeds? Are CSPRNG tokens (`>= 32` bytes), constant-time comparisons, and fail-fast secret lengths enforced with zero fallback keys?
9. **CI/CD Supply Chain, Containers & IaC**:
   - Do `.dockerignore`/`.gitignore` exclude `.env`/keys/uploads? Are BuildKit secrets (`--mount=type=secret`) used instead of `ARG`/`ENV`, and containers run non-root with `--cap-drop=ALL`, `no-new-privileges`, and no mounted Docker socket?
   - Are GitHub Actions pinned to 40-char commit SHAs (not mutable tags), authenticated via OIDC over static keys, safe against `${{ github.event.* }}` `run:` script injection and untrusted `pull_request_target` checkouts, and free of committed/unencrypted `.tfstate`?
10. **Fail-Open Paths, Audit Logs & Sanitized Errors**:
    - Do errors, timeouts, or verification panics fail closed? Are `500` responses sanitized while auth/admin/billing mutations emit immutable audit logs free of secrets or PII?
