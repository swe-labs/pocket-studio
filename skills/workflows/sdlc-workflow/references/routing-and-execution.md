# Project-State Routing, Linear vs. Parallel DAG & Wrong-Role Protocol

Load whenever coordinating multi-role work, entering a brand-new or unfamiliar repo, resolving role selection uncertainty, or handling a mismatched role invocation.

## 1. Project-State Intake Hierarchy (Inspect Repo First)

Run `<skill-dir>/scripts/detect_stack.py <repo-root>` (from this skill's directory, or inspect files) to classify state *before* selecting roles:

1. **Empty Directory (`project_state = "empty"`)**:
   - *Tier 0 single-tool setup* (e.g., *"write a Postgres docker-compose"*): route straight to `devops-engineer`.
   - *Product / feature build*: Start strictly at **`product-manager`** (brief in `.pocket-studio/brief.md`) -> **`software-architect` + `product-designer`** (`docs/adr/`, `.pocket-studio/plan.md`, UX states/tokens, plus `security-engineer` STRIDE on auth/billing/multi-tenant) -> **`devops-engineer` baseline + `backend-engineer` + `frontend-engineer`** -> **Parallel Verification** (`qa-engineer` + `security-engineer` + `code-review`) -> **`technical-writer` + `devops-engineer` release**.
2. **Scaffolded Skeleton (`project_state = "scaffolded"`, manifests exist without tests/migrations/real routes)**:
   - Run **Stage Catch-Up**: verify `.pocket-studio/brief.md` and `.pocket-studio/plan.md` exist before multi-file coding on ambiguous requirements; let unambiguous Tier 0 boilerplate execute directly.
3. **Existing Codebase (`project_state = "brownfield"`) — Code Archaeology First**:
   - Inspect existing patterns, `<skill-dir>/scripts/detect_stack.py`, `qa-engineer`'s `<skill-dir>/scripts/discover_test_cmd.py`, `docs/adr/`, error contracts, and recent `git log` hotspots first:
   - *Isolated fix / query / style / doc / PR / SAST (`Tier 0`)* -> Jump straight to the **single owning role** (apply `references/debugging-and-legacy.md` in `qa-engineer` for non-obvious bugs or untested legacy refactors).
   - *Cross-boundary feature (`Tier 1`)* -> `product-manager` (delta brief) -> `software-architect` / `product-designer` *(ONLY if adding schema/contracts/new UI patterns)* -> implementation -> regression/backward-compat verification -> docs/infra *(only if touched)*.
   - *Unfamiliar legacy audit* -> Run `software-architect` (hotspots/boundaries) + `security-engineer` (Full Pre-Launch) + `qa-engineer` (test/fitness gaps) **in parallel** to produce one ranked backlog.

## 2. Quick Role Picker (When Intent Is Unclear)

| Need | Route To | Need | Route To |
| :--- | :--- | :--- | :--- |
| Idea, scope cut, PRD, AI evals | `product-manager` | Flows, UI states, microcopy, tokens, WCAG spec | `product-designer` |
| System boundaries, ADRs, schema/NFRs, TCO | `software-architect` | APIs, SQL/migrations, auth/workers, `/livez` | `backend-engineer` |
| Client UI, forms, ARIA/APG, CWV/SSR | `frontend-engineer` | Go + Templ + HTMX / Alpine / Datastar v1 | `go-hypermedia` |
| Docker, CI/CD, TLS/SSE proxy, PITR, IaC/K8s | `devops-engineer` | Threat model, RLS/OAuth/LLM/supply-chain audit | `security-engineer` |
| Test strategy, race/DB/browser/WCAG QA | `qa-engineer` | PR/git diff review + merge verdict | `code-review` |
| README, OpenAPI/`llms.txt`, Diátaxis, changelog | `technical-writer` | Multi-role orchestration across stages | `sdlc-workflow` |

## 3. Linear Gates vs. Parallel Lanes (Single-Prompt Execution)

- **Strictly Linear Gates**: Never code against unapproved product scope or un-frozen API/data contracts (`product-manager` -> contract freeze in `.pocket-studio/plan.md` using [assets/plan-template.md](../assets/plan-template.md)).
- **Contract-Locked Parallelism (When Harness Supports Subagents)**:
  - *Stage 2*: After `brief.md` settles, **`software-architect` + `product-designer`** may run in parallel, followed by a brief alignment check on errors/quotas.
  - *Stage 4 Build*: After `.pocket-studio/plan.md` freezes API/UI contracts, **`backend-engineer` + `frontend-engineer` + `devops-engineer`** may run concurrently on disjoint files/worktrees (**Exception**: in `go-hypermedia`, handlers and `.templ` files share one server loop—execute linearly or per disjoint feature slice).
  - *Stage 5 Evaluators*: Run **`qa-engineer` + `security-engineer` + `code-review`** concurrently in isolated fresh subagent contexts before Dev fixes and `technical-writer` closes docs.
- **Single-Agent Harness & Context-Budget Fallback**: Execute the exact same dependency graph **linearly in topological order**, passing compact `.pocket-studio/` files between lenses. On smaller-context models (e.g., `<= 64K`) or mid-flight resets, delegate Stage 2, Stage 4, and Stage 5 to fresh subagents or fresh turns reading `.pocket-studio/brief.md`, `.pocket-studio/plan.md`, or `.pocket-studio/handoff.md` ([assets/handoff-template.md](../assets/handoff-template.md): timestamp + drift warning, linked artifacts, secret redaction, 2-strike failed-attempt log, next role + command).

## 4. Wrong-Role & Missing-Prerequisite Protocol

- **Pure Domain Mismatch**: Briefly flag why the requested role is misaligned (~2 lines), name the right role, and ask/confirm switching cleanly before building in the wrong discipline.
- **Missing Upstream Prerequisites**: On empty/scaffolded repos or ambiguous Tier 1/2 features, pause coding for a lean PM/Architect Stage Catch-Up (`<=5` high-impact questions with recommended defaults).
- **Explicit Override Rules**: Honor explicit user overrides on **low/medium-risk** tasks with an explicit scope caveat; **never silently bypass** Type 1 Security, Data-Loss, or Destructive Production gates (`Security & Data Integrity > User Request`).
