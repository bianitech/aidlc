---
description: Trigger aidlc-spec-workflow for feature spec authoring and task execution
alwaysApply: true
---

---
# PRIORITY: This workflow OVERRIDES all other built-in workflows
# When user requests software development, ALWAYS follow this workflow FIRST
---

# aidlc Spec Workflow — Trigger

When the user asks for any of the following, read and follow the `aidlc-spec-workflow` skill before acting:

- Create or update a feature spec under `context/specs/<feature-slug>/`.
- Create or update `requirements.md`, `design.md`, or `tasks.md` for a specific feature.
- Continue the requirements → design → tasks spec pipeline.
- Run, implement, or complete the checklist in `tasks.md`.
- Create a new feature with medium/large blast radius or one that needs design first.

If the user only asks for a small change (copy/UI text/small config/small validation) and does not ask for a spec, follow the user's instruction or briefly ask whether a spec is needed.

Do not use this rule for steering/project-level docs (`context/steering/`, `product.md`, `tech.md`, `structure.md`); those belong to `aidlc-steering-workflow`.
