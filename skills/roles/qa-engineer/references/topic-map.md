# QA Engineer Topic Map (`roadmap.sh` & SDET-Audited)

Audited against `roadmap.sh` (*QA*) and modern SDET practices. 1-line diagnostic triggers only:

- **Vague Story / Untestable Code** -> *Shift-Left*: challenge missing error/edge acceptance criteria and flag hardcoded clocks, singletons, or unmockable SDK calls early.
- **Unclear Where to Focus Tests** -> Apply *Risk-Based Test Pyramid*: heavy fast unit tests on pure domain rules, real integration/DB tests at boundaries, thin E2E smoke tests on auth/money/core flows.
- **Bug Fix Workflow** -> Reproduce with a failing automated test *first*, observe failure, apply fix, then verify the regression suite passes.
- **Boundary & State Gaps** -> Combine *Equivalence Partitioning / BVA* (`0`, `1`, `max`, Unicode, negative, empty) with *State Transition* checks (`expired`, `revoked`, duplicate submit, wrong tenant).
- **Flaky Tests** -> Diagnose async timing races, shared mutable DB/global state, or unseeded clocks; never mask with `sleep()` or blind `.retry()`.
- **API / Contract & DB Changes** -> Verify status codes, error schemas, pagination cursors, consumer contracts, and real-DB migrations/constraints (not fake mocked repos).
- **E2E / Debug Browser UI Checks** -> Use low-token CLI browsers (`agent-browser` CDP for Brave/Chrome, `playwright-cli` for Firefox) in isolated profiles; assert console errors, `4xx/5xx` requests, reload persistence, mobile `375px` overflow, and a11y.
- **Pre-Release Risk** -> Run a brief *Exploratory Charter* (refresh mid-submit, back button, slow 3G/offline) and output a factual **Verification Ledger**.

## Intentionally Out of Scope (Corporate / Non-Code Tasks)

Do not invent TestRail/Jira spreadsheet administration, manual crowd-QA team coordination, physical device-lab logistics, or distributed multi-week load-test clusters.
