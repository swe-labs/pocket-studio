# Pocket Studio

**A portable, zero-bloat AI Software Company Skill System built on the open [Agent Skills (`SKILL.md`) standard](https://agentskills.io).**

Pocket Studio gives a solo developer or small team the decision-making rigor of a full software organization—from product framing and UX design to architecture, implementation, security, QA, DevOps, and documentation—without heavy multi-agent servers, corporate org-chart bloat, or context-hogging instruction dumps.

> **Read [ARCHITECTURE.md](./ARCHITECTURE.md)** for the full 7-deliverable technical blueprint, competitor benchmark, `roadmap.sh` audit, and evaluation spec.

---

## Core Design Principles

1. **Roles as decision lenses, not org-chart theater**: Consolidates software delivery into **11 lean skills** (`8 Core + 1 Specialist + 2 Workflows`) so startup metadata stays compact and role boundaries only exist where mental models genuinely diverge.
2. **Zero-bloat dynamic resolution**: Local skills never cache megabytes of framework docs or silently accumulate third-party skills. Pocket Studio uses a **3-tier context resolver**—local lightweight conventions first, automatic live docs (`llms.txt`, Context7, official MCPs) second, and **user-prompted external skill escalation** (`npx skills find` / transient `npx skills use`) only when deep vendor specialization is needed.
3. **Dynamic-first stack strategy (`stack-catalog.md` + `go-hypermedia`)**: Avoids duplicating vendor-owned stack skills locally. Official or well-known stacks (`TypeScript`, `React / Next.js`, `Tailwind / shadcn/ui`, `Svelte`, `NestJS`, `PostgreSQL`, `Rust`) resolve dynamically via upstream pointers (`llms.txt`, MCPs, Context7, and prompted `npx skills use`), leaving **only `skills/stacks/go-hypermedia/`** locally to unify the multi-tool Go + Templ + HTMX + Alpine.js + Datastar hypermedia boundary.
4. **Adaptive execution (single-agent portable, subagent-aware)**: Works sequentially inside a single agent on any harness; when a harness supports subagents (e.g., Antigravity, Claude Code, Codex), verification roles (`qa-engineer`, `security-engineer`, `code-review`) run in isolated contexts so builders never grade their own work.
5. **`roadmap.sh`-audited role topic maps (`references/topic-map.md`)**: Each role skill is audited against `roadmap.sh` and industry syllabi to avoid blind spots, storing compact 1-line-per-topic trigger heuristics in `references/topic-map.md` (never textbook definitions inside `SKILL.md`).
6. **Fast paths by complexity & zero-adapter v1 portability**: Routine fixes bypass multi-role ceremony (`Tier 0 Quick`); pure `agentskills.io` folders work via `npx skills` across 75+ harnesses without custom runtime lock-in.

---

## Skill Roster (11 Baseline Skills)

| Category | Skill | Responsibility |
| :--- | :--- | :--- |
| **Workflow** | `company-workflow` | Complexity gating (`Tier 0/1/2`), multi-role handoff order, conflict precedence, stack resolver |
| **Workflow** | `code-review` | Cross-role PR verification lens (Architecture + Security + QA + Accessibility) |
| **Core Role** | `product-manager` | Problem framing, PRDs, user stories, acceptance criteria, non-goals, scope control |
| **Core Role** | `product-designer` | User flows, IA, wireframes, design tokens, component states, **WCAG/a11y design specs** |
| **Core Role** | `software-architect` | ADRs, system boundaries, data/schema modeling, API contracts, failure-mode analysis |
| **Core Role** | `frontend-engineer` | Semantic UI, client state, Core Web Vitals, **keyboard/ARIA/focus implementation** |
| **Core Role** | `backend-engineer` | Domain logic, APIs, auth/sessions, background jobs, **SQL/migrations/query tuning** |
| **Core Role** | `qa-engineer` | Test strategy, unit/integration/E2E tests, edge-case hunting, **a11y verification** |
| **Core Role** | `devops-engineer` | Docker, CI/CD, secrets hygiene, Linux ops, observability, **release & rollback runbooks** |
| **Core Role** | `technical-writer` | Diátaxis docs, READMEs, API references, onboarding guides, changelogs |
| **Specialist** | `security-engineer` | Threat modeling, OWASP checks, RBAC/auth audits, DevSecOps CI checks |

> **Why aren't `accessibility-specialist` and `database-engineer` separate baseline skills?**
> Accessibility belongs inside design, frontend, and QA by default rather than being skipped as an optional afterthought. Schema modeling and SQL belong naturally across `software-architect`, `backend-engineer`, and dynamic Postgres upstream pointers (`supabase/agent-skills`)—with deep DBA/SEO/business packs kept optional or loaded dynamically.

---

## Technology Stack Strategy (Dynamic-First + Zero Bloat)

Pocket Studio maximizes **dynamic upstream pointers** wherever official or well-known ecosystems exist, avoiding local stale copies and keeping startup stack overhead near zero:

| Stack | Packaging | How Context Loads |
| :--- | :--- | :--- |
| **Go + Templ + HTMX + Alpine.js + Datastar** | `skills/stacks/go-hypermedia/` | **Only local stack adapter**: unifies the server-driven HTML fragment boundary (pairs with targeted `templ.guide/llms.md` + `samber/cc-skills-golang@golang-code-style`) |
| **PostgreSQL / SQL** | Dynamic Upstream Pointer | `supabase/agent-skills@supabase-postgres-best-practices` (~890 tok) + Postgres/Supabase MCP |
| **NestJS** | Dynamic Upstream Pointer | Official `nestjs/agent-skills` (`nestjs`, `nestjs-data`, `nestjs-auth`, etc.) + `nestjs.com/llms.txt` (~1.65k tok) + `@nestjs/mcp` |
| **Rust** | Dynamic Upstream Pointer | `apollographql/skills@rust-best-practices` / `leonardomso/rust-skills` + `rust-analyzer` MCP + `rustdoc` `llms.txt` |
| **Svelte / SvelteKit** *(explicitly supported beyond roadmap.sh)* | Dynamic Upstream Pointer | Auto-fetches `svelte.dev/llms.txt` (~418 tok) or `@sveltejs/mcp`; prompts user for `sveltejs/ai-tools@svelte-code-writer` (~567 tok) / `huntabyte/shadcn-svelte@shadcn-svelte` |
| **React / Next.js / Tailwind & shadcn/ui** | Dynamic Upstream Pointer | Targeted `nextjs.org/docs/llms.txt` / `ui.shadcn.com/llms.txt` (~3.06k tok), `next-devtools-mcp`, `shadcn@latest mcp`, Context7; prompts user for `vercel-labs/agent-skills@vercel-react-best-practices` & `@web-design-guidelines` |
| **TypeScript** | Dynamic Upstream Pointer | Official `microsoft/typescript-skills` (`typescript-strict`, `typescript-build-references`, `typescript-publish-types`) |
| **HTML / CSS / JS** | Built-in | Handled natively by `product-designer` + `frontend-engineer` without standalone skills |

---

## How Dynamic Skill & Doc Escalation Works

```text
Task arrives (e.g., "Build a Svelte 5 form with PostgreSQL")
  │
  ├─► Tier 1 (Local): Load matched role SKILL.md + conditional references/topic-map.md
  │                   (plus skills/stacks/go-hypermedia ONLY on Go hypermedia repos)
  │
  ├─► Tier 2 (Live Docs - Automatic): Fetch targeted llms.txt index / MCP (@sveltejs/mcp) / Context7
  │                                  (~500–2,000 tokens; avoids dumping raw llms-full.txt)
  │
  └─► Tier 3 (External Skill - Prompted): Need deep vendor rules/autofixers?
        └─► Agent checks stack-catalog.md or runs `npx skills find <topic>`
        └─► Prompts user:
            "Found `sveltejs/ai-tools@svelte-code-writer` (and `supabase/agent-skills`).
             Run transiently (`npx skills use`), install to project (`npx skills add`),
             or continue using live docs only?"
```

---

## Repository Layout

All installable skills live under `skills/` (`skills/<category>/<name>/SKILL.md`) so `npx skills add` discovers them out of the box without requiring `--full-depth`:

```text
pocket-studio/
├── README.md
├── ARCHITECTURE.md
├── CHANGELOG.md
├── LICENSE
├── .github/workflows/ci.yml           # Runs scripts/validate.py + skills CLI discovery
├── scripts/
│   └── validate.py                    # Spec, link, evals, and helper-script validator
└── skills/
    ├── workflows/
    │   ├── company-workflow/          # Complexity gating, handoffs, stack-catalog.md, detect_stack.py
    │   └── code-review/               # Cross-role PR review checklist
    ├── roles/
    │   ├── product-manager/           # Each role keeps <350-line SKILL.md + topic-map.md + refs
    │   ├── product-designer/
    │   ├── software-architect/
    │   ├── frontend-engineer/
    │   ├── backend-engineer/
    │   ├── qa-engineer/
    │   ├── devops-engineer/
    │   ├── technical-writer/
    │   └── security-engineer/
    └── stacks/
        └── go-hypermedia/             # Only local stack adapter (Go + Templ + HTMX + Alpine + Datastar)
```

---

## Installation & Usage

Install via [`vercel-labs/skills`](https://github.com/vercel-labs/skills) from [`swe-labs/pocket-studio`](https://github.com/swe-labs/pocket-studio) or from a local clone across Antigravity, Claude Code, Codex, Cursor, OpenCode, and 75+ harnesses:

```bash
# Install the full 12-skill suite from GitHub or a local checkout
npx skills add swe-labs/pocket-studio -a claude-code cursor
npx skills add ./pocket-studio -p -a claude-code cursor -y

# Or install individual roles / cohesive stack adapters
npx skills add swe-labs/pocket-studio --skill product-designer
npx skills add swe-labs/pocket-studio --skill go-hypermedia

# Restore team-pinned skills from skills-lock.json
npx skills install --frozen-lockfile

# Run a specialized external skill transiently without installing it to disk
npx skills use sveltejs/ai-tools@svelte-code-writer
```

Run local repo validation at any time:

```bash
python3 scripts/validate.py
```

---

## Two-Tier Artifact Handoffs

To keep target repositories clean while preserving context across multi-role tasks:

- **Ephemeral scratchpad (`.pocket-studio/`, gitignored)**: Working briefs, task checklists, QA/security audit reports, and handoff notes during active execution.
- **Durable docs (`docs/specs/`, `docs/adr/`)**: Promoted only for `Tier 1` features and `Tier 2` greenfield/architecture work so repos stay uncluttered on day-to-day fixes.

---

## Status & Implementation Roadmap

- **Current stage**: **Published (`v1.1.0`) at [`swe-labs/pocket-studio`](https://github.com/swe-labs/pocket-studio)** and indexed on [`skills.sh/swe-labs/pocket-studio`](https://skills.sh/swe-labs/pocket-studio) — all 12 skills validated via `scripts/validate.py` and GitHub Actions CI.
- **Phase 1 (Done)**: Vertical slice (`company-workflow`, `product-manager`, `product-designer`, `software-architect`, `frontend-engineer`, `skills/stacks/go-hypermedia`, `stack-catalog.md`, `detect_stack.py`) validated with `skills --list` discovery.
- **Phase 2 (Done)**: Full delivery loop (`backend-engineer`, `qa-engineer` + `discover_test_cmd.py`, `devops-engineer`, `technical-writer`, `security-engineer`, `code-review`, and `evals/evals.json` suites across all 12 skills).
- **Phase 3 (Done)**: Live-verified upstream pointers and measured execution token budgets (`svelte.dev/llms.txt` ~418 tok vs. `llms-full.txt` 327k–1.21M tok; `npx skills use` ~567–1,903 tok); hardened `detect_stack.py` for monorepos and bounded traversal.
- **Phase 4 (Done)**: Added Apache-2.0 `LICENSE`, `CHANGELOG.md`, `scripts/validate.py`, and `.github/workflows/ci.yml`; published to `swe-labs/pocket-studio`, verified CI + `skills.sh` indexing, and upgraded `security-engineer` + `qa-engineer` depth in `v1.1.0`. Optional `adapters/` remain deferred until concrete harness gaps appear.
