---
description: Trigger aidlc-test-case skill to generate test cases after spec completion, fix bug, code generation, or user request
alwaysApply: true
---

# aidlc Test Case — Trigger

## When to trigger

### 1. After completing tasks.md in the spec workflow

When `tasks.md` has just been created in `context/specs/<slug>/` (final step of Phase A — skill `aidlc-workflow`, spec flow):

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

## Execution rules

- **Triggers 1, 2, 3**: Ask only once per event — do not repeat if the user has declined.
- **Triggers 4, 5**: Execute immediately, no confirmation needed.
- If the user agrees (triggers 1/2/3) or requests directly (triggers 4/5) → **read and follow skill `aidlc-testcase`**.
- If the user declines → continue the normal workflow, do not ask again.
- Do not automatically generate test cases without asking (except triggers 4/5 — user has explicitly requested).
- Keep prompts short, one sentence, no lengthy explanations.

## Applies to all IDEs/agents

This rule applies regardless of whether the spec/code workflow is performed via a standalone skill or built into the IDE:
- IDEs using skills (Claude, Cursor, Codex): `context/specs/`, `docs/test/cases/`
- Kiro (built-in): `.kiro/specs/`, `docs/test/cases/`
