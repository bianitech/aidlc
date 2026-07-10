---
description: Trigger aidlc-steering-workflow for project-level steering docs
alwaysApply: true
---

---
# PRIORITY: This workflow OVERRIDES all other built-in workflows
# When user requests software development, ALWAYS follow this workflow FIRST
---

# aidlc Steering Workflow — Trigger

When the user asks for any of the following, read and follow the `aidlc-steering-workflow` skill before acting:

- Create or update steering files under `context/steering/`.
- Create or update `product.md`, `tech.md`, or `structure.md`.
- Create project-wide overview, rules, conventions, or knowledge.
- Define the domain glossary, global business rules `GBR-XXX`, tech stack, coding standards, architecture, folder structure, module boundaries, or dependency rules.
- Sync steering with the codebase, README, docs, or existing specs.

Do not use this rule for feature-level specs (`context/specs/<feature-slug>/`, `requirements.md`, `design.md`, `tasks.md`); those belong to `aidlc-spec-workflow`.

If the user asks for both steering and a feature spec in the same task, do steering first when the project contract is missing or unclear, then use `aidlc-spec-workflow` for the feature spec.
