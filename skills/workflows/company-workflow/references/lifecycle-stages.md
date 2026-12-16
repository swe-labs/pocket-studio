# Scoped SDLC Lifecycle Stages

Invoke only the stages relevant to the request.

| Stage | Primary Role | Review / Support | Output |
| :--- | :--- | :--- | :--- |
| **1. Discovery & Scope** | `product-manager` | `product-designer` | Problem statement, non-goals, acceptance criteria |
| **2. UX, UI & A11y Spec** | `product-designer` | Built-in WCAG playbook | User flows, component states (empty/loading/error), tokens |
| **3. Architecture & Data** | `software-architect` | `security-engineer`, upstream DB pointer | ADR, schema/migrations plan, API contract |
| **4. Implementation** | `frontend-engineer`, `backend-engineer` | `go-hypermedia` or Tier 2/3 upstream stack | Working code + unit/integration tests |
| **5. Verification** | `qa-engineer`, `security-engineer` | `code-review` *(isolated subagent when supported)* | Test results, threat/a11y checks, explicit unverified gaps |
| **6. Release & Docs** | `devops-engineer`, `technical-writer` | `product-manager` | CI/CD/deploy checklist, README/API docs/changelog |
