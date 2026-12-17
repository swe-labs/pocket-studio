# Adversarial Threat Audit Checklist

Use when auditing auth, payments, multi-tenant APIs, uploads, or pre-release readiness:

1. **Auth & Privilege Escalation**: Can a lower-privileged member invite admins, change roles via mass assignment, reuse expired/revoked tokens, or bypass MFA/email verification?
2. **Data Isolation (IDOR / RLS)**: Does changing an ID parameter in URL/body expose another tenant's record? In PostgreSQL RLS, check if views bypass RLS (require `security_invoker = true` where appropriate).
3. **Hypermedia / SSR Traps**: Are `HTMX` / `Templ` / `Svelte` / `React` fragments sanitized before rendering? Can attacker-controlled JSON or markdown inject `<script>` or `hx-*` / `on*` attributes?
4. **Asymmetric CPU / Disk / Memory DoS**: Do multipart/upload routes wrap `r.Body` in hard byte limits (`MaxBytesReader`)? Can unauthenticated inputs trigger O(N) PDF/image rendering, hashing loops, or decompression bombs?
5. **Proxy Trust & Sensitive Caching**: Do IP/rate-limit/audit helpers read the rightmost untrusted hop in `X-Forwarded-For` (never leftmost), verify `X-Forwarded-Host`, fail closed on missing `Origin`/`Referer` for cookie-auth mutations, and emit `Cache-Control: private, no-store` on PII/auth/download responses?
6. **Seeded Defaults & Crypto Hygiene**: Are default credentials absent from auto-run migrations/seeds? Are tokens/secrets generated with CSPRNG (`crypto/rand`, never `math/rand`), enforced to sufficient length (`>= 32` bytes), and free of hardcoded fallback keys?
7. **TOCTOU / Race Conditions**: Can parallel requests bypass invite caps, balance deductions, coupon limits, or single-use token checks?
8. **Abuse & Rate Limits**: Are login, invite, OTP, password-reset, and expensive AI/export/upload endpoints rate-limited and bounded in payload size?
9. **Error Leakage**: Do `500` responses return generic safe IDs to callers while logging full diagnostics only server-side without secrets?
