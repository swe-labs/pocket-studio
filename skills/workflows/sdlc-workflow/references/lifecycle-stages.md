# Scoped SDLC Lifecycle Stages & Concurrency

Invoke only stages and conditional playbooks relevant to the request (`routing-and-execution.md` defines empty vs. brownfield entry).

| Stage | Execution Mode | Primary Role | Review / Support | Output |
| :--- | :--- | :--- | :--- | :--- |
| **1. Discovery & Scope** | Serial Gate 1 | `product-manager` | `product-designer` | Four Risks/Appetite brief, non-goals, Given/When/Then (+ conditional SaaS/AI specs) |
| **2. UX, UI & A11y Spec** | Serial/Parallel Gate 2 *(after brief)* | `product-designer` | Built-in WCAG 2.2 AA & DTCG playbooks | User flows, microcopy, tokens, all UI states (+ conditional AI/table UX) |
| **3. Architecture & Data** | Serial/Parallel Gate 2 *(after brief)* | `software-architect` | `security-engineer` (`STRIDE`), upstream DB | Type 1/2 ADR, schema/fencing/N-1 plan, FMEA, Fitness Functions, frozen API contract |
| **4. Implementation** | Contract-Locked Parallel *(Serial if `go-hypermedia`)* | `backend-engineer`, `frontend-engineer`, `devops-engineer` | `go-hypermedia` or Tier 2/3 stack | Working code, migrations, Docker/CI baseline, unit/real-DB tests |
| **5. Verification** | Parallel Isolated Evaluators | `qa-engineer`, `security-engineer`, `code-review` | Fresh subagent contexts | Race/RLS/browser ledger (`Go/No-Go`), full `file:line` findings, Conventional-Comment verdict |
| **6. Release & Docs** | Final Gate *(after checks pass)* | `devops-engineer`, `technical-writer` | `product-manager` | SHA+OIDC CI, `/livez`/`/readyz`, PITR DR, IaC/K8s, README/OpenAPI/`llms.txt`/changelog |
