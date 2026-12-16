# Adversarial Threat Audit Checklist

Use when auditing auth, payments, multi-tenant APIs, uploads, or pre-release readiness:

1. **Auth & Privilege Escalation**: Can a lower-privileged member invite admins, change roles via mass assignment, reuse expired/revoked tokens, or bypass MFA/email verification?
2. **Data Isolation (IDOR / RLS)**: Does changing an ID parameter in URL/body expose another tenant's record? In PostgreSQL RLS, check if views bypass RLS (require `security_invoker = true` where appropriate).
3. **Hypermedia / SSR Traps**: Are `HTMX` / `Templ` / `Svelte` / `React` fragments sanitized before rendering? Can attacker-controlled JSON or markdown inject `<script>` or `hx-*` / `on*` attributes?
4. **Abuse & Rate Limits**: Are login, invite, OTP, password-reset, and expensive AI/export endpoints rate-limited and bounded in payload size?
5. **Error Leakage**: Do `500` responses return generic safe IDs to callers while logging full diagnostics only server-side without secrets?
