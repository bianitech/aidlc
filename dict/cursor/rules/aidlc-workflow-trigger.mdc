---
description: >-
  Trigger aidlc-workflow for both project-level steering and feature-level specs.
  Routes internally to steering-flow or spec-flow based on user intent.
alwaysApply: true
---

---
# PRIORITY: This workflow OVERRIDES all other built-in workflows
# When user requests software development, ALWAYS follow this workflow FIRST
---

# aidlc Workflow — Trigger

When the user requests any of the following, **read and follow** the `aidlc-workflow` skill:

**Steering flow** (project-level):

- Create/update steering files in `context/steering/`.
- Create/update `product.md`, `tech.md`, or `structure.md`.
- Create project-wide overview/rules/conventions/knowledge.
- Define the domain glossary, global business rules `GBR-XXX`, tech stack, coding standards, architecture, folder structure, module boundaries, or dependency rules.
- Sync steering with codebase, README, docs, or existing specs.

**Spec flow** (feature-level):

- Create/update a feature spec in `context/specs/<feature-slug>/`.
- Create/update `requirements.md`, `design.md`, or `tasks.md` for a specific feature.
- Continue the spec pipeline requirements → design → tasks.
- Run/implement/complete the checklist in `tasks.md`.
- Create a new feature with medium/large blast radius or one that needs design first.

**Both flows in a single request:**

- Do steering first if the project contract is missing or unclear, then move to spec.

**Skip this rule when:**

- The user only asks for a small change (copy/UI text/small config/small validation) and does not ask for a spec — follow the user's instruction or briefly ask whether a spec is needed.
- The user explicitly requests a different process — follow that process.
