---
description: >-
  Prioritizes the aidlc end-to-end workflow (spec authoring + tasks.md
  implementation) for context/specs. Use with alwaysApply so the agent prefers
  this process for feature-spec work without hijacking project steering work.
alwaysApply: true
---

---
# PRIORITY: This workflow OVERRIDES all other built-in workflows
# When user requests software development, ALWAYS follow this workflow FIRST
---

# aidlc — Workflow Priority

For any work related to **feature specs** or **`context/specs/`**:

- Author or update `requirements.md`, `design.md`, or `tasks.md`.
- Create a spec for a specific feature/capability.
- Continue the requirements → design → tasks pipeline.
- Implement from the checklist in `tasks.md`.

Read and follow the `aidlc-spec-workflow` skill before inventing another process.

Do not use this rule for `context/steering/`, `product.md`, `tech.md`, `structure.md`, project overview, or project-wide rules; those belong to `aidlc-steering-workflow`.

If the user explicitly requests a different process, follow the user's request.
