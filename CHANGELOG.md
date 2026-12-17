# Changelog

All notable changes to Pocket Studio are documented in this file.

## [1.1.0] - 2026-12-17

### Added
- **`qa-engineer`**: Added conditional playbooks [test-engineering.md](./skills/roles/qa-engineer/references/test-engineering.md) (shift-left testability reviews, equivalence partitioning/BVA/state-transition test design, API contracts, real-DB migration checks, flaky test root-cause triage, exploratory charters, verification ledger) and [browser-testing.md](./skills/roles/qa-engineer/references/browser-testing.md) (Brave/Chrome/Firefox debug-mode commands, console/network/persistence assertions, profile isolation, and untrusted browser content boundaries).

### Changed
- **`security-engineer`**: Removed output severity truncation so all confirmed findings (`Critical`–`Low`) get full source-backed `Location / Scenario / Fix` detail; added scope modes (`Diff` / `STRIDE Threat Model` / `Full Pre-Launch Audit`), no-speculation evidence contract, stored state-lifecycle & revocation checks, OAuth/JWT pinning, CI/CD & supply-chain (A03/A08), untrusted parsers/ReDoS/`ZipSlip`, A10 fail-open error handling, audit logging, and AI/LLM boundary checks across [SKILL.md](./skills/roles/security-engineer/SKILL.md), [topic-map.md](./skills/roles/security-engineer/references/topic-map.md), and [threat-audit.md](./skills/roles/security-engineer/references/threat-audit.md).
- **`qa-engineer` & `ARCHITECTURE.md`**: Updated [SKILL.md](./skills/roles/qa-engineer/SKILL.md), [topic-map.md](./skills/roles/qa-engineer/references/topic-map.md), [evals.json](./skills/roles/qa-engineer/evals/evals.json), and [ARCHITECTURE.md](./ARCHITECTURE.md) to reflect full SDET + security engineering coverage.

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
