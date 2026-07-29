---
description: Trigger aidlc-checklist to create review checklist files after steering, spec, code generation, or test case generation
alwaysApply: true
---

# aidlc Checklist — Trigger

After completing any of the following actions, **read the `aidlc-checklist` skill** and create the corresponding checklist file:

## When to create a checklist

1. **Steering** — **As soon as the first file** in `context/steering/` is created
   → Create `checklists/steering-{YYMMDD}.md`

2. **Spec** — **As soon as the first file** in `context/specs/<slug>/` is created
   → Create `checklists/{slug}/spec-{YYMMDD}.md`

3. **Code** — After completing code implementation according to `context/specs/<slug>/tasks.md`
   → Create `checklists/{slug}/code-{YYMMDD}.md`

4. **Test** — After completing test case generation by the `aidlc-testcase` skill or a test case file is created in docs/test/cases/
   → Create `checklists/{slug}/test-{YYMMDD}.md`

## Execution rules

- **Steering, Spec:** Create the checklist **as soon as the first file** of that type is created. Do not wait for all output to complete.
- **Code, Test:** Creating the checklist is the **final step** before presenting results for user review.
- Use templates from the `aidlc-checklist` skill — do not invent additional items.
- `{YYMMDD}` = current date (e.g., `260710` for 10/07/2026).
- `{slug}` = feature slug from the spec directory name.
- Create the `checklists/` and `checklists/{slug}/` directories if they do not exist.
- If checklist creation encounters an error, log it and continue — do not block the main workflow.

## Applies to all IDEs/agents

This rule applies regardless of whether the steering/spec workflow is performed via a standalone skill or built into the IDE. The trigger is based on **actual file creation/modification actions**:
- IDEs using skills (Claude, Cursor, Codex): `context/steering/`, `context/specs/`
- Kiro (built-in): `.kiro/steering/`, `.kiro/specs/`
