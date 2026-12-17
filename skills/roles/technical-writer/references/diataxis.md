# Diátaxis Rubric & Documentation Style Guide

Never mix all four Diátaxis quadrants on one page—match the reader's intent:

| Mode | User Need | Tone & Structure | Avoid |
| :--- | :--- | :--- | :--- |
| **Tutorial** | *Learn by doing* | Guided step-by-step path reaching a verified working result safely | Listing every flag or debating design alternatives |
| **How-To Guide** | *Solve a concrete task* | Direct goal-oriented steps assuming basic familiarity | Teaching basics from scratch |
| **Reference** | *Look up exact specs* | Dry, accurate, schema-synced tables mirroring the actual codebase | Storytelling, opinions, or buried prerequisites |
| **Explanation** | *Understand why* | Architecture boundaries, trade-offs, and mental models | Copy-paste setup instructions |

## Style, Clarity & Verification Rules (Google Style Guide Aligned)

- **Voice & Scannability**: Use active voice, present tense, `"you"`, sentence-case headings, bold strictly for UI controls/emphasis, and monospace backticks for flags, paths, env vars, and code symbols.
- **Sanitized & Verified Snippets**: Verify commands/flags against repo source before publishing; use `<YOUR_TOKEN>`, `example.com`, and `localhost` rather than real secrets, personal hosts, or live user data.
- **Mermaid & Link Hygiene**: Quote node labels containing parentheses/brackets (`id["Worker (Retry)"]`) without HTML tags inside labels, and verify relative file links resolve cleanly.
