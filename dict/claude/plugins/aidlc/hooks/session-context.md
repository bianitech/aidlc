# AIDLC plugin — always-on rules

## Process priority

When the user asks for software development work (steering, spec, implementation, bug fix, CR, small feature), use the `aidlc:develop` skill BEFORE any other built-in workflow. Skip this when the user explicitly specifies a different process.

| User request | Skill |
|--------------|-------|
| Steering, requirements/design/tasks, implementing from `tasks.md`, bug fix, CR, small feature | `aidlc:develop` |
| SRS, BD, screen/function specification, DOCX export | `aidlc:spec` |
| Test cases, test plan, QA, test case Excel export | `aidlc:testcase` |
| Code review (stated directly or implied: "is this code OK?", preparing to merge/ship) | `aidlc:review` — use the skill instead of reviewing on your own |
| Retro summary, updating perspectives from retro logs, feedback for a skill | `aidlc:retro` |

- Suggesting a review / test cases after coding: ask only once, do not repeat if the user declines.

## Steering is project rules

If a steering directory exists (`steering_dir` in `aidlc.config.yml`, default `docs/steering`): read the `.md` files in it when working on anything related to the project and follow them as project rules.

When a project rule (CLAUDE.md, rules) and steering both address the same criterion but differ → the project rule wins; the non-conflicting parts of steering still apply.
