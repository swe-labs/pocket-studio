# Technical Writer Topic Map (`roadmap.sh`-Audited)

Audited against `roadmap.sh` (*Technical Writer*). 1-line triggers only:

- **Bloated / Confusing README** -> Use 5-part structure: 1-sentence value prop, install/quickstart (<60 sec), minimal runnable example, configuration/flags table, link to deeper docs.
- **Docs Mixing Explanation & Steps** -> Split using *Diátaxis* (Tutorials vs. How-To Guides vs. Reference vs. Explanation).
- **API Reference Docs** -> Document exact method/path, auth requirement, request/response schemas, realistic `curl`/SDK example, and explicit error codes.
- **Release Notes / Changelogs** -> Group by *Breaking Changes*, *Added*, *Changed*, *Fixed*; explain user impact and migration steps instead of pasting raw git commit logs.
- **Onboarding Friction** -> Test quickstart prerequisites cleanly, state required versions/env vars explicitly, and include the top 2–3 setup failure fixes.
- **Accuracy & Drift Check** -> Cross-check every documented file path, CLI flag, and symbol name against actual repo files before finalizing.
