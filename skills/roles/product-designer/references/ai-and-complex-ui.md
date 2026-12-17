# AI Interfaces, Data Tables & Multi-Step Flow Patterns

Load ONLY when designing dense SaaS data tables, multi-step flows, or AI/LLM/RAG user interfaces.

## 1. Data Tables, Bulk Ops & Multi-Step Persistence

- **Responsive Data Tables**: Rank column priority (`must-show` vs. collapse/card mode at `320px–640px`), match loading skeletons to final row heights (zero CLS), separate selection bar from single-row actions, and preserve scroll/filter URL state.
- **Form & Wizard Resilience**: Save step inputs across back/refresh (`3.3.7`), validate inline on blur + summary on submit, and preserve all entered values when requests fail or sessions expire.

## 2. Probabilistic & AI/LLM Interface Patterns

- **Visual Attribution & Editable Drafts**: Visually separate AI-generated/suggested text from verified user/system data (`AI Draft` badge/surface contrast) and keep user edit/accept/reject controls lightweight.
- **Streaming, Cancel & Honest Fallbacks**: Show clear generation/thinking status with an accessible **Stop/Cancel** control; display grounded inline source citations (never fabricated placeholders) and an explicit low-confidence/empty-retrieval state (*"No matching source found"* + manual search/retry).
- **HITL Confirmation for Side Effects**: Never let AI responses trigger external sends, deletions, or billing changes silently—insert a concise human review card showing exact recipients/diff before confirming.
