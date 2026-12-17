# Dynamic Stack Catalog (Zero Startup Bloat)

Pocket Studio avoids duplicating vendor documentation locally. Resolve technology guidance in this order:

1. **Targeted Live Docs (Auto — Tier 2)**: Consult small `llms.txt` index files (`<= 3.5k` tokens) to pick 1–2 relevant doc links, or call scoped framework MCP tools / Context7 (`ctx7` via `npx` / `pnpm dlx` / `bunx`).
   - **Hard Token Guard**: Never ingest raw `llms-full.txt` or giant markdown dumps whole (measured live: `svelte.dev/llms-full.txt` ~327k tok, `nextjs.org/docs/llms-full.txt` ~1.21M tok, `templ.guide/llms.md` ~60.3k tok, `nextjs.org/docs/llms.txt` ~13.6k tok, `docs.nestjs.com/llms.txt` ~13.0k tok). Search/grep those files or use MCP/Context7 for the exact topic (`~500–2,000` tokens).
2. **Prompted External Skill (User Consent — Tier 3)**: Ask the user before running transiently (`<runner> skills use <owner>/<repo>@<skill>`, measured ~567–1,903 tokens per skill with zero disk install) or installing (`<runner> skills add <owner>/<repo> --skill <skill>`). Prefer the `package_manager` reported by `detect_stack.py` (`npx`, `pnpm dlx`, or `bunx`).

## Verified Stack Pointers

| Stack / Tech | Detection Signal | Tier 2: Live Docs / MCP | Tier 3: Upstream Skill Pointer (Prompt First) |
| :--- | :--- | :--- | :--- |
| **Go + Templ + HTMX + Alpine.js + Datastar** | `go.mod` + `.templ` / `hx-` / `x-data` / `data-signals` / `data-bind` | `https://templ.guide/llms.md` *(section-grep only; ~60.3k tok full)*, `https://htmx.org`, `https://data-star.dev` *(web search/Context7)* | Local adapter: `go-hypermedia` skill + optional `samber/cc-skills-golang@golang-code-style` / `@golang-testing` / `@golang-error-handling` |
| **Svelte / SvelteKit** | `svelte`, `@sveltejs/kit`, `svelte.config.*` | `@sveltejs/mcp` (`https://mcp.svelte.dev/mcp` or `<runner> -y @sveltejs/mcp`), `https://svelte.dev/llms.txt` *(~418 tok index)* | `sveltejs/ai-tools@svelte-code-writer` *(~567 tok)*, `sveltejs/ai-tools@svelte-core-bestpractices`, `huntabyte/shadcn-svelte@shadcn-svelte` |
| **React / Next.js** | `react`, `next`, `next.config.*` | `https://nextjs.org/docs/llms.txt` *(~13.6k tok index — grep only)*, `next-devtools-mcp`, Context7 | `vercel-labs/agent-skills@vercel-react-best-practices` *(~1.9k tok)*, `wshobson/agents@nextjs-app-router-patterns` |
| **Tailwind CSS & shadcn/ui** | `tailwindcss`, `components.json` | `shadcn@latest mcp` (`https://ui.shadcn.com/docs/mcp`), `https://ui.shadcn.com/llms.txt` *(~3.06k tok)*, Context7 | `vercel-labs/agent-skills@web-design-guidelines` *(~607 tok)*, `wshobson/agents@tailwind-design-system` |
| **Brand / Editorial & Motion UI** | Marketing launches, GSAP / Lenis / ScrollTrigger requests | GSAP / Lenis docs via Context7; local `gsap-*` skills if installed | `anthropics/skills@frontend-design`, `vercel-labs/agent-skills@web-design-guidelines` |
| **TypeScript** | `tsconfig.json` / `typescript` | TypeScript handbook / Context7 | `microsoft/typescript-skills` (`typescript-strict`, `typescript-build-references`, `typescript-publish-types`), `wshobson/agents@typescript-advanced-types` |
| **Node.js Backend / NestJS** | `@nestjs/core`, `nest-cli.json`, `express`, `fastify` | `https://nestjs.com/llms.txt` *(~1.65k tok)*, `@nestjs/mcp`, Context7 | `nestjs/agent-skills` (`nestjs`, `nestjs-feature`, `nestjs-auth`, `nestjs-data`, `nestjs-testing`, `nestjs-production`), `wshobson/agents@nodejs-backend-patterns` |
| **Python / FastAPI** | `pyproject.toml`, `requirements.txt`, `fastapi` | FastAPI docs / Context7 | Search via `skills find fastapi` / `python` (`npx` / `pnpm dlx`) before adding |
| **PostgreSQL / SQL** | `pg`, `postgres`, `pgx`, `sqlc`, `drizzle`, `prisma`, `.sql` | Context7 / Postgres or Supabase MCP | `supabase/agent-skills@supabase-postgres-best-practices` *(~890 tok)*, `neondatabase/agent-skills@neon-postgres` |
| **Rust** | `Cargo.toml` | `rust-analyzer` MCP, `rustdoc` `llms.txt`, Context7 | `apollographql/skills@rust-best-practices`, `leonardomso/rust-skills`, `actionbook/rust-skills` |
| **Terraform / OpenTofu & Kubernetes** | `*.tf`, `*.tofu`, `Chart.yaml`, `kustomization.*` | OpenTofu/Terraform/Kubernetes docs + Context7 *(+ load `references/iac-and-k8s.md` from `devops-engineer` skill)* | `antonbabenko/terraform-skill` |
| **Browser QA / E2E / AppSec / Docs / PRs** | Live UI / Playwright / SAST / PR / docs tasks | Prefer CLI over verbose MCP schemas (`--remote-debugging-port=9222`) | Browser: `vercel-labs/agent-browser@agent-browser`, `microsoft/playwright-cli@playwright-cli`, `chromedevtools/chrome-devtools-mcp@chrome-devtools-cli`; E2E: `wshobson/agents@e2e-testing-patterns`; AppSec: `redhatproductsecurity/prodsec-skills@semgrep`; PR/Docs: `mattpocock/skills@code-review`, `riekelt/technical-writer` |
| **Other / Specialized Domains** (Stripe, SEO, etc.) | Repo files or user prompt | Official `llms.txt`, Context7, web search | Run `skills find <topic>` and ask user before `skills use` / `add` (`npx` / `pnpm dlx` / `bunx`) |
