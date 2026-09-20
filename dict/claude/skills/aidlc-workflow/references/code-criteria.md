# Code Criteria

> These criteria are used at two points: (1) **while writing code** in Phase B step 3 — code to the criteria from the start; (2) **final check** in step 4 — a last pass before reporting completion. If a criterion does not pass, fix the code then re-verify that criterion only, no need to rerun the whole list.

## 1. Coding conventions & structure

Code follows the naming, style, and file structure defined in steering. New files go in the correct directory; **do not create new layers/directories outside the existing architecture**; import paths are consistent with the actual structure. No dead code, TODO, or unresolved placeholders.

## 2. Correct spec scope

Logic matches requirements exactly — no missing features, no features beyond spec. No files modified outside the task scope.

## 3. Clean code

- **SRP at the function level:** each function/class does one clear thing, no bloated responsibility.
- **DRY:** no copy-pasted logic; repeated parts should be extracted into a shared function/module.
- **Simple & no excess (KISS/YAGNI):** choose the simplest solution that suffices; do not add abstractions/parameters/branches for situations nobody requested.

## 4. Correctness

Happy path runs correctly end-to-end. Error path returns responses in the format and convention defined in design. Edge cases are handled: null/empty input, boundary values, and concurrent access (when applicable).

## 5. No hardcoding

Configuration values come from config / env / constants, not embedded directly in code.

## 6. Logging

Important events are logged per the strategy defined in design. Log level is appropriate. No sensitive information logged (password, token, PII).

## 7. Security

No credentials or secrets exposed in code. External input is validated at the layer defined in design, avoiding common vulnerabilities (SQL injection, path traversal, etc.).

## 8. Dependency

New dependency versions are pinned specifically (no `*` or `latest`). No backward compatibility breakage of shared interfaces unless the design defines a migration path.
