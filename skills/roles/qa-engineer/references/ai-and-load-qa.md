# AI Golden Evals & Load Smoke Verification

Load ONLY when testing AI/LLM/RAG workflows or verifying non-functional load/backpressure budgets.

## 1. AI / LLM Behavioral Eval Regressions

- **Threshold Evals Over Exact String Matching**: Run offline **Golden Eval Datasets** (happy paths, edge prompts, indirect prompt-injection probes) checking release-gate pass rates and groundedness ceilings (`product-manager` `ai-specs.md`) instead of fragile substring assertions on model prose.
- **Honest Failure, HITL & Stream Aborts**: Assert empty/zero-match RAG retrieval returns explicit *"no source found"* fallbacks (never fabricated citations), verify deterministic schema validation of model tool args, verify side-effect actions require **Human-in-the-Loop (HITL)** confirmation, and confirm client stream aborts cancel upstream LLM generation.

## 2. Smoke Load & Backpressure Sanity

- **Peak-RPS Smoke (`k6` / Artillery / Vegeta)**: Verify `p95`/`p99` latency targets, DB pool saturation stability, and clean **`429 Too Many Requests` + `Retry-After`** enforcement under burst load before cascading timeouts occur.
