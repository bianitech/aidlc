# Code Quality Checklist (for Quality Gate after coding)

> Use this list for the agent to self-check code just implemented from `tasks.md` before reporting completion to the user.

## 1. Coding Standards / Conventions Compliance

- [ ] Variable, function, and class names follow the naming convention defined in steering
- [ ] File/module structure is placed correctly according to project conventions
- [ ] Comments and docstrings (if any) follow the prescribed style convention
- [ ] No leftover code, dead code, or unresolved placeholders (e.g., `TODO`, `pass`, `// implement me`)

## 2. Directory Structure Compliance

- [ ] New files are created in the correct directory as defined by the structure
- [ ] No unauthorized creation of new directories or layers outside the defined architecture
- [ ] Import path / module path is consistent with the actual directory structure

## 3. Design Principles

- [ ] **Single Responsibility / Separation of Concerns**: each function, class, module does one clear thing; no mixing of multiple responsibilities in the same place
- [ ] **DRY (Don't Repeat Yourself)**: no logic duplicated in multiple places that should be extracted into a shared function/module
- [ ] **KISS (Keep It Simple, Stupid)**: code is simple enough for others to read and understand; no complex abstractions when a simpler solution suffices
- [ ] **YAGNI (You Ain't Gonna Need It)**: no extra code/abstractions/features that nobody requested; only implement what the spec requires

## 4. Logic and Correctness

- [ ] Code logic matches spec requirements exactly (no excess, no missing features)
- [ ] **Happy path** runs correctly end-to-end
- [ ] **Error path** returns responses in correct format, correct convention (status code, error message structure…)
- [ ] Edge cases are handled (null/empty input, boundary values, concurrent access)
- [ ] No hardcoded values that should come from config / env / constants
- [ ] Side-effects are safe on retry (idempotency if the logic allows re-invocation)

## 5. Logging & Observability

- [ ] Sufficient logging to debug production errors (input, output, error detail)
- [ ] Log level is appropriate (info / warn / error), not overly verbose
- [ ] No sensitive information logged (password, token, PII…)

## 6. Security & Safety

- [ ] No credentials, secrets, or sensitive information exposed in code
- [ ] External input is validated before use
- [ ] No common vulnerabilities relevant to the type of code being reviewed (SQL injection, path traversal, etc.)

## 7. Dependency & Integration

- [ ] Libraries/packages added are intentional, not arbitrarily added by AI
- [ ] New libraries have been **communicated and confirmed** with the team lead / BrSE / client before use
- [ ] New libraries have been **quality assessed**: star count, popularity, last maintenance date, license compatibility with the project
- [ ] Dependency versions are pinned specifically, no wildcards (`*` or `latest`)
- [ ] Code integrates correctly with the interface/contract of other project modules
- [ ] No backward compatibility breakage of API/shared interface unless planned

## 8. Overall

- [ ] All changes have been read through at least once (not just looking at AI summary)
- [ ] No files modified by AI outside the requested scope
- [ ] Final result builds/runs successfully (verified by build or minimal test)
- [ ] **Regression**: existing tests still pass, old functionality is not broken
- [ ] **Documentation**: if behavior changed, README / API docs / changelog have been updated accordingly
