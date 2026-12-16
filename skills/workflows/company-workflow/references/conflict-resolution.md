# Cross-Role Conflict Resolution

Apply this strict precedence hierarchy when recommendations collide:

1. **Security & Data Integrity** (`security-engineer`, auth/RBAC, data loss prevention)
   - Never ship unauthenticated mutations, leaky tenant queries, or unsafe migrations for speed or UX convenience.
2. **User & Product Acceptance Criteria** (`product-manager`)
   - Do not over-architect features that violate scope/non-goals or miss core user outcomes.
3. **Accessibility (WCAG 2.2 AA)** (`product-designer` / `frontend-engineer` / `qa-engineer`)
   - Keyboard navigation, focus visibility, semantic landmarks, and contrast override purely decorative styling.
4. **Architectural Maintainability** (`software-architect`)
   - Clean boundaries, explicit contracts, and testable modules override quick copy-paste shortcuts once features grow past prototypes.
5. **Visual Polish** (`product-designer` / `frontend-engineer`)
   - Refine hierarchy, spacing, and micro-interactions within the constraints above.

## Resolving Deadlocks

Document the rejected alternative and reasoning in 3–5 bullets inside `.pocket-studio/plan.md` (or the active ADR for Tier 2 work) rather than silently compromising higher-priority invariants.
