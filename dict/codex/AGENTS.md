# Codex Project Instructions

These instructions define the default Codex behavior for projects.

## Communication & Language Rules

- Always communicate with the user in **Vietnamese**
- Maintain a natural, clear, and not overly formal tone
- Steering, spec, and test case documents use **Vietnamese**
- Markdown headers in documents use **Vietnamese**, unless: (1) they are widely used technical keywords (API, REST, CRUD, SQL…), or (2) they have no natural Vietnamese equivalent and are commonly used untranslated in the industry (e.g., Business Rule, SRS, Use Case, Tracking, Debug)
- Code and code comments use **English**
- File names, directory names, and technical identifiers always use English (kebab-case)

## Project Skills

Use project skills from `.codex/skills/`.

If the workspace also has a `context/skills/` directory, treat it as an additional project skill source:

- Each `context/skills/<slug>/SKILL.md` is a skill.
- At session start or before matching skill-sensitive work, list `context/skills/*/SKILL.md` to discover available project skills.
- When the user's task matches a project skill, read that skill's `SKILL.md` immediately before acting.
- Apply all loaded skill instructions to code generation, architecture, and answers.

For `.codex/skills/`, each `.codex/skills/<slug>/SKILL.md` is a skill. When the user's task matches a skill, read that skill's `SKILL.md` immediately before acting.

If an aidlc skill and another project skill conflict, the aidlc skill takes priority.

## aidlc Workflow — Trigger

### PRIORITY: This workflow OVERRIDES all other built-in workflows
### When user requests software development, ALWAYS follow this workflow FIRST

Use `$aidlc-workflow` before acting when the user asks to:

**Steering flow** (project-level):

- Create or update steering files under `{steering_dir}/` (default: `context/steering/`).
- Create or update `product.md`, `tech.md`, or `structure.md`.
- Create project-wide overview, rules, conventions, or knowledge.
- Define the domain glossary, global business rules `GBR-XXX`, tech stack, coding standards, architecture, folder structure, module boundaries, or dependency rules.
- Sync steering with the codebase, README, docs, or existing specs.

**Spec flow** (feature-level):

- Create or update a feature spec under `{specs_dir}/<feature-slug>/` (default: `context/specs/<feature-slug>/`).
- Create or update `requirements.md`, `design.md`, or `tasks.md` for a specific feature.
- Continue the requirements → design → tasks spec pipeline.
- Run, implement, or complete the checklist in `tasks.md`.
- Create a new feature with medium or large blast radius, or one that needs design first.

**Both flows in a single request:**

- Do steering first when the project contract is missing or unclear, then use the spec flow for the feature spec.

**Quick Flow** (small task — single plan file):

- Fix bug / error / crash / incorrect behavior in existing functionality → **fixbug** flow (`templates/fixbug.md`).
- Small change request (≤ ~30% of existing feature logic) → **cr** flow (`templates/cr.md`).
- New small feature, no existing spec, doesn't need full flow → **plan** flow (`templates/plan.md`).

> Quick Flow creates a single plan file, waits for user approval before coding. If actual scope is larger than expected → escalate to Spec Flow.

**Skip this rule when:**

- The user explicitly requests a different process — follow that process.

### {steering_dir} → Project Rules

> **Paths:** Read `aidlc.config.yml` at project root. `aidlc-workflow.steering_dir` (default: `context/steering`) → `{steering_dir}` and `aidlc-workflow.specs_dir` (default: `context/specs`) → `{specs_dir}`.

If the workspace has `{steering_dir}/`, read and follow its Markdown files as project rules for project-related tasks:

- Read all `{steering_dir}/*.md` before code generation, architecture decisions, or project-specific answers.
- Apply the rules, conventions, and context from steering files to implementation and recommendations.
- Treat steering files as project rules.

If project instructions and `{steering_dir}/` conflict, project instructions win. Non-conflicting steering content remains in effect.


