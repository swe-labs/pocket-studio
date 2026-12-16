# Changelog

All notable changes to Pocket Studio are documented in this file.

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
