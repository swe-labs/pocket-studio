# Pocket Studio (`v1.5.0`)

**A portable, zero-bloat AI Software Company Skill System built on the open [Agent Skills (`SKILL.md`) standard](https://agentskills.io).**

Pocket Studio gives solo developers, freelancers, and small product teams senior-level software company execution—from problem discovery and UX/WCAG 2.2/editorial art direction to architecture, backend/frontend implementation, systematic debugging, security audits, QA concurrency/browser checks, DevOps/SRE hardening, and documentation—without heavy runtime servers, corporate ceremony, or context-bloating instruction dumps.

> Read **[ARCHITECTURE.md](./ARCHITECTURE.md)** for the full architectural blueprint, competitor comparison, `roadmap.sh` audit methodology, and evaluation spec, and **[CHANGELOG.md](./CHANGELOG.md)** for `v1.5.0` release notes.

---

## Core Design Principles

1. **Roles as decision lenses, not org-chart theater**: Organizes software delivery into **13 portable skills** (`3 Workflows + 8 Core Roles + 1 Security Specialist + 1 Cohesive Stack Adapter`) so startup context stays lean (`~517` lines across all 13 `SKILL.md` entrypoints) and boundaries match real engineering trade-offs.
2. **Project-state intake & serial-vs-parallel DAG (`sdlc-workflow`)**: Classifies whether a repository is `empty`, `scaffolded`, or `brownfield` via [`detect_stack.py`](./skills/workflows/sdlc-workflow/scripts/detect_stack.py), keeps scope/contracts serial before coding, unlocks contract-frozen parallel build/verification lanes, and catches mismatched role picks early via built-in **Role & State Guards**.
3. **Zero-bloat dynamic stack resolution**: Never caches megabytes of vendor framework docs locally. Resolves stacks via a **3-tier resolver**—local project conventions first, targeted live docs (`llms.txt` indexes, official MCPs, Context7) second, and **user-prompted external skills** (`skills find` / transient `skills use` via `pnpm dlx`, `bunx`, `npx`, or `yarn dlx`) third—keeping only [`skills/stacks/go-hypermedia/`](./skills/stacks/go-hypermedia/SKILL.md) locally for server-driven Go hypermedia.
4. **Adaptive execution & isolated verification**: Works sequentially inside any single-agent harness; when a harness supports subagents (e.g., Antigravity, Claude Code, Codex), isolated verification evaluators (`qa-engineer`, `security-engineer`, `code-review`) run in fresh contexts so builders never grade their own code.
5. **Conditional playbooks & compact `roadmap.sh` topic maps**: Specialized depth (`AI/LLM`, `Terraform/Kubernetes`, `Core Web Vitals/SSR`, `Outbox Workers/OTel`, `OpenAPI/llms.txt`) lives in scoped `references/*.md` files loaded only when touched.

---

## Quickstart (`< 60s`)

Install across Antigravity, Claude Code, Codex, Cursor, OpenCode, and 75+ harnesses via [`vercel-labs/skills`](https://github.com/vercel-labs/skills) using **`pnpm`**, **`bun`**, **`npm`**, or **`yarn`** (`v2+`):

```bash
# Install the full 13-skill suite (choose your package runner)
pnpm dlx skills add swe-labs/pocket-studio --all
bunx     skills add swe-labs/pocket-studio --all
npx      skills add swe-labs/pocket-studio --all
yarn dlx skills add swe-labs/pocket-studio --all

# Global install targeting specific agents (e.g., Antigravity, OpenCode, Claude Code, Cursor)
pnpm dlx skills add swe-labs/pocket-studio -g -a antigravity opencode claude-code --skill '*'

# Core 12 skills WITHOUT go-hypermedia (React/Next/Svelte/Python/Rust repos)
pnpm dlx skills add swe-labs/pocket-studio --skill sdlc-workflow route-qa-analysis product-manager product-designer software-architect frontend-engineer backend-engineer qa-engineer devops-engineer technical-writer security-engineer code-review

# Individual roles / workflows / stack adapters
pnpm dlx skills add swe-labs/pocket-studio --skill sdlc-workflow backend-engineer go-hypermedia

# Upgrade from <= v1.1.0 and prune removed skill entries (e.g., company-workflow -> sdlc-workflow)
pnpm dlx skills remove company-workflow -g -y && pnpm dlx skills update --prune && pnpm dlx skills add swe-labs/pocket-studio --all
```

Inspect a project's state, tests, CI/Docker hardening, or benchmark evals locally:

```bash
# Detect lifecycle state (empty / scaffolded / brownfield) + stacks in any repo
python3 skills/workflows/sdlc-workflow/scripts/detect_stack.py /path/to/repo

# Discover project lint / typecheck / test commands (monorepo & lockfile-aware)
python3 skills/roles/qa-engineer/scripts/discover_test_cmd.py /path/to/repo

# Run deterministic CI/Dockerfile security scan
python3 skills/roles/devops-engineer/scripts/audit_infra.py /path/to/repo

# Validate specs, links, evals, and helper scripts (or benchmark OFF vs ON via OpenAI-compatible API)
python3 scripts/validate.py
python3 scripts/run_evals.py --dry-run
python3 scripts/run_evals.py --base-url http://127.0.0.1:9931/v1 --skill backend-engineer
```

---

## Skill Roster (13 Portable Skills)

| Category | Skill (`v1.5.0`) | Responsibility |
| :--- | :--- | :--- |
| **Workflow** | `sdlc-workflow` | Project-state intake (`empty`/`scaffolded`/`brownfield`), `Tier 0/1/2` gating, frozen [`plan-template.md`](./skills/workflows/sdlc-workflow/assets/plan-template.md) + session [`handoff-template.md`](./skills/workflows/sdlc-workflow/assets/handoff-template.md), serial/parallel DAG, wrong-role/override guards, dynamic stack resolver |
| **Workflow** | `code-review` | Intent check vs. brief, Google code health + Conventional Comments blocking labels, cross-role diff landmines, escalation to Security/QA |
| **Workflow** | `route-qa-analysis` | Single-route deep audit: static source-to-sink trace first, risk-predicted browser validation second, evidence-only `P1`–`P4` findings, zero-hardcode `QA_BASE_URL`/`QA_USER`/`QA_PASSWORD` inputs, Markdown output contract |
| **Core Role** | `product-manager` | Four Big Risks, Shape Up Appetite/Rabbit Holes, `<=5` clarifying questions, Non-Goals, conditional SaaS edges (RBAC/billing/GDPR), AI Golden Eval specs, metrics/guardrails |
| **Core Role** | `product-designer` | Domain-fit aesthetics, conditional [`art-direction.md`](./skills/roles/product-designer/references/art-direction.md), active microcopy, Undo rules, W3C DTCG tokens, **WCAG 2.2 AA** (`2.4.11`/`2.5.7`/`2.5.8`/`3.3.7`/`3.3.8`), AI/table UX |
| **Core Role** | `software-architect` | Type 1/2 reversibility triage, C4 boundaries, ledgers/fencing tokens/OLTP-OLAP/RLS/Redis invariants, FMEA & retry budgets, `N-1` expand-contract, Fitness Functions, LLM gateway governance |
| **Core Role** | `frontend-engineer` | Semantic HTML, WAI-ARIA APG (`inert`/roving `tabindex`), WCAG 2.2, `AbortController`, `Idempotency-Key`/RFC 9457 clients, DOMPurify/`//host` guards, CWV/SSR, [`motion-and-visual-qa.md`](./skills/roles/frontend-engineer/references/motion-and-visual-qa.md), `320px`/`dvh`, 4-step debugging |
| **Core Role** | `backend-engineer` | Boundary auth/BOLA/SSRF, Stripe `(tenant_id, idempotency_key)` (`409`/`422`), RFC 9457, IETF `RateLimit-*`, Postgres `lock_timeout`/`NOT VALID`/PgBouncer/deadlocks, outbox leases/DLQ, `/livez` vs. `/readyz`, OTel, 4-step debugging/2-strike rule |
| **Core Role** | `qa-engineer` | Shift-left testability, EP/BVA/state matrices, parallel race tests, real-DB/RLS/`N-1`/OpenAPI drift/Fitness Functions, systematic debugging (`git bisect`/characterization tests), AI evals & `k6` smoke checks, **WCAG 2.2 + debug browser checks** |
| **Core Role** | `devops-engineer` | Docker/BuildKit/PID 1 hardening + `audit_infra.py`, 40-char SHA + OIDC CI, Nginx/Caddy TLS+SSE proxies, Terraform/K8s (`preStop`/`prevent_destroy`), Postgres WAL PITR drills, burn-rate SLOs, Linux USE triage |
| **Core Role** | `technical-writer` | `Docs-with-Code` verification, sanitized snippets, Diátaxis + Google Style Guide, OpenAPI 3.1/RFC 9457/webhook API docs, `/llms.txt` indexes, Keep a Changelog & SemVer migrations |
| **Specialist** | `security-engineer` | `Diff`/`STRIDE`/`Full Pre-Launch` audits, OWASP Top 10:2025 / API Top 10 / ASVS 5.0, RLS+PgBouncer/CI injection/`.tfstate` checks, conditional OWASP LLM/RAG/HITL security, full untruncated `file:line` output |
| **Stack Adapter** | `go-hypermedia` | Unifies Go + Templ + HTMX + Alpine.js (`@alpinejs/csp`) + Datastar v1 (`PatchElements`/`PatchSignals`), `Vary: HX-Request`, `templ.SafeURL`/XSS/CSP nonces |

> **Why aren't `accessibility-specialist` and `database-engineer` separate baseline skills?**
> Accessibility runs automatically inside `product-designer`, `frontend-engineer`, and `qa-engineer` instead of being skipped as an optional extra. Core database boundaries and SQL engineering live across `software-architect` + `backend-engineer` + dynamic Postgres tooling (`supabase/agent-skills`).

---

## How Project-State Routing Works

Instead of picking roles randomly, `sdlc-workflow` adapts to what already exists in the repository (`routing-and-execution.md`):

- **`empty` / `scaffolded` directory**: Small single-tool setup (`Tier 0`) routes directly to `devops-engineer`. Multi-file product builds follow serial contract gates first (`product-manager` -> `software-architect` + `product-designer` [+ `security-engineer` STRIDE]), then contract-locked parallel implementation (`devops-engineer` + `backend-engineer` + `frontend-engineer`, keeping `go-hypermedia` sequential/feature-sliced), parallel isolated evaluators (`qa-engineer` + `security-engineer` + `code-review`), and final `technical-writer` + release checks.
- **`brownfield` codebase**: Runs code archaeology first (existing conventions, tests, git hotspots). Isolated fixes (`Tier 0`) jump straight to the single owning role; cross-boundary additions (`Tier 1`) run a PM delta brief + impacted Architect/Designer checks + regression-focused verification; unfamiliar legacy audits run Architect + Security + QA concurrently.
- **Wrong-Role & Missing-Prerequisite Guards**: Every skill surfaces clear role mismatches or missing upstream specs before wasting tokens—honoring explicit low-risk overrides with a caveat while refusing silent bypasses of Type 1 Security or Data-Loss gates.

---

## Technology Stack Strategy (Dynamic-First + Zero Bloat)

| Stack / Domain | Packaging | How Context Loads |
| :--- | :--- | :--- |
| **Go + Templ + HTMX + Alpine.js + Datastar v1** | [`skills/stacks/go-hypermedia/`](./skills/stacks/go-hypermedia/SKILL.md) | **Only local stack adapter**; pairs with targeted `templ.guide/llms.md` & `samber/cc-skills-golang` |
| **PostgreSQL / SQL** | Dynamic Pointer | `supabase/agent-skills@supabase-postgres-best-practices` (~890 tok) + Postgres/Supabase MCP |
| **Node.js Backend / NestJS** | Dynamic Pointer | `nestjs/agent-skills` (`nestjs`, `nestjs-data`, etc.) + `nestjs.com/llms.txt` (~1.65k tok) + `@nestjs/mcp` + `wshobson/agents@nodejs-backend-patterns` |
| **Python / FastAPI** | Dynamic Pointer | FastAPI docs / Context7 + `skills find fastapi` (`pnpm dlx` / `bunx` / `npx` / `yarn dlx`) |
| **Rust** | Dynamic Pointer | `apollographql/skills@rust-best-practices` / `leonardomso/rust-skills` + `rust-analyzer` MCP |
| **Svelte / SvelteKit** | Dynamic Pointer | `svelte.dev/llms.txt` (~418 tok) / `@sveltejs/mcp`; prompted `sveltejs/ai-tools@svelte-code-writer` (~567 tok) / `huntabyte/shadcn-svelte@shadcn-svelte` |
| **React / Next.js / Tailwind / shadcn/ui** | Dynamic Pointer | Targeted `nextjs.org/docs/llms.txt` / `ui.shadcn.com/llms.txt` (~3.06k tok), `next-devtools-mcp`, `shadcn@latest mcp`, `vercel-labs/agent-skills` (`@vercel-react-best-practices`, `@web-design-guidelines`) |
| **Brand / Editorial & Motion UI** | Conditional + Pointer | Local [`art-direction.md`](./skills/roles/product-designer/references/art-direction.md) + [`motion-and-visual-qa.md`](./skills/roles/frontend-engineer/references/motion-and-visual-qa.md), Context7 GSAP/Lenis, prompted `anthropics/skills@frontend-design` |
| **TypeScript** | Dynamic Pointer | `microsoft/typescript-skills` (`typescript-strict`, `typescript-build-references`, `typescript-publish-types`) |
| **Terraform / OpenTofu & Kubernetes** | Conditional + Pointer | `devops-engineer` (`references/iac-and-k8s.md`) + `antonbabenko/terraform-skill` |
| **Browser QA / SAST / Code Review / Docs** | Dynamic Pointers | `vercel-labs/agent-browser@agent-browser`, `microsoft/playwright-cli@playwright-cli`, `wshobson/agents@e2e-testing-patterns`, `redhatproductsecurity/prodsec-skills@semgrep`, `mattpocock/skills@code-review`, `riekelt/technical-writer` |

---

## Repository Layout

```text
pocket-studio/
├── README.md
├── ARCHITECTURE.md
├── CHANGELOG.md
├── LICENSE
├── .github/workflows/ci.yml           # SHA-pinned CI running validate.py + skills CLI discovery
├── scripts/
│   ├── validate.py                    # Spec, link, evals, and helper-script regression suite
│   └── run_evals.py                   # Stdlib OpenAI-compatible OFF vs. ON eval runner (--dry-run)
└── skills/
    ├── workflows/
    │   ├── sdlc-workflow/             # Project-state intake, DAG, assets/ (plan + handoff templates), detect_stack.py
    │   ├── code-review/               # Cross-role PR review checklist & Conventional-Comment rubric
    │   └── route-qa-analysis/         # Single-route deep-audit workflow (static-first, risk-predicted browser validation)
    ├── roles/
    │   ├── product-manager/           # SKILL.md + references/ + assets/prd-template.md + evals/
    │   ├── product-designer/
    │   ├── software-architect/        # SKILL.md + references/ + assets/adr-template.md + evals/
    │   ├── frontend-engineer/
    │   ├── backend-engineer/
    │   ├── qa-engineer/               # SKILL.md + references/ (incl. debugging-and-legacy) + scripts/discover_test_cmd.py + evals/
    │   ├── devops-engineer/           # SKILL.md + references/ + scripts/audit_infra.py + evals/
    │   ├── technical-writer/
    │   └── security-engineer/
    └── stacks/
        └── go-hypermedia/             # Sole local cohesive stack adapter
```

## Pairing With Repo `AGENTS.md`

Pocket Studio gives agents **universal engineering habits** across projects, not repo-specific operational memory. For production apps, pair it with a lean repo-local **`AGENTS.md` (200–500 words)** capturing local build/test commands, deploy targets, directory ownership, and project-specific gotchas.

## Two-Tier Artifact Handoffs

- **Ephemeral scratchpad (`.pocket-studio/`, gitignored)**: Working briefs (`brief.md`), frozen contracts ([`plan.md`](./skills/workflows/sdlc-workflow/assets/plan-template.md)), mid-flight session resets ([`handoff.md`](./skills/workflows/sdlc-workflow/assets/handoff-template.md)), QA ledgers (`qa-report.md`), and security notes (`security-notes.md`) during active execution.
- **Durable docs (`docs/specs/`, `docs/adr/`)**: Promoted only for `Tier 1` / `Tier 2` work worth preserving in version control.

## Version & Status

- **Current version (`v1.5.0`)**: Adds mid-flight session [`handoff-template.md`](./skills/workflows/sdlc-workflow/assets/handoff-template.md), conditional [`art-direction.md`](./skills/roles/product-designer/references/art-direction.md) + [`motion-and-visual-qa.md`](./skills/roles/frontend-engineer/references/motion-and-visual-qa.md) (`1440px`/`375px` visual critique), Audience Split & Named AI Copy Slop bans across UX/Frontend/Docs, hardened `run_evals.py` (`<think>` + HTTP scheme guards) and `audit_infra.py` (multi-arch `FROM`, `write-all`, quoted SHAs), and Node-24 v6 CI actions, passing [`scripts/validate.py`](./scripts/validate.py).
- **Distribution**: Designed for [`swe-labs/pocket-studio`](https://github.com/swe-labs/pocket-studio) and [`skills.sh/swe-labs/pocket-studio`](https://skills.sh/swe-labs/pocket-studio); see **[CHANGELOG.md](./CHANGELOG.md)** for full version history.
