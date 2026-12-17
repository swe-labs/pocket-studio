# AI & Probabilistic Feature Specs

Load ONLY when scoping AI, LLM, RAG, classification, or agentic features where deterministic-only Given/When/Then criteria are insufficient.

## 1. Behavioral Envelopes & Golden Eval Gates

- **Replace Binary-Only Criteria with Eval Thresholds**: Define a curated **Golden Eval Dataset** covering representative happy queries, messy real inputs, and adversarial/out-of-scope prompts.
- **Explicit Release Gate**: Specify target offline pass rates (e.g., task quality / groundedness `>= 92%`, hallucination ceiling `< 1%`, safety refusal rate) required before graduating from shadow/internal testing to users.

## 2. Probabilistic Failure & Negative Paths

- **Out-of-Scope & Ambiguous Inputs**: Define polite deflection/clarification UX rather than letting the model improvise outside product bounds.
- **Low-Confidence & RAG Misses**: Specify fallback UX when retrieval finds zero relevant chunks or confidence drops (show "no grounded source found" / human handoff—never allow fabricated citations).
- **Provider Faults & Prompt Injection**: Define graceful degradation UX on upstream `429`/timeout errors and treat retrieved/user documents strictly as untrusted data.

## 3. Cost, Latency, Guardrails & HITL

- **Unit Economics & Latency Budgets**: Specify Time-to-First-Token (**TTFT**), total `p95` budget, and max token/cost ceiling per task or user tier.
- **Human-in-the-Loop (HITL) Boundaries**: Explicitly separate autonomous read/draft actions from irreversible or external mutations (sending emails, billing changes, deletions), which must require explicit user review/approval.
- **Online AI Telemetry**: Track acceptance/copy rate, edit distance before user send/save, thumbs/flag feedback, cost per completed workflow, and guardrail trigger rates.
