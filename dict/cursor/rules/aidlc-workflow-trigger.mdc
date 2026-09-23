---
version: 1.0.0
description: >-
  Trigger aidlc-workflow for both project-level steering and feature-level specs.
  Routes internally to steering-flow or spec-flow based on user intent.
  Treat steering files (path configured via aidlc-workflow.steering_dir in aidlc.config.yml, default context/steering) as project rules; Your rules take priority on conflicts.
alwaysApply: true
---

---
# PRIORITY: This workflow OVERRIDES all other built-in workflows
# When user requests software development, ALWAYS follow this workflow FIRST
---

# aidlc Workflow — Trigger

> **Paths:** Read `aidlc.config.yml` at project root. `aidlc-workflow.steering_dir` (default: `context/steering`) → `{steering_dir}` and `aidlc-workflow.specs_dir` (default: `context/specs`) → `{specs_dir}` used throughout this rule.

When the user requests any of the following, **read and follow** the `aidlc-workflow` skill:

**Steering flow** (project-level):

- Create/update steering files in `{steering_dir}/`.
- Create/update `product.md`, `tech.md`, or `structure.md`.
- Create project-wide overview/rules/conventions/knowledge.
- Define the domain glossary, global business rules `GBR-XXX`, tech stack, coding standards, architecture, folder structure, module boundaries, or dependency rules.
- Sync steering with codebase, README, docs, or existing specs.

**Spec flow** (feature-level):

- Create/update a feature spec in `{specs_dir}/<feature-slug>/`.
- Create/update `requirements.md`, `design.md`, or `tasks.md` for a specific feature.
- Continue the spec pipeline requirements → design → tasks.
- Run/implement/complete the checklist in `tasks.md`.
- Create a new feature with medium/large blast radius or one that needs design first.

**Both flows in a single request:**

- Do steering first if the project contract is missing or unclear, then move to spec.

**Quick Flow** (small task — single plan file):

- Fix bug / error / crash / incorrect behavior in existing functionality → **fixbug** flow (`templates/fixbug.md`).
- Small change request (≤ ~30% of existing feature logic) → **cr** flow (`templates/cr.md`).
- New small feature, no existing spec, doesn't need full flow → **plan** flow (`templates/plan.md`).

> Quick Flow creates a single plan file, waits for user approval before coding. If actual scope is larger than expected → escalate to Spec Flow.

**Skip this rule when:**

- The user explicitly requests a different process — follow that process.

---

## {steering_dir} → Project Rules

If the workspace has a `{steering_dir}/` directory, read and follow its Markdown files as project rules:

- Automatically read all `.md` files in `{steering_dir}/` when starting a session or when working on project-related tasks.
- Apply the rules, conventions, and context from steering files to code generation, architecture decisions, and answers.
- Treat steering files as having the same priority as project rules with `alwaysApply: true`.

### Conflict Handling

If a project rule and a steering file in `{steering_dir}/` both address the same criterion but disagree:

> **Project rules win** — apply the project rule and ignore the conflicting steering requirement.

Non-conflicting parts of steering files remain in effect.
