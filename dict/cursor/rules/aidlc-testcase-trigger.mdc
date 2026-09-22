---
description: Trigger aidlc-testcase skill to generate test cases after spec completion, fix bug, code generation, or user request
alwaysApply: true
---

# aidlc Test Case — Trigger

> **Paths:** Read `aidlc.config.yml` at project root. `aidlc-workflow.specs_dir` (default: `context/specs`), `aidlc-testcase.cases_dir` (default: `docs/test/cases`), `aidlc-testcase.test_dir` (default: `docs/test`) are the variables `{workflow_specs_dir}`, `{cases_dir}`, `{test_dir}` used in this rule.

## When to trigger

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

## Execution rules

- **Triggers 1, 3**: Ask only once per event — do not repeat if the user has declined.
- **Triggers 2, 4, 5**: Execute immediately, no confirmation needed.
- If the user agrees (triggers 1/3) or requests directly (triggers 2/4/5) → **read and follow skill `aidlc-testcase`**.
- If the user declines → continue the normal workflow, do not ask again.
- Do not automatically generate test cases without asking (except triggers 4/5 — user has explicitly requested).
- Keep prompts short, one sentence, no lengthy explanations.

## Applies to all IDEs/agents

This rule applies regardless of whether the spec/code workflow is performed via a standalone skill or built into the IDE:
- IDEs using skills (Claude, Cursor, Codex): `{workflow_specs_dir}/`, `{cases_dir}/{spec}/`
- Kiro (built-in): `.kiro/specs/`, `{cases_dir}/{spec}/`