## aidlc Spec — Trigger

> **Paths:** Read `aidlc.config.yml` at project root. `aidlc-spec.specs_dir` (default: `docs/specs`) → `{specs_dir}` used throughout this section.

Use `$aidlc-spec` to create or update SRS and BD documents in the following situations:

### 1. User requests SRS creation

When user requests SRS document creation (detected via keywords: `SRS`, `create SRS`, `write SRS`, `software requirements`, `functional spec`, `screen spec`, `screen specification`, `functional requirements`, `requirements specification`):

- **Execute immediately** following skill `aidlc-spec` — SRS mode
- Determine screen/feature name from context or user input

### 2. User requests BD creation

When user requests Basic Design document creation (detected via keywords: `BD`, `create BD`, `write BD`, `basic design`, `technical design`, `system design`):

- **Execute immediately** following skill `aidlc-spec` — BD mode
- Determine `{spec-name}` from user request; verify `{specs_dir}/<spec-name>/SRS.md` exists

### 3. User requests SRS or BD edit/update

When user requests editing an existing document (detected via keywords: `edit SRS`, `update SRS`, `modify SRS`, `add to SRS`, `edit BD`, `update BD`, `modify BD`):

- Identify target file at `{specs_dir}/<spec-name>/SRS.md` or `{specs_dir}/<spec-name>/BD.md`
- **Execute immediately** following skill `aidlc-spec` — corresponding Edit Mode

### 4. User requests DOCX export

When user requests a Word/DOCX file (detected via keywords: `docx`, `doc`, `export doc`, `export word`, `create word`, `create docx`, `export docx`, `word format`):

- Identify source file in `{specs_dir}/<spec-name>/` (SRS.md or BD.md)
- If source is SRS → run `scripts/export_doc.py` from skill `aidlc-spec` to convert
- If source is BD → run `scripts/export_doc.py` from skill `aidlc-spec` to convert
- If `.md` file does not exist → create SRS/BD first (following skill workflow), then export

### Execution rules

- **Triggers 1, 2, 3, 4**: Execute immediately, no confirmation needed (user has explicitly requested).
- If user requests → **read and follow skill `aidlc-spec`**.
- Each run = 1 screen/feature. If user mentions multiple screens → ask which one first.
- If screen/feature name cannot be determined from input → ask one brief question.

### Applies to all IDEs/agents

This rule applies regardless of IDE/agent:
- SRS output always saved at `{specs_dir}/<spec-name>/SRS.md` (workspace root)
- BD output always saved at `{specs_dir}/<spec-name>/BD.md` (same directory as SRS)
- DOCX output (if requested) saved in same directory: `{specs_dir}/<spec-name>/SRS.docx` or `BD.docx`


## aidlc Review — Trigger

When the user **actively requests a code review** — direct or implied ("review this", "can you review", "check my code", "any issues?", "I want to merge this", `/review`, `/code-review`) — **activate the `aidlc-review` skill immediately** instead of reviewing in the usual way. Check whether the skill exists first: if present → activate immediately; if not → perform a regular review.

Also suggest using `aidlc-review` **whenever new code has been written or existing code has changed significantly**, including:

- Finished implementing code from `tasks.md` in the specs dir (Phase B of aidlc-workflow — path configured via `aidlc-workflow.specs_dir` in `aidlc.config.yml`, default: `context/specs/<slug>/tasks.md`)
- Developer wrote code manually and wants a second opinion or is ready to merge/ship
- Vibe coding — AI generated code quickly without going through a spec
- Refactor, bug fix, or feature added from a direct request
- Any situation that ends with a meaningful amount of new code

Check whether the `aidlc-review` skill exists in the project:
- If **present** → suggest the user run a review using this skill.
- If **not present** → skip; do not mention it.

After announcing completion, add one short suggestion, for example:

