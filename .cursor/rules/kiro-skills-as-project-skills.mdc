---
description: Treat .kiro/skills/ as project-level agent skills, same as your available_skills
alwaysApply: true
---

# .kiro/skills → Project Skills

If the workspace has a `.kiro/skills/` directory, treat the skills in it **exactly like the project's `available_skills`**:

- Each subdirectory at `.kiro/skills/<slug>/SKILL.md` is a skill.
- At the start of a session, use the Glob tool to list all `.kiro/skills/*/SKILL.md` files to discover available skills.
- When a user task is related to a skill, **read the corresponding `SKILL.md` immediately** before acting — never mention a skill without reading it first.
- Apply all instructions in `SKILL.md` to code generation, architecture, and responses.

## Priority Rule

If a kiro skill and a project skill have conflicting instructions, **your skill takes priority**.
