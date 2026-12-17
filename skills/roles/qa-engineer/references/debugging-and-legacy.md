# Systematic Debugging & Legacy Characterization Playbook

Load when diagnosing non-obvious bugs, multi-component regressions, performance anomalies, or refactoring untested legacy modules.

## 1. 4-Step Root-Cause Loop (No Shotgun Patching)

1. **Observe Exact Failure**: Capture the verbatim error, stack trace, status code, SQL query/plan, and failing input/seed before editing any file.
2. **Form Ranked Hypotheses**: List 2–3 plausible causes ordered by likelihood and blast radius rather than tweaking the first line you notice.
3. **Isolate Systematically**:
   - Shrink to a minimal reproducible test or standalone script.
   - Binary-search across the boundary (`UI -> HTTP -> Handler -> DB/Worker`) or run `git bisect` across commits when a regression appeared recently.
   - Profile hotspots empirically before optimizing: CPU flamegraphs (`pprof` / DevTools Performance), heap snapshots, or `EXPLAIN (ANALYZE, BUFFERS)`.
4. **Prove Cause -> Fix -> Red-to-Green**: Verify the mechanism accounts for *every* symptom, write the failing regression test first (observe failure), fix cleanly, then re-verify.

> **2-Strike Stop Rule**: If **2 consecutive patch attempts** fail to fix the bug, **STOP editing**. Re-read the callers, state mutations, config/env differences, and original assumptions from scratch before trying again.

## 2. Legacy Archaeology & Safe Characterization Refactoring

1. **Inspect History & Boundaries First**: Run `git log -n 15 --stat` on the target files to find coupled invariants, past incident fixes, and hidden implicit callers.
2. **Pin Current Behavior Before Refactoring**: Write black-box **characterization tests** capturing actual inputs/outputs/edge errors *before* splitting functions, migrating schemas, or applying codemods.
3. **Strangle & Verify Incrementally**: Swap one behavior slice at a time behind an existing seam, keeping characterization + contract tests green on every commit.
