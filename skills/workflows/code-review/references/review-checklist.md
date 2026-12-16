# Multi-Lens Code Review Checklist & Severity Rubric

## Severity Rubric

- **Blocker**: Data loss, auth/tenant bypass, remote code/SQL/XSS injection, broken build/migration, or failing critical test. Must fix before merge.
- **High**: Edge-case crash, race condition, missing rollback/error handling, broken accessibility flow, or missing test coverage on core logic.
- **Medium**: Maintainability hazard, N+1 query risk, duplicated non-trivial logic, or missing loading/error UI state.
- **Note**: Optional clarity improvement—never block merge on style preference if project linters pass.

## Focused Verification Questions

1. **What fails when inputs are empty, duplicated, concurrent, or unauthorized?**
2. **If a migration fails halfway or code rolls back, does old code survive?**
3. **Did the change duplicate an existing helper in the repo?**
4. **Do tests assert real behavior rather than tautologies or over-mocked stubs?**
5. **Were unrelated existing comments/docs preserved?**
