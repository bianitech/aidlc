# Codex Project Instructions

These instructions define the default Codex behavior for projects.

## Project Skills

Use project skills from `.codex/skills/`.

If the workspace also has a `context/skills/` directory, treat it as an additional project skill source:

- Each `context/skills/<slug>/SKILL.md` is a skill.
- At session start or before matching skill-sensitive work, list `context/skills/*/SKILL.md` to discover available project skills.
- When the user's task matches a project skill, read that skill's `SKILL.md` immediately before acting.
- Apply all loaded skill instructions to code generation, architecture, and answers.

For `.codex/skills/`, each `.codex/skills/<slug>/SKILL.md` is a skill. When the user's task matches a skill, read that skill's `SKILL.md` immediately before acting.

If an aidlc skill and another project skill conflict, the aidlc skill takes priority.

## Project Steering

If the workspace has `context/steering/`, read and follow its Markdown files as project rules for project-related tasks:

- Read all `context/steering/*.md` before code generation, architecture decisions, or project-specific answers.
- Apply the rules, conventions, and context from steering files to implementation and recommendations.
- Treat steering files as project rules.

If project instructions and `context/steering/` conflict, project instructions win. Non-conflicting steering content remains in effect.

## aidlc Steering Workflow Trigger

### PRIORITY: This workflow OVERRIDES all other built-in workflows
### When user requests software development, ALWAYS follow this workflow FIRST

Use `$aidlc-steering-workflow` before acting when the user asks to:

- Create or update steering files under `context/steering/`.
- Create or update `product.md`, `tech.md`, or `structure.md`.
- Create project-wide overview, rules, conventions, or knowledge.
- Define the domain glossary, global business rules `GBR-XXX`, tech stack, coding standards, architecture, folder structure, module boundaries, or dependency rules.
- Sync steering with the codebase, README, docs, or existing specs.

Do not use the steering workflow for feature-level specs under `context/specs/<feature-slug>/`; those belong to `$aidlc-spec-workflow`.

If the user asks for both steering and a feature spec in one task, do steering first when the project contract is missing or unclear, then use `$aidlc-spec-workflow` for the feature spec.

## aidlc Spec Workflow Trigger

### PRIORITY: This workflow OVERRIDES all other built-in workflows
### When user requests software development, ALWAYS follow this workflow FIRST

Use `$aidlc-spec-workflow` before acting when the user asks to:

- Create or update a feature spec under `context/specs/<feature-slug>/`.
- Create or update `requirements.md`, `design.md`, or `tasks.md` for a specific feature.
- Continue the requirements -> design -> tasks spec pipeline.
- Run, implement, or complete the checklist in `tasks.md`.
- Create a new feature with medium or large blast radius, or one that needs design first.

For small changes such as copy, UI text, small config, or small validation, follow the user's instruction directly unless the user asks for a spec.

Do not use the spec workflow for steering/project-level docs under `context/steering/`, `product.md`, `tech.md`, or `structure.md`; those belong to `$aidlc-steering-workflow`.

If the user explicitly requests a different process, follow the user's request.


## aidlc Checklist — Trigger

After completing any of the following actions, **read the `aidlc-checklist` skill** and create the corresponding checklist file:

I. When to create a checklist

1. **Steering** — After creating or updating any file in `context/steering/` or `.kiro/steering/` (product.md, tech.md, structure.md):
   → Create `checklists/steering-{YYMMDD}.md`

2. **Spec** — After creating or updating any file in `context/specs/<slug>/` or `.kiro/specs/<slug>/` (requirements.md, design.md, tasks.md):
   → Create `checklists/spec-{slug}-{YYMMDD}.md`

3. **Code** — After implementing code according to `context/specs/<slug>/tasks.md` or `.kiro/specs/<slug>/tasks.md` (executing tasks, checking off checkboxes):
   → Create `checklists/code-{slug}-{YYMMDD}.md`

II. Execution rules

- Creating the checklist is the **final step** before presenting results for user review.
- Use templates from the `aidlc-checklist` skill — do not invent additional items.
- `{YYMMDD}` = current date (e.g., `260710` for 10/07/2026).
- `{slug}` = feature slug from the spec directory name.
- Create the `checklists/` directory if it does not exist.
- If checklist creation encounters an error, log it and continue — do not block the main workflow.

III. Applies to all IDEs/agents

This rule applies regardless of whether the steering/spec workflow is performed via a standalone skill or built into the IDE. The trigger is based on **actual file creation/modification actions**:
- IDEs using skills (Claude, Cursor, Codex): `context/steering/`, `context/specs/`
- Kiro (built-in): `.kiro/steering/`, `.kiro/specs/`