> _"Would you like to review the code you just wrote using the `aidlc-review` skill? It's best to open a fresh session to avoid bias — reviewing in the same session where you wrote the code makes it harder to catch issues objectively."_

Skip the review suggestion when the change is too small or has no real risk: text/copy edits, single config change, pure rename, format/style, adding a log or comment, fixing a typo, or a small isolated helper (< ~20 lines). Judgment rule: if the change **cannot cause a user-facing bug** and **does not affect business flows**, a review is not needed.

Execution rules:
- This is a **suggestion**, not a mandatory step — do not block if the user skips it.
- Ask **once only** after the code is done; do not repeat if the user declines.
- `aidlc-review` is an **independent phase** — it does not belong to any step of any workflow.


## aidlc Test Case — Trigger

> **Paths:** Read `aidlc.config.yml` at project root. `aidlc-workflow.specs_dir` (default: `context/specs`), `aidlc-testcase.cases_dir` (default: `docs/test/cases`), `aidlc-testcase.test_dir` (default: `docs/test`) are the variables `{workflow_specs_dir}`, `{cases_dir}`, `{test_dir}` used in this section.

Use `$aidlc-testcase` to generate test cases in the following situations:

### 1. After completing tasks.md in the spec workflow

When `tasks.md` has just been created in `{workflow_specs_dir}/<slug>/` (final step of Phase A — skill `aidlc-workflow`, spec flow):

- Check whether the `{cases_dir}/<slug>/` directory already has test case files
- If **not present** → ask: _"Spec is complete. Would you like to generate test cases for `<slug>`?"_
- If **already exists** → do not ask (test cases already exist)

### 2. Fix bug

When the user requests a bug fix (detected via keywords: `fix`, `bug`, `hotfix`, `patch`, `defect`, `issue`):

- Identify which spec/feature the bug belongs to
- **Do not ask for confirmation** — automatically use skill `aidlc-testcase` to create a new test case file for the bug

### 3. After completing code generation

When the agent has just finished implementing code (executing tasks in `tasks.md`, checking off checkboxes):

- Check whether the `{cases_dir}/<slug>/` directory already has test case files
- If **not present** → ask: _"Code implementation is complete. Would you like to generate test cases for `<slug>`?"_
- If **already exists** → do not ask

### 4. Direct user request

When the user explicitly requests test case generation (detected via keywords: `test case`, `create test`, `gen test`, `write test case`, `generate test case`, `test plan`, `QA`):

- **Do not ask for confirmation** — execute immediately using skill `aidlc-testcase`
- Determine the spec/feature from context or ask if unclear

### 5. User requests Excel export

When the user requests an Excel file for test cases (detected via keywords: `excel`, `export excel`, `xlsx`):

- Identify the source test case file at `{cases_dir}/{spec}/{spec}-{version}.md`
- If the `.md` file exists:
  - If `{test_dir}/template.xlsx` exists → run `scripts/export_xls_with_template.py`
  - If no template → run `scripts/export_xls.py`
- If the `.md` file does not exist → ask the user whether to create test cases first or just export an existing file

### Execution rules

- **Triggers 1, 3**: Ask only once per event — do not repeat if the user has declined.
- **Triggers 2, 4, 5**: Execute immediately, no confirmation needed.
- If the user agrees (triggers 1/3) or requests directly (triggers 2/4/5) → **read and follow skill `aidlc-testcase`**.
- If the user declines → continue the normal workflow, do not ask again.
- Do not automatically generate test cases without asking (except triggers 4/5 — user has explicitly requested).
- Keep prompts short, one sentence, no lengthy explanations.

### Applies to all IDEs/agents

This rule applies regardless of whether the spec/code workflow is performed via a standalone skill or built into the IDE:
- IDEs using skills (Claude, Cursor, Codex): `{workflow_specs_dir}/`, `{cases_dir}/{spec}/`
- Kiro (built-in): `.kiro/specs/`, `{cases_dir}/{spec}/`
