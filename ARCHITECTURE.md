# Pocket Studio — System Architecture & Design Blueprint

> **Version**: `1.5.0`  
> **Standard**: [Agent Skills Open Specification (`agentskills.io`)](https://agentskills.io)  
> **Primary Distribution**: GitHub + [`skills` CLI](https://github.com/vercel-labs/skills) (`pnpm dlx` / `bunx` / `npx` / `yarn dlx` via [`skills.sh`](https://skills.sh))

Pocket Studio packages the capabilities of a software development company into a **portable, zero-bloat set of AI Agent Skills**. It separates **established ecosystem facts** from **architectural recommendations** across seven deliverables.

---

## Deliverable 1: Industry Role Analysis

A commercial software company typically staffs **12–16 delivery roles** (plus non-engineering business functions). However, an AI skill system should **not** mirror human HR org charts; it only needs separate skills where **mental models, decision heuristics, and evaluation criteria genuinely diverge**.

### Answers to the Six Structural Questions

1. **How many roles does a professional software company realistically need?**  
   Roughly **12–14 product-delivery roles** (excluding HR, finance, and sales). For a solo developer or small team using AI skills, those compress cleanly into **8 core roles + 1 core-adjacent security specialist** (with specialized/business packs kept optional or dynamically resolved).
2. **Which roles are essential throughout the SDLC?**  
   Product Management, Product/UX/UI Design, Software Architecture, Frontend Engineering, Backend Engineering, QA/Testing, Security Engineering, DevOps/Release, and Technical Documentation.
3. **Which roles are specialized or project-dependent?**  
   Deep DBA / Data Engineering, Mobile Engineering, Dedicated SEO/Growth, Legal/Compliance Privacy, Developer Relations, and ML/AI Systems Engineering at scale.
4. **Which roles can reasonably be combined into one AI skill?**
   - **Product Manager + Business Analyst**: Requirements discovery, user stories, acceptance criteria, and non-goal scoping share one problem-framing loop.
   - **UX Researcher + UX Designer + UI Designer + Design Systems + A11y Spec**: Splitting UX research from UI specification creates artificial handoffs for solo work; one **`product-designer`** skill with conditional `references/` playbooks (research, IA/wireframes, design tokens, WCAG design specs) yields cohesive specs.
   - **DevOps + SRE + Release Management**: CI/CD, Docker hardening, observability, Linux ops, and rollback runbooks belong in one **`devops-engineer`** skill.
   - **Database Schema/Query Craft across Architect + Backend**: Data boundaries belong in **`software-architect`**, while SQL/migrations/query optimization belong in **`backend-engineer`** + dynamic upstream Postgres guidance (**`supabase/agent-skills`**), reserving standalone DBA work for rare heavy optimization.
5. **Which roles should remain separate?**
   - **Software Architect vs. Software Engineer**: Architects optimize for boundaries, contracts, data invariants, and failure modes; implementers optimize for clean local code. Separating them stops the agent from coding before validating constraints.
   - **Security Engineer vs. Backend/DevOps Engineer**: Builders optimize for the happy path; security requires an adversarial threat-modeling lens (abuse cases, RBAC, secrets, supply chain).
   - **QA Engineer vs. Software Engineer**: Separating test strategy, edge-case reproduction, and runtime verification from feature authoring prevents "grading your own homework."
6. **What responsibilities are commonly overlooked by solo developers?**
   - Explicit **problem framing & non-goals** before coding.
   - **Accessibility** (keyboard navigation, focus-visible states, ARIA semantics, contrast) and **empty/loading/error UI states**.
   - **Adversarial threat modeling**, auth/permission edge cases, and secret/dependency hygiene.
   - **Operational readiness** (reproducible migrations, rollback paths, structured logging, health checks, runbooks).
   - **Durable documentation** (ADRs, concise READMEs, API contracts, changelogs).

### Full Company vs. Pocket Studio Solo Capability Map

| Tier | Traditional Software Company Roles | Pocket Studio Equivalent |
| :--- | :--- | :--- |
| **Core** | Product Manager, Business Analyst, UX Researcher, UI/UX Designer, Design Systems Lead, Accessibility Spec, Software Architect, Frontend Dev, Backend Dev, QA Engineer, DevOps/SRE, Release Manager, Tech Writer | **8 Core Role Skills**: `product-manager`, `product-designer`, `software-architect`, `frontend-engineer`, `backend-engineer`, `qa-engineer`, `devops-engineer`, `technical-writer` |
| **Specialist** | AppSec Engineer, DBA / Data Engineer, SEO / Growth Engineer, Performance Engineer | **1 Built-in Specialist**: `security-engineer` *(adversarial audit lens)*. DB optimization lives across `software-architect` + `backend-engineer` + upstream `supabase/agent-skills`; SEO/Growth & heavy DBA tuning resolve dynamically or as optional add-ons |
| **Optional Business** | Product Marketing, Customer Support, Legal/Privacy, Finance | **Deferred Post-v1** *(or external dynamic skills)*: `product-marketer`, `customer-support-ops`, `compliance-checklist-reviewer` |

---

## Deliverable 2: Recommended Solo & Small-Team Skill Roster (`13` Installable Skills)

Pocket Studio ships **12 role/workflow skills** (`3 Workflows + 8 Core Roles + 1 Specialist`) plus **1 cohesive stack adapter** (`go-hypermedia`) = **13 portable skills** rather than 15–150+ permanent personas. Keeping startup `SKILL.md` metadata compact preserves context budget and sharpens routing.

### A. Workflows (3 Skills)

| Skill | Main Responsibilities | Sub-Playbooks (`references/`) | When Triggered |
| :--- | :--- | :--- | :--- |
| **`sdlc-workflow`** | Complexity gating (`Tier 0/1/2`), project-state intake (`empty`/`scaffolded`/`brownfield`), serial-vs-parallel DAG + wrong-role override guards, conflict precedence (`WCAG 2.2 AA`), dynamic stack/IaC/skill resolution | `complexity-tiers.md`, `lifecycle-stages.md`, `routing-and-execution.md`, `conflict-resolution.md`, `stack-catalog.md` *(+ `assets/plan-template.md`, `assets/handoff-template.md`, `scripts/detect_stack.py`)* | Multi-discipline features (`Tier 1`), greenfield/unfamiliar repos (`Tier 2`); **skipped** on single-role fixes |
| **`code-review`** | Cross-role PR & diff audit verifying spec intent, Google code health + Conventional Comments blocking clarity, cross-role diff landmines, and specialist escalation | `review-checklist.md` *(severity rubric + diff landmines)* | Pre-merge reviews, PR audits, "review my changes" requests |
| **`route-qa-analysis`** | Single-route deep audit: static source-to-sink trace, risk-predicted browser validation via the `qa-engineer` browser playbook, evidence-only `P1`–`P4` findings, zero-hardcode target/credential inputs | Shares `qa-engineer` `references/browser-testing.md` *(tool detection + isolation)* | "Test/audit this page/route/screen" requests on an implemented route |

### B. Core Roles (8 Independent Skills)

| Role Skill | Main Responsibilities & Tasks | Conditional Playbooks (`references/`) | When Invoked |
| :--- | :--- | :--- | :--- |
| **`product-manager`** | Discovery (Four Big Risks, Appetite/Rabbit Holes), clarifying questions, scope cuts, `>=3` non-goals, conditional SaaS edges (RBAC/billing/GDPR), AI eval specs, metrics/guardrails | `topic-map.md`, `prd.md`, `ai-specs.md` *(+ `assets/prd-template.md`)* | Ambiguous product ideas, new features, AI specs, scope trade-offs |
| **`product-designer`** | Domain aesthetics, creative art direction, active microcopy & Undo/confirm rules, IA, W3C DTCG tokens, SaaS/AI UI & table flows, **WCAG 2.2 AA** (`2.4.11`/`2.5.7`/`2.5.8`/`3.3.7`/`3.3.8`) | `topic-map.md`, `ux-copy-and-critique.md`, `art-direction.md`, `design-system.md`, `accessibility-spec.md`, `ai-and-complex-ui.md` | New screens/flows, brand/editorial direction, UX copy, tokens, AI/SaaS UI specs |
| **`software-architect`** | Type 1/2 reversibility triage, C4 boundaries, production data invariants, ADRs, FMEA/retry-budgets, `N-1` compatibility, fitness functions, TCO | `topic-map.md`, `production-invariants.md`, `architecture-checklist.md`, `adr.md` *(+ `assets/adr-template.md`)* | New services, schema/ledger/API design, major refactors, tech decisions |
| **`frontend-engineer`** | Semantic UI, WAI-ARIA APG (`inert`/roving `tabindex`), WCAG 2.2, `AbortController`, API/SSE & `Idempotency-Key` clients, DOMPurify/open-redirect/storage hygiene, CWV/SSR, scroll/GSAP choreography & `1440px`/`375px` visual QA, `dvh`/`320px` | `topic-map.md`, `ui-patterns.md`, `accessibility-impl.md`, `performance-and-ssr.md`, `motion-and-visual-qa.md` | UI implementation, client logic, styling, motion, perf/SSR, frontend refactoring |
| **`backend-engineer`** | Boundary auth/BOLA/SSRF, Stripe-grade idempotency (`409`/`422`), RFC 9457, IETF `RateLimit-*`, outbox leases/DLQ, `/livez` vs. `/readyz`, OTel, **PostgreSQL locks/PgBouncer/migrations** | `topic-map.md`, `api-patterns.md`, `sql-migrations.md`, `workers-and-observability.md` | Server endpoints, domain logic, DB queries/migrations, workers |
| **`qa-engineer`** | Shift-left testability, EP/BVA/state matrices, parallel race/idempotency tests, real-DB/RLS/`N-1` + Fitness Functions, OpenAPI drift, `/livez` vs. `/readyz`, systematic debugging & legacy characterization, AI evals/`k6` smoke, **WCAG 2.2 + debug browser checks** | `topic-map.md`, `test-engineering.md`, `debugging-and-legacy.md`, `browser-testing.md`, `a11y-audit.md`, `ai-and-load-qa.md` *(+ `scripts/discover_test_cmd.py`)* | Requirement testability review, non-obvious bug diagnosis, legacy characterization, feature/browser QA |
| **`devops-engineer`** | Docker/PID 1/BuildKit hardening, SHA+OIDC CI, Nginx/Caddy TLS+SSE proxies, Terraform/K8s rollouts (`preStop`/`prevent_destroy`), PITR restore drills, burn-rate SLOs, Linux USE diagnostics, **release runbooks** | `topic-map.md`, `infra-hardening.md`, `release-runbook.md`, `iac-and-k8s.md` *(+ `scripts/audit_infra.py`)* | Repo bootstrap, CI/CD, deployment, IaC/K8s, container/server debugging |
| **`technical-writer`** | Verified READMEs, Diátaxis + Google Style Guide docs, OpenAPI 3.1/RFC 9457/webhook API references, `/llms.txt` indexes, Keep a Changelog & SemVer migrations | `topic-map.md`, `diataxis.md`, `api-and-ai-docs.md` | Writing/cleaning repo docs, API/`llms.txt` docs, release notes |

### C. Specialist Role (1 Independent Skill in v1)

- **`security-engineer`**: Scope-adapted AppSec (`Diff` / `STRIDE Threat Model` / `Full Pre-Launch Audit`), OWASP Top 10 (2025) / API Top 10 / ASVS 5.0 checks, auth/OAuth/storage & RLS+PgBouncer leaks, `(tenant_id, idempotency_key)` & ledger checks, CI injection/OIDC/`.tfstate` supply-chain, asymmetric DoS, and conditional **OWASP LLM/Agentic & RAG isolation** (`references/topic-map.md`, `references/threat-audit.md`, `references/ai-and-llm-security.md`). Enforces source-backed evidence without truncating findings.

### D. Intentionally Consolidated or Deferred (Zero Startup Bloat)

- **Accessibility (`accessibility-specialist`)**: Built into **`product-designer`** (design specs), **`frontend-engineer`** (semantic implementation), and **`qa-engineer`** (audit checks) + optional external audit skills (e.g., `vercel-labs/agent-skills@web-design-guidelines` or Chrome DevTools a11y audit) so accessibility runs automatically on every UI task instead of being forgotten.
- **Database Engineering (`database-engineer`)**: Core schema design lives in **`software-architect`**, routine SQL/migrations in **`backend-engineer`**, and Postgres-specific tuning resolves dynamically via **`supabase/agent-skills`** (`supabase-postgres-best-practices`) + Postgres/Supabase MCPs.
- **SEO & Growth (`seo-growth-engineer`)**: Deferred from the baseline core to an optional add-on / dynamic skill because it adds noise for APIs, CLIs, libraries, and internal tools.
- **Business Roles** (`product-marketer`, `customer-support-ops`, `compliance-checklist-reviewer`): Deferred outside the engineering baseline.

### E. Cohesive Stack Adapter (1 Local Skill)

- **`go-hypermedia`**: Unifies server-driven Go + Templ + HTMX + Alpine.js (`@alpinejs/csp`) + Datastar v1 (`PatchElements`/`PatchSignals`, `Vary: HX-Request`, scheme-validated `templ.SafeURL`, CSP nonces) so hypermedia apps do not inherit SPA assumptions.

---

## Deliverable 3: `roadmap.sh` Reference Audit & Ecosystem Additions

> **Audit Methodology**: Audited 28 distinct developer/design/ops roadmaps on `roadmap.sh` across *Role-Based*, *Skill/Language*, and *Best Practices* tracks to separate organizational roles from technology topics.
> - **Core rule**: A learning roadmap teaches a human fundamentals; an AI agent skill packages **decision heuristics, verification checklists, failure modes, and repeatable workflows**.

### Keep (Distinct Role or Core Workflow Skill)

| Bookmarked Roadmap | Rationale | Target Pocket Studio Skill |
| :--- | :--- | :--- |
| **Product Manager** | Core problem framing, scoping, and prioritization | `roles/product-manager` |
| **Product Design** | End-to-end product UX/UI specification | `roles/product-designer` |
| **Software Architect** | Distinct system boundaries, contracts, and trade-offs | `roles/software-architect` |
| **Frontend** | Distinct client/UI engineering discipline | `roles/frontend-engineer` |
| **Backend** | Distinct server, domain, and data-access discipline | `roles/backend-engineer` |
| **QA** | Distinct adversarial verification discipline | `roles/qa-engineer` |
| **DevOps** | Distinct build, CI/CD, and operations discipline | `roles/devops-engineer` |
| **Cyber Security** | Distinct threat-modeling and AppSec lens | `roles/security-engineer` |
| **Technical Writer** | Distinct documentation and information architecture | `roles/technical-writer` |
| **Code Review** | High-value cross-role verification workflow | `workflows/code-review` |
| **SEO** | Distinct discipline, **but public-web only** | Deferred optional add-on / dynamic skill (outside baseline core) |

### Merge (Fold Into a Parent Role or Hybrid Stack Strategy)

| Bookmarked Roadmap | Merge Into | Why |
| :--- | :--- | :--- |
| **UX Design** | `roles/product-designer` | Splitting UX from Product Design creates unnecessary solo-dev handoff friction. |
| **Design System** | `roles/product-designer` (`references/design-system.md`) + `roles/frontend-engineer` | Competency playbook, not a standalone company role. |
| **System Design** & **Design Architecture** | `roles/software-architect` | Core competencies of Software Architecture, not separate jobs. |
| **DevSecOps** | `roles/devops-engineer` + `roles/security-engineer` | Shared CI/CD security & hardening checklists, not a third overlapping role. |
| **Linux** | `roles/devops-engineer` (`references/release-runbook.md`) | USE-method runtime diagnostics (`dmesg`, `df -i`, `lsof +L1`, `iostat`, `vmstat`, `ss`) live inside DevOps ops. |
| **SQL** & **PostgreSQL** | `roles/backend-engineer` + `stack-catalog.md` (`supabase/agent-skills`) | SQL is core backend craft; Postgres internals resolve dynamically via `supabase-postgres-best-practices`. |
| **Go**, **Rust**, **TypeScript**, **Next.js** | **Technology Layer** (Deliverable 4) | Languages and frameworks are technology overlays, not company roles. |

### Exclude (Do Not Turn Into Company Role Skills)

| Bookmarked Roadmap | Why Exclude |
| :--- | :--- |
| **Full Stack** | Composition of `frontend-engineer` + `backend-engineer` (plus stack adapters). A third skill duplicates both. |
| **Forward Deployed Engineer** | Enterprise customer-site consulting role; irrelevant to solo product engineering. |
| **Computer Science** & **Data Structures & Algorithms** | Base knowledge already well-known by frontier LLMs; turning CS theory into a skill wastes context. |
| **Prompt & Context Engineering** | Meta-skill for authoring skills themselves (useful as a repo dev guide/eval rule, not an SDLC delivery role). |

### Missing Disciplines & Explicit Ecosystem Additions

1. **Accessibility (WCAG 2.2 AA / ARIA / Keyboard UX)** — Often skipped by developer-only checklists and one of the highest-impact blind spots for solo devs. Built into `product-designer`, `frontend-engineer`, and `qa-engineer`.
2. **Release Management & Incident/Runbook Ops** — Folded into `devops-engineer/references/release-runbook.md` (safe migrations, rollbacks, postmortems).
3. **Svelte / SvelteKit** *(Ecosystem Addition — No Dedicated `roadmap.sh` Roadmap)*:
   - `roadmap.sh` does not list a dedicated Svelte roadmap, so it could not appear in the bookmark audit.
   - Because Svelte 5 (runes `$state`, `$derived`, `$effect`) has modern patterns that stale training data often gets wrong, Pocket Studio explicitly supports Svelte via **official upstream tooling** instead of hand-maintaining stale tutorials:
     - **Official Agent Skills**: [`sveltejs/ai-tools`](https://github.com/sveltejs/ai-tools) (`npx skills add sveltejs/ai-tools --skill svelte-code-writer`, or transient `npx skills use sveltejs/ai-tools@svelte-code-writer`).
     - **Official MCP Server**: [`@sveltejs/mcp`](https://svelte.dev/docs/mcp) (`https://mcp.svelte.dev/mcp` or `npx -y @sveltejs/mcp`, providing `list-sections`, `get-documentation`, `svelte-autofixer`, and `playground-link`; scaffolded via `npx sv add ai-tools`).
     - **Official LLM Docs**: [`svelte.dev/llms.txt`](https://svelte.dev/llms.txt) for zero-bloat live documentation lookup.
     - **UI Companion**: [`huntabyte/shadcn-svelte`](https://github.com/huntabyte/shadcn-svelte) skill (`npx skills add huntabyte/shadcn-svelte`) when using `shadcn-svelte`.
4. **Using `roadmap.sh` Topic Maps Inside Role Skills (`references/topic-map.md`)**:
   - **Authoring completeness audit**: When designing or updating a role skill, audit its scope against the corresponding `roadmap.sh` roadmap (e.g., *UX Design* + *Product Design* + *Design System* for `product-designer`) plus canonical standards (WCAG 2.2, OWASP, Diátaxis) so rare disciplines—like behavioral UX (*BJ Fogg's Behavior Model*, *Defaulting*, *Making it Incidental*, *Target Actor/Action/Outcome*)—are not forgotten.
   - **1-line heuristic index, never textbook prose**: Do **not** dump definitions of *"Buzzwords to lookout for"* (e.g., Dual Process Theory or Nudge Theory) into `SKILL.md`—LLMs already know textbook theory and prose dumps waste context. Store a compact trigger-to-heuristic map in each role's `references/topic-map.md` (e.g., `Onboarding / Habit drop-off → Define Target Actor/Action/Outcome; apply BJ Fogg (Motivation × Ability × Trigger); use smart defaults before extra prompts`) and expand via live search only if deeper methodology is requested.

---

## Deliverable 4: Technology Skill Architecture & Zero-Bloat Resolver

Pocket Studio's core goal—**keeping professional roles stable while keeping language/framework knowledge modular, optional, and non-bloated**—requires separating **six distinct layers** and using **dynamic upstream resolution** so the system stays lightweight as stacks evolve.

### The 6-Layer Taxonomy

| Layer | Where It Lives | Purpose |
| :--- | :--- | :--- |
| **1. Professional Roles** | `skills/roles/<role>/SKILL.md` | Stable decision lenses & deliverables |
| **2. Competency Playbooks** | `skills/roles/<role>/references/*.md` | Tech-agnostic standards (ADRs, threat modeling, Diátaxis, WCAG), loaded conditionally |
| **3. Cohesive / Gap Stack Adapters** | `skills/stacks/<stack>/SKILL.md` | Thin (`<150` lines) conventions *only* where upstream skills don't exist or cross-boundary glue matters |
| **4. Vendor-Maintained Ecosystems** | `stack-catalog.md` pointers (0 startup tokens) | Live `llms.txt`, official MCPs, Context7, or user-prompted `npx skills find`/`use` |
| **5. Deterministic Scripts & Tools** | `scripts/` + optional MCPs | Stack detection, test/lint runners, browser/DevTools inspection |
| **6. Cross-Role Workflows** | `skills/workflows/<workflow>/SKILL.md` | Complexity routing, handoffs, and multi-lens code review |

### Architectural Stack Decisions

- **Frontend vs. Backend vs. Full-Stack**: Keep `frontend-engineer` and `backend-engineer` separate; **no `full-stack` role**. Full-stack tasks invoke both lenses or load a unifying stack adapter.
- **Go + Templ + HTMX + Alpine.js + Datastar (`skills/stacks/go-hypermedia/`)**: **The sole local cohesive stack adapter** (with `references/hypermedia-patterns.md`), paired with targeted `templ.guide/llms.md` lookups and optional `samber/cc-skills-golang@golang-code-style`. Because hypermedia blurs frontend/backend boundaries via server-rendered HTML fragments and SSE, a unified local boundary prevents `frontend-engineer` from injecting SPA/client-router assumptions into Go+Templ apps.
- **Dynamic Upstream Pointer Stacks (`stack-catalog.md` — zero startup tokens)**: Maximize upstream official or well-known tooling rather than maintaining duplicate local adapters:
  - **PostgreSQL / SQL**: [`supabase/agent-skills`](https://github.com/supabase/agent-skills) (`supabase-postgres-best-practices` covering query perf, pooling, RLS `security_invoker`, schema, locking, JSONB/`pgvector`) + Postgres/Supabase MCPs.
  - **Node.js Backend / NestJS**: Official [`nestjs/agent-skills`](https://github.com/nestjs/agent-skills) (`nestjs`, `nestjs-feature`, `nestjs-auth`, `nestjs-data`, `nestjs-testing`, `nestjs-production`) + `nestjs.com/llms.txt` (~1.65k tok) + `@nestjs/mcp`, plus `wshobson/agents@nodejs-backend-patterns` for Express/Fastify.
  - **Python / FastAPI**: Official FastAPI docs + Context7 (`npx skills find fastapi`).
  - **Rust**: `apollographql/skills@rust-best-practices`, [`leonardomso/rust-skills`](https://github.com/leonardomso/rust-skills), [`actionbook/rust-skills`](https://github.com/actionbook/rust-skills) + `rust-analyzer` MCP + `rustdoc` `llms.txt` tools.
  - **TypeScript**: Official [`microsoft/typescript-skills`](https://github.com/microsoft/typescript-skills) (`typescript-strict`, `typescript-build-references`, `typescript-publish-types`).
  - **Svelte / SvelteKit**: Official [`sveltejs/ai-tools`](https://github.com/sveltejs/ai-tools) (`svelte-code-writer`, `svelte-core-bestpractices`), `@sveltejs/mcp`, `svelte.dev/llms.txt` (~418 tok), [`huntabyte/shadcn-svelte`](https://github.com/huntabyte/shadcn-svelte) (`shadcn-svelte`).
  - **React / Next.js / Tailwind CSS / shadcn/ui**: Official [`vercel-labs/agent-skills`](https://github.com/vercel-labs/agent-skills) (`vercel-react-best-practices`, `web-design-guidelines`), targeted `nextjs.org/docs/llms.txt` & `next-devtools-mcp`, `shadcn@latest mcp` (`ui.shadcn.com/docs/mcp`) + `ui.shadcn.com/llms.txt`, and Context7 (`upstash/context7`).
  - **Terraform / OpenTofu & Kubernetes**: Conditional [`devops-engineer/references/iac-and-k8s.md`](./skills/roles/devops-engineer/references/iac-and-k8s.md) + `antonbabenko/terraform-skill`.
- **HTML / CSS / JavaScript**: No standalone skills—frontier models know them natively; accessibility and layout rigor live in `product-designer` and `frontend-engineer`.

### Token Economics: Dynamic Upstream Pointer vs. Local Adapter (Measured)

- **Startup cost (every conversation)**: Local `SKILL.md` stacks consume **~50–100 tokens each** in every session where installed. Moving `postgresql`, `nestjs`, `rust`, and `typescript` into `stack-catalog.md` pointers reduces startup stack overhead to **0 extra tokens** (beyond `go-hypermedia` if installed).
- **Execution cost (only when editing that stack — live-measured)**:
  - **Anti-pattern (token-hungry)**: Fetching raw `llms-full.txt` or unindexed markdown dumps explodes context (`svelte.dev/llms-full.txt` ≈ 327k tokens, `nextjs.org/docs/llms-full.txt` ≈ 1.21M tokens, `templ.guide/llms.md` ≈ 60.3k tokens, `nextjs.org/docs/llms.txt` ≈ 13.6k tokens).
  - **Targeted dynamic lookup (lean & fresher)**: Reading compact indexes (`svelte.dev/llms.txt` ≈ 418 tokens, `nestjs.com/llms.txt` ≈ 1,653 tokens, `ui.shadcn.com/llms.txt` ≈ 3,064 tokens) to fetch 1 section, calling scoped MCP tools (`@sveltejs/mcp`), or running transient `npx skills use` (`svelte-code-writer` ≈ 567 tokens, `web-design-guidelines` ≈ 607 tokens, `supabase-postgres-best-practices` ≈ 890 tokens, `vercel-react-best-practices` ≈ 1,903 tokens) stays around **~400–2,000 tokens** while delivering version-accurate guidance.

### 3-Tier Dynamic External Skill & Live Context Resolver

To prevent installing dozens of permanent skills that bloat startup context and go stale:

1. **Tier 1 — Local Lean Context (Always Lightweight)**: Load the matched role `SKILL.md` (`<350` lines), its domain playbooks (`topic-map.md` optional), and the `go-hypermedia` skill ([`skills/stacks/go-hypermedia/`](./skills/stacks/go-hypermedia/SKILL.md)) only on Go hypermedia repos.
2. **Tier 2 — Targeted Live Docs (Automatic, Zero Disk Bloat)**: When current framework/library APIs matter, consult `stack-catalog.md` and fetch **only the needed slice** (never raw `llms-full.txt` dumps) via:
   - Official `llms.txt` index → targeted section fetch (e.g., `svelte.dev/llms.txt`, `templ.guide/llms.md`, `nextjs.org/docs` `llms.txt`, `nestjs.com`)
   - Official framework MCPs when configured (`@sveltejs/mcp`, `next-devtools-mcp`, `@nestjs/mcp`, `shadcn@latest mcp`, `rust-analyzer` MCP)
   - [Context7](https://github.com/upstash/context7) (`npx ctx7` / MCP) or targeted web search
3. **Tier 3 — External Skill Escalation (User-Prompted Only)**: When a task involves deep multi-file framework work, specialized domains (e.g., Stripe, Terraform, Playwright, SEO), or automated static autofixers:
   - Check `stack-catalog.md` or run `npx skills find <query>` to find verified skills on `skills.sh`.
   - **Prompt the user before running or installing**:
     - **Transient execution (zero disk bloat, default suggestion)**: `npx skills use <owner>/<repo>@<skill>`
     - **Project-scoped install (reproducible team lockfile)**: `npx skills add <owner>/<repo> --skill <skill>` (tracked in `skills-lock.json`)
     - **Decline**: Continue cleanly using Tier 2 live docs + local roles.

---

## Deliverable 5: Existing Solutions Analysis

### Standards & Ecosystem Infrastructure (Adopt, Do Not Reinvent)

- **[Agent Skills Open Standard (`agentskills.io`)](https://github.com/agentskills/agentskills)**: Apache-2.0 open format defining `SKILL.md` (YAML frontmatter + Markdown body) + optional `scripts/`, `references/`, `assets/`, with 3-stage progressive disclosure (~30–100 tokens startup metadata → `SKILL.md` under 500 lines / ~5,000 tokens → conditional `references/` and `scripts/`).
- **[Anthropic Official Skills (`anthropics/skills`)](https://github.com/anthropics/skills)** & **[Official Claude Plugins (`anthropics/claude-plugins-official`)](https://github.com/anthropics/claude-plugins-official)**: Reference implementations for `SKILL.md` design and MCP-backed tool plugins.
- **[Vercel `skills` CLI & `skills.sh`](https://github.com/vercel-labs/skills)**: Open CLI supporting 75+ agents (`npx skills find`, `npx skills use`, `npx skills add`, `npx skills install` with `skills-lock.json` integrity hashing) without needing npm package publishing.

### Benchmark Comparison (7 Leading Projects)

| Dimension | [BMad Method](https://github.com/bmad-code-org/BMAD-METHOD) | [Superpowers](https://github.com/obra/superpowers) | [gstack](https://github.com/garrytan/gstack) | [agency-agents](https://github.com/msitarzewski/agency-agents) | [spec-kit](https://github.com/github/spec-kit) | [MetaGPT](https://github.com/FoundationAgents/MetaGPT) / [ChatDev 2.0](https://github.com/OpenBMB/ChatDev) | **Pocket Studio (Target)** |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Portability** | High (`npx skills add` + multi-harness plugins) | High (harness-agnostic `skills/` + thin tool maps/bootstraps) | Medium (Claude Code, Codex, setup script) | Medium-High (compilers/apps for Claude, Cursor, Aider, Gemini CLI) | High (`SKILL.md` extensions across Copilot, Claude, etc.) | Low (Python servers / visual web platforms) | **High** (100% `agentskills.io` + `npx skills`, zero runtime server) |
| **Role Coverage** | Broad Agile suite (Analyst, PM, UX, Architect, Dev + optional modules) | Engineering workflow only (Brainstorm, Plan, TDD, Debug, Review) | Opinionated founder sprint loop (CEO, Eng, Design, QA, Ship) | **140–180+ bloated personas** across every corporate division | Spec lifecycle only (Constitution → Specify → Plan → Tasks → Implement) | Classic corporate roles (CEO, CTO, PM, Architect, Coder, Tester) | **13 lean skills** (`3 Workflows + 8 Core + Security + go-hypermedia`) |
| **Architecture & Bloat** | Modular modules (`core-tools`, `method`, `Toolsmith`) — heavy ceremony for small tasks | Lean composable `SKILL.md` pipeline + worktree/subagent isolation | Command-oriented workflow skills + headless browser QA & guards | Heavy persona prompt library (**anti-pattern** for solo bloat) | Phase-gated SDD pipeline | Multi-agent SOP graphs / infinite canvas | **Project-state intake + tiered DAG** + conditional `references/` + dynamic resolver |
| **Routing** | Setup wizard + explicit workflows | `SessionStart` bootstrap injection | Explicit slash commands (`/office-hours`, `/qa`, `/ship`) | Manual persona selection / division install | Phase commands | Fixed Python/YAML graph | Trigger descriptions + `sdlc-workflow` (`empty`/`scaffolded`/`brownfield` DAG) |
| **Distribution** | GitHub + `npx bmad-method` + `npx skills` | GitHub + plugin marketplaces | `git clone` + `./setup` | GitHub + companion desktop app | GitHub + CLI / `.github/skills` | PyPI / Docker / GitHub | GitHub + `npx skills` (`skills.sh`) |
| **Maintenance** | Active (v7 + Toolsmith) | Very active (v7.x, 320k+ stars) | Very active (144k+ stars) | Very active (175k+ stars) | Very active (155k+ stars) | ChatDev 2.0 active; MetaGPT slower locally | Lean repo + `evals/evals.json` CI |

### What to Reuse vs. Avoid vs. Why Pocket Studio Is Justified

- **Reuse directly**: `agentskills.io` spec, `npx skills` (`find` / `use` / `add` / `install`), **Superpowers' isolated verification subagent insight** (builder ≠ reviewer), **spec-kit's lightweight spec-before-code discipline** (for Tier 1/2 tasks only), and **upstream vendor skills/MCPs** (`sveltejs/ai-tools`, `@sveltejs/mcp`, `vercel-labs/agent-skills`).
- **Avoid**: `agency-agents`-style 150-persona sprawl, MetaGPT/ChatDev server lock-in, and heavy BMad ceremony on small bug fixes.
- **Why Pocket Studio exists**: No single lightweight open kit combines **full SDLC coverage (including UX, Design Systems, WCAG 2.2 Accessibility, AppSec/OWASP LLM, DevOps/SRE, and Tech Writing)** in **13 portable skills** with **project-state routing (`empty`/`scaffolded`/`brownfield`), zero-bloat dynamic external resolution**, and **server-driven `Go + Templ + HTMX + Datastar v1` stack support**.

---

## Deliverable 6: System Architecture

### Key Structural Design Choices

1. **No monolithic always-on orchestrator**: Under `agentskills.io`, the host harness already indexes every skill's `name` and `description` at startup. Single-role tasks trigger the target role directly; `sdlc-workflow` activates *only* for multi-discipline tasks, empty/unfamiliar repos, or prerequisite catch-up.
2. **Subskills are conditional `references/`, not standalone `SKILL.md` files**: Keeping UX Research, Wireframing, Design Systems, AI specs, IaC/K8s, and Outbox patterns inside `references/` prevents trigger collisions and startup context bloat.
3. **Fix `npx skills` discovery (`skills/<category>/<name>/SKILL.md`)**: `vercel-labs/skills` scans priority directories (`skills/`, `.agents/skills/`, `.claude/skills/`, etc.) up to 3 levels deep and **skips a top-level `stacks/` directory** by default unless `--full-depth` is passed. All installable local stack adapters must live inside **`skills/stacks/<name>/SKILL.md`**.

### Directory Structure (`npx skills`-Native)

```text
pocket-studio/
├── README.md
├── ARCHITECTURE.md
├── CHANGELOG.md
├── LICENSE
├── .github/workflows/ci.yml
├── scripts/
│   ├── validate.py
│   └── run_evals.py
└── skills/
    ├── workflows/
    │   ├── sdlc-workflow/
    │   │   ├── SKILL.md                   # Complexity gate, handoffs, precedence, escalation protocol
    │   │   ├── assets/
    │   │   │   ├── plan-template.md       # Frozen contract & parallel ownership template
    │   │   │   └── handoff-template.md    # Mid-flight session continuity template (drift check + 2-strike log)
    │   │   ├── references/
    │   │   │   ├── complexity-tiers.md    # Tier 0 Quick / Tier 1 Feature / Tier 2 Greenfield
    │   │   │   ├── lifecycle-stages.md
    │   │   │   ├── routing-and-execution.md # Empty vs. brownfield hierarchy, role picker, serial/parallel DAG, wrong-role rules
    │   │   │   ├── conflict-resolution.md
    │   │   │   └── stack-catalog.md       # Pointer registry for llms.txt, MCPs, Context7 & external skills
    │   │   ├── scripts/
    │   │   │   └── detect_stack.py        # Monorepo-aware stack & upstream pointer detector
    │   │   └── evals/
    │   │       └── evals.json
    │   └── code-review/
    │       ├── SKILL.md
    │       ├── references/
    │       │   └── review-checklist.md
    │       └── evals/evals.json
    ├── roles/
    │   ├── product-manager/               # SKILL.md (<350 lines), references/ (topic-map, prd, ai-specs), assets/, evals/
    │   ├── product-designer/              # SKILL.md, references/ (topic-map, ux-copy-and-critique, art-direction, design-system, accessibility-spec, ai-and-complex-ui), evals/
    │   ├── software-architect/            # SKILL.md, references/ (topic-map, production-invariants, architecture-checklist, adr), assets/, evals/
    │   ├── frontend-engineer/             # SKILL.md, references/ (topic-map, ui-patterns, accessibility-impl, performance-and-ssr, motion-and-visual-qa), evals/
    │   ├── backend-engineer/              # SKILL.md, references/ (topic-map, api-patterns, sql-migrations, workers-and-observability), evals/
    │   ├── qa-engineer/                   # SKILL.md, references/ (topic-map, test-engineering, debugging-and-legacy, browser-testing, a11y-audit, ai-and-load-qa), scripts/, evals/
    │   ├── devops-engineer/               # SKILL.md, references/ (topic-map, infra-hardening, release-runbook, iac-and-k8s), scripts/audit_infra.py, evals/
    │   ├── technical-writer/              # SKILL.md, references/ (topic-map, diataxis, api-and-ai-docs), evals/
    │   └── security-engineer/             # SKILL.md, references/ (topic-map, threat-audit, ai-and-llm-security), evals/
    └── stacks/
        └── go-hypermedia/                 # Sole local stack adapter (`v1.5.0`): Go + Templ + HTMX + Alpine + Datastar v1
```

### Routing, Complexity Tiers & Execution Mechanics

1. **Project-State & Complexity Intake (`sdlc-workflow`)**:
   - **Tier 0 — Quick / Single-Role** *(bug fix, single endpoint tweak, SQL check, doc edit, single-tool bootstrap)*: Trigger the single owning role directly; **skip** `sdlc-workflow` and disk artifacts.
   - **Tier 1 — Multi-Role Feature** *(e.g., invite flow, payment checkout, dashboard page)*: Activate `sdlc-workflow` with the minimal 2–5 roles needed; write ephemeral handoffs to `.pocket-studio/`.
   - **Tier 2 — Greenfield / Architectural Change** *(new app on `empty`/`scaffolded` repo, major redesign, auth/billing overhaul)*: Full scoped SDLC DAG (serial contract freeze -> contract-locked parallel dev -> parallel isolated evaluators) + durable specs/ADRs in `docs/specs/` and `docs/adr/`.
2. **Adaptive Execution (Single-Agent Portable, Subagent-Isolated Verification)**:
   - **Default (all harnesses)**: Sequential lens switching inside one context window, handing off concise structured summaries or `.pocket-studio/` artifacts between phases.
   - **Enhancement (harnesses with subagents—e.g., Antigravity, Claude Code, Codex)**: Run `qa-engineer`, `security-engineer`, and `code-review` verification steps in an **isolated subagent** so verification starts clean without author bias.
3. **Context Budgeting & `roadmap.sh` Topic Maps (`agentskills.io` Best Practices)**:
   - Keep every `SKILL.md` `< 350` lines (well below the 500-line / ~5,000-token cap).
   - Write imperative `description` frontmatter (`<= 1,024` chars) stating *when to use* and *when not to use*.
   - Keep `references/topic-map.md` as a 1-line-per-topic heuristic index (no textbook prose) and load `references/` files only via explicit conditional links inside `SKILL.md`.
4. **Conflict Precedence**:  
   `Security & Data Integrity > User/Product Acceptance Criteria > Accessibility (WCAG AA) > Architectural Maintainability > Visual Polish`
5. **Two-Tier Artifact Protocol**:
   - **`.pocket-studio/` (gitignored)**: Ephemeral `brief.md`, `plan.md`, `qa-report.md`, `security-notes.md` during active runs.
   - **`docs/specs/` & `docs/adr/` (committed)**: Durable specs and Architecture Decision Records promoted only when long-term repo memory is warranted.
6. **Graceful Tool & MCP Degradation**:
   - **Browser / UI Verification**: Chrome DevTools MCP or Playwright MCP → headless CLI/Vitest DOM tests → **explicitly report "Unverified in live browser"** (never silently pretend UI was checked).
   - **Stack Detection**: Run `<skill-dir>/scripts/detect_stack.py` when shell is available; otherwise inspect `package.json`, `go.mod`, `Cargo.toml`, or `Dockerfile` directly.
   - **Live Docs / External Skills**: Official MCP → `llms.txt` / Context7 / web search → user-prompted `npx skills use` / `add`.

### Walkthrough Example: Prompt to Deliverable

**Prompt**: *"Add a team member invitation flow to our SvelteKit + PostgreSQL SaaS app."*

1. **Project-State, Complexity & Stack Detection (`sdlc-workflow`)**: `detect_stack.py` returns `project_state: "brownfield"` + SvelteKit + PostgreSQL -> classified as **Tier 1 Feature**.
2. **Dynamic Stack Escalation**: `stack-catalog.md` flags both SvelteKit and PostgreSQL as dynamic upstream pointers (0 local stack files loaded):
   - Tier 2 (auto): Queries `@sveltejs/mcp` / `svelte.dev/llms.txt` for SvelteKit form action & Svelte 5 rune accuracy.
   - Tier 3 (prompted): Asks user *"Want to run `sveltejs/ai-tools@svelte-code-writer` and/or `supabase/agent-skills@supabase-postgres-best-practices` transiently via `npx skills use` for Svelte 5 autofixing and Postgres RLS/index checks?"*
3. **Scoped DAG Execution (Unneeded Roles Skipped)**: `product-manager` (concise acceptance criteria in `.pocket-studio/brief.md`) → `software-architect` (invite token table & API contract) + `product-designer` (UI states & WCAG 2.2) + `security-engineer` (`STRIDE` token/RLS review) → parallel `backend-engineer` + `frontend-engineer` against frozen contract → **isolated parallel verification subagents** running `qa-engineer` + `security-engineer` + `code-review` (parallel race checks, keyboard/a11y check, security re-check). Skips `devops-engineer`, `technical-writer`, and SEO.
4. **Outcome**: Clean tested code, `.pocket-studio/` scratch state stays untracked, durable ADR promoted to `docs/adr/` only if architectural conventions changed.

### End-to-End SDLC Collaboration Map

| SDLC Stage | Primary Role(s) | Supporting / Review Lens | Typical Output |
| :--- | :--- | :--- | :--- |
| **1–2. Idea & Discovery** | `product-manager` | `product-designer` | Problem brief, non-goals, acceptance criteria |
| **3–4. UX, UI & A11y Spec** | `product-designer` | Built-in WCAG playbook | User flows, wireframes, tokens, component states |
| **5. Technical Planning** | `software-architect` | `security-engineer`, `supabase/agent-skills` pointer | ADR, schema/data model, API contract |
| **6. Implementation** | `frontend-engineer`, `backend-engineer` | Local gap stacks / Tier 2–3 upstream | Tested code + safe migrations |
| **7–8. QA, Security & A11y** | `qa-engineer`, `security-engineer` | `code-review` *(subagent-isolated if supported)* | Test suite, security/a11y verification report |
| **9. Infra & Release** | `devops-engineer` | `security-engineer` | CI/CD, hardened Docker, rollback runbook |
| **10. Documentation** | `technical-writer` | `product-manager`, `software-architect` | README, API reference, changelog |
| **11. Maintenance & Iteration** | `devops-engineer`, `qa-engineer` | `backend-engineer`, `product-manager` | Incident postmortem, regression test, next scope |

### Portability & Quality Evaluation (`evals/evals.json`)

- **Zero-adapter v1 core**: Rely purely on `agentskills.io` + `npx skills` across Antigravity, Claude Code, Codex, Cursor, and OpenCode. Defer `adapters/` to Phase 4 *only* if native lifecycle hooks prove indispensable.
- **Official Eval Standard**: Follow `agentskills.io` eval conventions inside each skill (`evals/evals.json`) with realistic prompts, expected outcomes, atomic `assertions` arrays, **negative trigger tests** (prompts that must *not* activate the skill), **3–5 trials per prompt** to account for model variance, and execution trace reviews—executed locally via [`scripts/run_evals.py`](./scripts/run_evals.py) against any OpenAI-compatible model endpoint (`OFF` vs. `ON` comparison).

---

## Deliverable 7: Phased Implementation Roadmap

### Phase 1: Foundation & Vertical Slice — Done (`v1.0.0`)
- Initialized `skills/workflows/sdlc-workflow` (originally `company-workflow`), `skills/roles/{product-manager,product-designer,software-architect,frontend-engineer}`, `skills/stacks/go-hypermedia`, and `references/stack-catalog.md`.
- Validated `npx skills add` discovery across Antigravity, Claude Code, Codex, and Cursor.

### Phase 2: Core Delivery Loop & Verification — Done (`v1.0.0`)
- Completed the full 12-skill suite: `backend-engineer`, `qa-engineer`, `devops-engineer`, `technical-writer`, `security-engineer`, `code-review`, and `go-hypermedia`.
- Implemented `scripts/detect_stack.py`, `discover_test_cmd.py`, two-tier `.pocket-studio/` artifact conventions, and `evals/evals.json` suites for every skill.

### Phase 3: Dynamic Upstream Escalation Polish — Done (`v1.0.0`)
- Validated Tier 2/3 dynamic escalation across all pointer-backed stacks using live `skills find`/`skills use` checks (`sveltejs/ai-tools@svelte-code-writer`, `supabase/agent-skills@supabase-postgres-best-practices`, `vercel-labs/agent-skills@vercel-react-best-practices` & `@web-design-guidelines`, `samber/cc-skills-golang@golang-*`, `huntabyte/shadcn-svelte@shadcn-svelte`, `apollographql/skills@rust-best-practices`, `microsoft/typescript-skills`, `nestjs/agent-skills`).
- Measured live execution token sizes across `llms.txt` endpoints and transient `skills use` outputs to codify hard token thresholds in `stack-catalog.md` and hardened `detect_stack.py` for monorepo/config detection and `node_modules`-safe bounded walks.

### Phase 4: Public Release, Deep Audits & `v1.5.0` Creative/Eval Polish — Done (`v1.5.0`)
- Published `v1.0.0`–`v1.4.0` to [`swe-labs/pocket-studio`](https://github.com/swe-labs/pocket-studio) with Apache-2.0 `LICENSE`, `CHANGELOG.md`, `scripts/validate.py`, SHA-pinned CI workflow, and `skills.sh` indexing.
- Added systematic debugging + legacy characterization ([`debugging-and-legacy.md`](./skills/roles/qa-engineer/references/debugging-and-legacy.md)), [`plan-template.md`](./skills/workflows/sdlc-workflow/assets/plan-template.md), [`handoff-template.md`](./skills/workflows/sdlc-workflow/assets/handoff-template.md), [`audit_infra.py`](./skills/roles/devops-engineer/scripts/audit_infra.py), reasoning-hardened [`run_evals.py`](./scripts/run_evals.py), role-split [`art-direction.md`](./skills/roles/product-designer/references/art-direction.md) + [`motion-and-visual-qa.md`](./skills/roles/frontend-engineer/references/motion-and-visual-qa.md), and Audience Split / Anti-Slop Copy guards verified via [`scripts/validate.py`](./scripts/validate.py).

---

## Verified Primary Sources

1. **Agent Skills Open Specification & Evals**: [agentskills.io](https://agentskills.io) · [github.com/agentskills/agentskills](https://github.com/agentskills/agentskills)
2. **Anthropic Skills & Official Plugins**: [github.com/anthropics/skills](https://github.com/anthropics/skills) · [github.com/anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official)
3. **Vercel Skills CLI, Registry & Official Skills**: [github.com/vercel-labs/skills](https://github.com/vercel-labs/skills) · [skills.sh](https://skills.sh) · [github.com/vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills)
4. **Svelte Official AI Tooling**: [github.com/sveltejs/ai-tools](https://github.com/sveltejs/ai-tools) · [svelte.dev/docs/mcp](https://svelte.dev/docs/mcp) · [svelte.dev/llms.txt](https://svelte.dev/llms.txt) · [github.com/huntabyte/shadcn-svelte](https://github.com/huntabyte/shadcn-svelte)
5. **Next.js, TypeScript, NestJS, Postgres, Rust & Go Upstream Tooling**:
   - [nextjs.org/docs (`llms.txt` & `next-devtools-mcp`)](https://nextjs.org/docs) · [ui.shadcn.com/docs/mcp](https://ui.shadcn.com/docs/mcp) · [github.com/upstash/context7](https://github.com/upstash/context7)
   - [github.com/microsoft/typescript-skills](https://github.com/microsoft/typescript-skills) · [github.com/nestjs/agent-skills](https://github.com/nestjs/agent-skills) · [github.com/supabase/agent-skills](https://github.com/supabase/agent-skills)
   - [github.com/leonardomso/rust-skills](https://github.com/leonardomso/rust-skills) · [github.com/actionbook/rust-skills](https://github.com/actionbook/rust-skills) · [github.com/samber/cc-skills-golang](https://github.com/samber/cc-skills-golang) · [templ.guide/llms.md](https://templ.guide/llms.md)
6. **Comparable Open-Source Agent Methodologies**:
   - [github.com/bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD)
   - [github.com/obra/superpowers](https://github.com/obra/superpowers)
   - [github.com/garrytan/gstack](https://github.com/garrytan/gstack)
   - [github.com/msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents)
   - [github.com/github/spec-kit](https://github.com/github/spec-kit)
   - [github.com/FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT)
   - [github.com/OpenBMB/ChatDev](https://github.com/OpenBMB/ChatDev)
