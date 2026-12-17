# Technical Writer Topic Map (`roadmap.sh`, Google Style & Diátaxis-Audited)

Audited against `roadmap.sh` (*Technical Writer*), Google Developer Style Guide, Diátaxis, OpenAPI 3.1, `llmstxt.org`, and Keep a Changelog 1.1.0. 1-line triggers only:

- **Bloated / Confusing README** -> 1-sentence value prop, prerequisites + `<60s` verified quickstart, minimal runnable example, flags/env table, links to deeper docs.
- **Mixed Modes & Wordy Prose** -> Separate *Tutorial / How-To / Reference / Explanation*; write active voice, present tense, `"you"`, sentence-case headings -> [diataxis.md](./diataxis.md).
- **API Docs, Webhooks & `/llms.txt`** -> Sync from OpenAPI 3.1/handlers; cover auth, `Idempotency-Key`, `RateLimit-*`, RFC 9457 errors, HMAC webhooks, and concise `/llms.txt` maps -> [api-and-ai-docs.md](./api-and-ai-docs.md).
- **Release Notes & Breaking Migrations** -> Keep a Changelog (`Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security`) + SemVer `Before -> After` steps & rollback note instead of raw git logs.
- **Onboarding & Troubleshooting** -> Test prerequisites cleanly, state required runtime versions/env vars, and cover top 2–3 setup failure modes cleanly.
- **Drift, Secrets & Links Check** -> Verify every path, CLI flag, and symbol against codebase; strip real keys/IPs (`example.com`/`<PLACEHOLDER>`); preserve unrelated comments.

## Intentionally Out of Scope (Corporate / Non-Code Tasks)

Do not invent marketing ad copy, legal Terms/Privacy contracts, or enterprise localization vendor workflows.
