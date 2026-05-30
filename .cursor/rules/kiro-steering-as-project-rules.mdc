---
description: Treat .kiro/steering files as project rules; Your rules take priority on conflicts
alwaysApply: true
---

# .kiro/steering → Project Rules

If the workspace has a `.kiro/steering/` directory, read and follow the files in it **as if they were project rules**:

- Automatically read all `.md` files in `.kiro/steering/` at the start of a session or when working on the project.
- Apply the rules, conventions, and context from steering files to all code generation, architecture, and response decisions.
- Treat steering files with the same priority as project rules with `alwaysApply: true`.

## Conflict Resolution

If a project rule and a steering file (in `.kiro/steering/`) **both address the same criterion but have different requirements**:

> **Project rule takes priority** — apply the Project rule, ignore the conflicting requirement in the steering file.

Non-conflicting parts of the steering file remain in effect normally.
