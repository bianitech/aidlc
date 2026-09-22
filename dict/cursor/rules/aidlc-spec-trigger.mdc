---
version: 1.1.0
description: Trigger aidlc-spec skill to create or update SRS and BD documents when user requests software requirements specification, basic design, screen specification, or functional requirements
alwaysApply: true
---

# aidlc Spec — Trigger

> **Paths:** Read `aidlc.config.yml` at project root. `aidlc-spec.specs_dir` (default: `docs/specs`) → `{specs_dir}` used throughout this rule.

## When to activate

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

## Execution rules

- **Triggers 1, 2, 3, 4**: Execute immediately, no confirmation needed (user has explicitly requested).
- If user requests → **read and follow skill `aidlc-spec`**.
- Each run = 1 screen/feature. If user mentions multiple screens → ask which one first.
- If screen/feature name cannot be determined from input → ask one brief question.

## Applies to all IDEs/agents

This rule applies regardless of IDE/agent:
- SRS output always saved at `{specs_dir}/<spec-name>/SRS.md` (workspace root)
- BD output always saved at `{specs_dir}/<spec-name>/BD.md` (same directory as SRS)
- DOCX output (if requested) saved in same directory: `{specs_dir}/<spec-name>/SRS.docx` or `BD.docx`
