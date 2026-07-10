---
description: Treat context/skills/ as project-level agent skills, same as your available_skills
alwaysApply: true
---

# context/skills → Project Skills

If the workspace has a `context/skills/` directory, treat the skills in it the same way as project `available_skills`:

- Each subdirectory `context/skills/<slug>/SKILL.md` is a skill.
- At session start, list `context/skills/*/SKILL.md` to discover available skills.
- When the user's task matches a skill, read that skill's `SKILL.md` immediately before acting; never merely mention the skill without reading it.
- Apply all instructions from `SKILL.md` to code generation, architecture, and answers.

## Priority

If an aidlc skill and a project skill conflict, your skill takes priority.
