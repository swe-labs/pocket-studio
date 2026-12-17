# Changelog

All notable changes to Pocket Studio are documented in this file.

## [1.0.1] - 2026-12-17

### Changed
- **`security-engineer`**: Added token-efficient severity compression (`Critical`/`High` full detail, `Medium` 2–3 lines, `Low` 1-line summary), local scanner checks (`govulncheck`, `npm audit`, `cargo audit`, `gitleaks`), and 4 generalized checks in [threat-audit.md](./skills/roles/security-engineer/references/threat-audit.md) (asymmetric CPU/disk DoS & `MaxBytesReader`, proxy trust/`X-Forwarded-*` & `Cache-Control: private, no-store`, seeded default credentials/CSPRNG crypto hygiene, and TOCTOU/race conditions).
- **`qa-engineer` & `stack-catalog.md`**: Added low-token CLI browser debug-mode escalation (`vercel-labs/agent-browser@agent-browser` for Brave/Chrome CDP, `microsoft/playwright-cli@playwright-cli` for Firefox/cross-browser, `chromedevtools/chrome-devtools-mcp@chrome-devtools-cli` for deep DevTools diagnostics) ahead of verbose MCP fallbacks.

## [1.0.0] - 2026-12-16

### Added
- **Architecture & Documentation**:
  - Added [README.md](./README.md), [ARCHITECTURE.md](./ARCHITECTURE.md) (7-deliverable blueprint), and Apache-2.0 [LICENSE](./LICENSE).
- **Lean 11-Skill Baseline + Hypermedia Stack Adapter**:
  - Workflows: `company-workflow` (complexity gating, two-tier artifacts, conflict precedence, `detect_stack.py`, `stack-catalog.md`) and `code-review` (multi-lens PR verification).
  - Core roles: `product-manager`, `product-designer`, `software-architect`, `frontend-engineer`, `backend-engineer`, `qa-engineer` (with `discover_test_cmd.py`), `devops-engineer`, and `technical-writer`.
  - Specialist role: `security-engineer`.
  - Stack adapter: `go-hypermedia` (unifying Go + Templ + HTMX + Alpine.js + Datastar).
- **Dynamic Zero-Bloat Context Engine**:
  - `stack-catalog.md` dynamic upstream pointer catalog covering Svelte/SvelteKit, React/Next.js, Tailwind/shadcn, TypeScript, NestJS, PostgreSQL, and Rust with measured `llms.txt` token thresholds.
  - `roadmap.sh`-audited `references/topic-map.md` heuristic trigger indexes inside every role skill.
- **Validation & CI**:
  - Added `evals/evals.json` suites (60 test cases across all 12 skills: 3 positive triggers + 2 negative boundary triggers each).
  - Added [scripts/validate.py](./scripts/validate.py) and [.github/workflows/ci.yml](./.github/workflows/ci.yml).
