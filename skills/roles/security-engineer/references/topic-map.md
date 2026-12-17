# Security Engineer Topic Map (OWASP / ASVS / STRIDE-Audited)

Audited against `roadmap.sh` (*Cyber Security*, *API Security*, *DevSecOps*), OWASP Top 10 (2025/2026), OWASP ASVS, and STRIDE. 1-line diagnostic triggers only:

- **Pre-Code Architecture / New Surface** -> Run **STRIDE** (*Spoofing, Tampering, Repudiation, Information Disclosure, DoS, Elevation of Privilege*) across every trust boundary.
- **Tenant / Resource Endpoints (A01)** -> Test *BOLA/IDOR*: verify resource ownership (`WHERE id = $1 AND tenant_id = $2` or Postgres RLS) on every read, write, and delete—never trust client-supplied `user_id`/`org_id`.
- **Auth, Tokens, OAuth/JWT & Lifecycle (A07)** -> Enforce CSPRNG tokens, hashed token storage, short TTLs, single-use invalidation, `alg` allowlists (never `none`), `iss`/`aud`/`exp`/`state`/PKCE validation, and immediate session revocation on role change/delete.
- **Injection, Rendering & Parsers (A05)** -> Enforce parameterized SQL, ban unescaped HTML (`@templ.Raw`, `dangerouslySetInnerHTML`, `{@html}`), block `javascript:` URLs, guard `filepath.Rel` / `ZipSlip` traversal, and check regex ReDoS / XML / YAML parsers.
- **Browser Requests & Mutating Endpoints** -> Require CSRF tokens or strict `SameSite` + fail-closed `Origin` checks on cookie-authenticated mutations; avoid reflected `CORS` `*` with credentials.
- **URL Fetching / Webhooks (SSRF)** -> Block loopback, link-local (`169.254.0.0/16`), and private IP ranges with DNS-rebinding guards; verify webhook HMAC signatures over exact raw bodies + timestamp replay windows.
- **File Uploads & Serving** -> Enforce hard byte limits (`MaxBytesReader`), verify magic bytes (not filename/client MIME), isolate upload origins (`Content-Security-Policy: sandbox`, `Content-Disposition: attachment`), block/sanitize SVGs.
- **Supply Chain, CI/CD & Integrity (A03 / A08)** -> Pin GitHub Actions/base images, minimize `GITHUB_TOKEN`, guard `pull_request_target`, verify lockfiles, check unsafe deserialization/unsigned artifacts.
- **Error Handling & Security Logging (A09 / A10)** -> Ensure error/timeout paths fail closed (`return err/false`), avoid leaking stack traces/internals, emit immutable audit logs on auth/admin/billing mutations without logging tokens or PII.
- **AI / LLM & MCP Integrations** -> Treat retrieved docs, web/DOM text, and user prompts as untrusted data; constrain tool scopes, validate model outputs before SQL/shell/HTML, and bound token/cost quotas.

## Intentionally Out of Scope (Corporate / Non-Code Tasks)

Do not bloat coding sessions with SOC 2 / ISO 27001 compliance questionnaires, HR/MDM policy writing, physical security, or unauthorized live testing against deployed external production hosts.
