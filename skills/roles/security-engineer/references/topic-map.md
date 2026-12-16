# Security Engineer Topic Map (`roadmap.sh`-Audited)

Audited against `roadmap.sh` (*Cyber Security*, *API Security*, *DevSecOps*). 1-line triggers only:

- **Tenant / Resource Endpoints** -> Test *BOLA/IDOR*: verify resource ownership (`WHERE id = $1 AND tenant_id = $2` or RLS) on every read, update, and delete—never trust client-supplied `user_id`/`org_id`.
- **Auth, Tokens & Password Resets** -> Require CSPRNG tokens, hashed token storage, short TTLs, single-use invalidation, rate limiting, and constant-time comparisons.
- **SQL / Template / DOM Rendering** -> Enforce parameterized queries everywhere; never bypass HTML escaping (`@templ.Raw`, `dangerouslySetInnerHTML`, `{@html}`) with untrusted strings.
- **Browser Requests & Mutating Endpoints** -> Enforce CSRF tokens or strict `SameSite` + Origin checks on cookie-authenticated mutations; avoid permissive `CORS` with credentials.
- **URL Fetching / Webhooks / Imports** -> Guard against *SSRF* (block loopback/link-local/private IP ranges, validate DNS resolution), and verify webhook HMAC signatures on raw request bodies.
- **File Uploads** -> Enforce max size, verify content/magic bytes (not just filename), serve user uploads from isolated domains/headers (`Content-Disposition: attachment`), block arbitrary SVG script execution.
- **Secrets & Dependencies** -> Never log tokens/passwords, keep `.env`/keys out of git and client bundles (`PUBLIC_`/`NEXT_PUBLIC_`), run lockfile vulnerability scans in CI.
