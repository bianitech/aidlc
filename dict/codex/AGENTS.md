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


## aidlc Test Case — Trigger

Use `$aidlc-testcase` to generate test cases in the following situations:

### 1. After completing tasks.md in the spec workflow

When `tasks.md` has just been created in `context/specs/<slug>/` (final step of Phase A — skill `aidlc-spec-workflow`):

- Check whether `docs/test/cases/<slug>.md` already exists
- If **not present** → ask: _"Spec is complete. Would you like to generate test cases for `<slug>`?"_
- If **already exists** → do not ask (test cases already exist)

### 2. Fix bug

When the user requests a bug fix (detected via keywords: `fix`, `bug`, `hotfix`, `patch`, `defect`, `issue`):

- Identify which spec/feature the bug belongs to
- Ask: _"Would you like to add test cases for this bug to `docs/test/cases/<slug>.md`?"_
- If the user agrees → use skill `aidlc-testcase` with the fix bug flow (append new cases to existing file)

### 3. After completing code generation

When the agent has just finished implementing code (executing tasks in `tasks.md`, checking off checkboxes):

- Check whether `docs/test/cases/<slug>.md` already exists
- If **not present** → ask: _"Code implementation is complete. Would you like to generate test cases for `<slug>`?"_
- If **already exists** → do not ask

### 4. Direct user request

When the user explicitly requests test case generation (detected via keywords: `test case`, `create test`, `gen test`, `write test case`, `generate test case`, `test plan`, `QA`):

- **Do not ask for confirmation** — execute immediately using skill `aidlc-testcase`
- Determine the spec/feature from context or ask if unclear

### 5. User requests Excel export

When the user requests an Excel file for test cases (detected via keywords: `excel`, `export excel`, `xlsx`):

- Identify the source test case file in `docs/test/cases/`
- If the `.md` file exists → run `scripts/generate_excel.py` from skill `aidlc-testcase` to convert
- If the `.md` file does not exist → ask the user whether to create test cases first or just export an existing file

### Execution rules

- **Triggers 1, 2, 3**: Ask only once per event — do not repeat if the user has declined.
- **Triggers 4, 5**: Execute immediately, no confirmation needed.
- If the user agrees (triggers 1/2/3) or requests directly (triggers 4/5) → **read and follow skill `aidlc-testcase`**.
- If the user declines → continue the normal workflow, do not ask again.
- Do not automatically generate test cases without asking (except triggers 4/5 — user has explicitly requested).
- Keep prompts short, one sentence, no lengthy explanations.

### Applies to all IDEs/agents

This rule applies regardless of whether the spec/code workflow is performed via a standalone skill or built into the IDE:
- IDEs using skills (Claude, Cursor, Codex): `context/specs/`, `docs/test/cases/`
- Kiro (built-in): `.kiro/specs/`, `docs/test/cases/`
