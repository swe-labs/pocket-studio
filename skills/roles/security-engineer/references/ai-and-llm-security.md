# AI, LLM, RAG & Agentic Security Audit Checklist

Load ONLY when auditing AI/LLM endpoints, RAG pipelines, MCP tools, or agentic workflows (aligned with OWASP Top 10 for LLM & Agentic Applications).

1. **Indirect Prompt Injection & Untrusted Data Separation (`LLM01` / `ASI01`)**:
   - Are external emails, web DOM/HTML, uploaded PDFs, user prompts, and retrieved RAG chunks cleanly delimited as untrusted data rather than executable instructions?
2. **Cross-Tenant RAG & Embeddings Isolation (`LLM02` / `A01`)**:
   - Do vector searches and hybrid keyword indices enforce caller `tenant_id` and ACL predicates *inside* the retrieval filter before context hits the LLM window?
3. **Excessive Agency & HITL Tool Boundaries (`LLM06` / `ASI02`)**:
   - Are model tool identities scoped to strict least-privilege tokens? Are LLM JSON/tool arguments validated against strict schemas before SQL, shell, or HTTP execution?
   - Do irreversible or external tool actions (sending emails, billing, deletions) require deterministic **Human-in-the-Loop (HITL)** confirmation rather than autonomous execution?
4. **Improper Output Handling & Code Sinks (`LLM05`)**:
   - Is rendered model markdown/HTML escaped or sanitized (`DOMPurify`, never raw `@templ.Raw` / `dangerouslySetInnerHTML`) and kept strictly out of raw SQL concatenation or `eval`/shell sinks?
5. **Token/Cost DoS, Disconnect Abort & Privacy (`LLM10`)**:
   - Do AI endpoints enforce auth, server-side per-tenant token/spend quotas before upstream dispatch, upstream cancellation on client abort, and PII/secret redaction in trace logs?
