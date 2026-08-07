---
description: >-
  Trigger aidlc-srs skill to generate SRS document when user requests software
  requirements specification, screen specification, or functional requirements.
  Supports create, edit, and DOCX export modes.
alwaysApply: true
---

# aidlc SRS — Trigger

## When to activate

### 1. User requests SRS creation

When user requests SRS document creation (detected via keywords: `SRS`, `create SRS`, `write SRS`, `software requirements`, `functional spec`, `screen spec`, `screen specification`, `functional requirements`, `requirements specification`):

- **Execute immediately** following skill `aidlc-srs`
- Determine screen/feature name from context or user input

### 2. User requests SRS edit/update

When user requests editing an existing SRS (detected via keywords: `edit SRS`, `update SRS`, `modify SRS`, `add to SRS`, `supplement SRS`):

- Identify target SRS file at `docs/srs/<spec-name>/srs.md`
- **Execute immediately** following skill `aidlc-srs` — Edit Mode

### 3. User requests DOCX export

When user requests a Word/DOCX file for SRS (detected via keywords: `docx`, `doc`, `export doc`, `export word`, `create word`, `create docx`, `export docx`, `word format`):

- Identify source SRS file at `docs/srs/<spec-name>/srs.md`
- If `.md` file exists → run `scripts/generate_doc.py` from skill `aidlc-srs` to convert
- If `.md` file does not exist → create SRS first (following skill workflow), then export

## Execution rules

- **Triggers 1, 2, 3**: Execute immediately, no confirmation needed (user has explicitly requested).
- If user requests → **read and follow skill `aidlc-srs`**.
- Each run = 1 screen/feature. If user mentions multiple screens → ask which one first.
- If screen/feature name cannot be determined from input → ask one brief question.

## Applies to all IDEs/agents

This rule applies regardless of IDE/agent:
- SRS output always saved at `docs/srs/<spec-name>/srs.md` (workspace root)
- DOCX output (if requested) saved in same directory: `docs/srs/<spec-name>/srs.docx`
