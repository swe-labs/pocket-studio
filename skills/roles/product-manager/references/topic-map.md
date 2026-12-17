# Product Manager Topic Map (`roadmap.sh`-Audited)

Audited against `roadmap.sh` (*Product Manager*), SVPG (*Four Big Risks*), Continuous Discovery (*Opportunity Solution Tree*), and *Shape Up*. 1-line triggers only:

- **Ambiguous Idea / Greenfield Bet** -> Start with JTBD, Opportunity Solution Tree, *Four Big Risks*, and cheapest falsifiable assumption test -> [prd.md](./prd.md).
- **Feature Bloat / Scope Overreach** -> Set *Shape Up* fixed Appetite, call out Rabbit Holes, score via *MoSCoW*/*RICE*, enforce `>= 3` Non-Goals -> [prd.md](./prd.md).
- **SaaS Edge Bugs Before Coding** -> Check RBAC matrix, plan/quota/dunning edge states, GDPR/soft deletion semantics, and feature-flag rollout -> [prd.md](./prd.md).
- **AI / LLM / RAG Feature Specs** -> Specify Golden Eval dataset + release pass gate, RAG/low-confidence fallbacks, TTFT/cost budget, and HITL gates -> [ai-specs.md](./ai-specs.md).
- **Requirements Testability** -> Observable *Given/When/Then* across happy, empty, invalid, denied, and partial-failure paths -> [prd-template.md](../assets/prd-template.md).
- **Metrics & Anti-Vanity Check** -> Pair 1 Activation/Retention metric + tracked events with strict Guardrail counter-metrics (`5xx`, `p99`, cost, tickets) -> [prd.md](./prd.md).
- **Pricing / Trade-Off Calls** -> Ask `<= 5` high-leverage questions with recommended defaults; weigh *User Impact vs. Build Cost vs. Maintenance Burden*.

## Intentionally Out of Scope (Corporate / Non-Code Tasks)

Do not invent enterprise board OKR slide decks, sales-enablement battlecards, or multi-quarter HR staffing spreadsheets.
