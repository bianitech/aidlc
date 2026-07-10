---
description: Trigger aidlc-checklist to create review checklist files after steering, spec, or code generation
alwaysApply: true
---

# aidlc Checklist — Trigger

After completing any of the following actions, **read the `aidlc-checklist` skill** and create the corresponding checklist file:

## When to create a checklist

1. **Steering** — After creating or updating any file in `context/steering/` or `.kiro/steering/` (product.md, tech.md, structure.md):
   → Create `checklists/steering-{YYMMDD}.md`

2. **Spec** — After creating or updating any file in `context/specs/<slug>/` or `.kiro/specs/<slug>/` (requirements.md, design.md, tasks.md):
   → Create `checklists/spec-{slug}-{YYMMDD}.md`

3. **Code** — After implementing code according to `context/specs/<slug>/tasks.md` or `.kiro/specs/<slug>/tasks.md` (executing tasks, checking off checkboxes):
   → Create `checklists/code-{slug}-{YYMMDD}.md`

## Execution rules

- Creating the checklist is the **final step** before presenting results for user review.
- Use templates from the `aidlc-checklist` skill — do not invent additional items.
- `{YYMMDD}` = current date (e.g., `260710` for 10/07/2026).
- `{slug}` = feature slug from the spec directory name.
- Create the `checklists/` directory if it does not exist.
- If checklist creation encounters an error, log it and continue — do not block the main workflow.

## Applies to all IDEs/agents

This rule applies regardless of whether the steering/spec workflow is performed via a standalone skill or built into the IDE. The trigger is based on **actual file creation/modification actions**:
- IDEs using skills (Claude, Cursor, Codex): `context/steering/`, `context/specs/`
- Kiro (built-in): `.kiro/steering/`, `.kiro/specs/`
