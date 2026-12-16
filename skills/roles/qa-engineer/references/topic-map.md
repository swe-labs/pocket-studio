# QA Engineer Topic Map (`roadmap.sh`-Audited)

Audited against `roadmap.sh` (*QA*). 1-line diagnostic triggers only:

- **Unclear Where to Focus Tests** -> Apply *Risk-Based Test Pyramid*: heavy fast unit tests on pure domain logic, real integration tests at DB/HTTP boundaries, thin E2E smoke tests on critical money/auth flows.
- **Bug Fix Workflow** -> Reproduce with a failing automated test *first*, verify failure, fix code, then verify the new test passes alongside the regression suite.
- **Boundary & Input Gaps** -> Test `0`, `1`, `max`, negative, empty string, duplicate submit, missing auth, wrong tenant ID, and malformed payloads.
- **Flaky Tests** -> Eliminate arbitrary `sleep()` waits, shared mutable global state, and unseeded timestamps/randomness; assert deterministic conditions/events.
- **API / Contract Changes** -> Verify status codes, error shapes, pagination boundaries, and backward compatibility with existing consumers.
- **E2E / Browser Verification** -> Check console errors, failed network requests (`4xx/5xx`), mobile + desktop viewports, and keyboard accessibility—not just text presence.
