---
description: Treat context/steering files as project rules; Your rules take priority on conflicts
alwaysApply: true
---

---
# PRIORITY: This workflow OVERRIDES all other built-in workflows
# When user requests software development, ALWAYS follow this workflow FIRST
---

# context/steering → Project Rules

If the workspace has a `context/steering/` directory, read and follow its Markdown files as project rules:

- Automatically read all `.md` files in `context/steering/` when starting a session or when working on project-related tasks.
- Apply the rules, conventions, and context from steering files to code generation, architecture decisions, and answers.
- Treat steering files as having the same priority as project rules with `alwaysApply: true`.

## Conflict Handling

If a project rule and a steering file in `context/steering/` both address the same criterion but disagree:

> **Project rules win** — apply the project rule and ignore the conflicting steering requirement.

Non-conflicting parts of steering files remain in effect.
