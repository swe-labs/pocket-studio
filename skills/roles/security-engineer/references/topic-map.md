# Security Engineer Topic Map (OWASP 2025 / ASVS 5.0 / STRIDE-Audited)

Audited against `roadmap.sh` (*Cyber Security*, *API Security*, *DevSecOps*), OWASP Top 10 (2025), OWASP API Top 10, OWASP ASVS 5.0, OWASP LLM/Agentic Top 10, and STRIDE. 1-line triggers only:

- **Pre-Code Architecture / New Surface** -> Run **STRIDE** across trust boundaries; define fail-closed assumptions before code ships.
- **Tenant Endpoints & PostgreSQL RLS (`A01` / `API1`)** -> Test BOLA/IDOR, mass assignment, `FORCE ROW LEVEL SECURITY`, `security_invoker`, `WITH CHECK`, and `SET LOCAL` inside TX (PgBouncer safe) -> [threat-audit.md](./threat-audit.md).
- **Auth, Tokens, OAuth/JWT & Storage (`A07` / `API2`)** -> CSPRNG/SHA-256 tokens, session revocation, JWT `alg`/key-confusion checks, OAuth `state`+PKCE+exact `redirect_uri`, Argon2id dummy hash, zero `localStorage` tokens -> [threat-audit.md](./threat-audit.md).
- **Injection, Markup, Redirects & Parsers (`A05`)** -> Parameterized SQL, `data-*` JS handlers, `DOMPurify`, `/path`-only redirects blocking `//host`, `filepath.Rel`/`ZipSlip`, ReDoS/XXE -> [threat-audit.md](./threat-audit.md).
- **Idempotency & Ledgers (`API4` / `API6`)** -> `(tenant_id, idempotency_key)` + `request_hash` (`422`), atomic `UPDATE ... WHERE`, integer minor units, sorted-ID locking -> [threat-audit.md](./threat-audit.md).
- **SSRF, Webhooks & Uploads (`A01` / `API7`)** -> Dialer IP SSRF blocks + no redirects; raw-body HMAC + replay window; `MaxBytesReader`, magic bytes, sandboxed `.svg`/`.html`/`.pdf` -> [threat-audit.md](./threat-audit.md).
- **Proxy Trust, CSRF & Headers (`A02`)** -> Rightmost untrusted `X-Forwarded-For` from proxy CIDRs, CSRF/`Origin` fail-closed, `no-store` on PII, staged `HSTS`+`CSP` -> [threat-audit.md](./threat-audit.md).
- **CI/CD, Containers & IaC (`A03` / `A08`)** -> 40-char Action SHAs, OIDC, `${{ github.event.* }}` `env:` binding, safe `pull_request_target`, BuildKit `--mount=type=secret`, `--cap-drop=ALL`, locked encrypted `.tfstate` -> [threat-audit.md](./threat-audit.md).
- **AI / LLM & Agentic Boundaries (`LLM01–10`)** -> Indirect prompt injection isolation, `tenant_id`-filtered RAG, schema validation + HITL on destructive tools, output sanitization, token caps -> [ai-and-llm-security.md](./ai-and-llm-security.md).

## Intentionally Out of Scope (Corporate / Non-Code Tasks)

Do not bloat coding sessions with SOC 2 / ISO 27001 compliance questionnaires, HR/MDM policy writing, physical security, or unauthorized live testing against deployed external production hosts.
