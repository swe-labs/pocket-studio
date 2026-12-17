# OpenAPI 3.1, Backend Contracts & `/llms.txt` Docs

Load ONLY when documenting HTTP/REST/webhook APIs, SDKs, or `/llms.txt` agent indexes.

## 1. OpenAPI 3.1 & Contract-Synced API Docs

- **Single Source of Truth**: Derive or validate reference docs directly against existing OpenAPI 3.1 (`openapi.yaml`/`json`) or verified handler schemas—never hand-maintain diverging field lists (`Docs-with-Code`).
- **Production Endpoint Coverage**: Document auth scopes, **`Idempotency-Key`** retry semantics (`409` in-flight / `422` payload mismatch), keyset cursor pagination params, **IETF `RateLimit-*` + `Retry-After`** throttling headers, and **RFC 9457 (`application/problem+json`)** error catalogs (`type`, `status`, `code`, `detail`).
- **Webhooks & Reproducible `curl`**: Document event payload schemas, raw-body HMAC-SHA256 verification headers + replay windows, retry/DLQ schedules, and sanitized copy-pasteable `curl`/SDK snippets.

## 2. Lean `/llms.txt` Indexing (`llmstxt.org`)

- Place `/llms.txt` at site root with `# <Project Name>`, a concise `> Summary` blockquote, and grouped `## Sections` linking directly to clean `.md` documentation files (quickstart, architecture, OpenAPI spec, key guides)—avoid forcing AI agents through giant unindexed HTML dumps or multi-megabyte monolithic text blobs.
