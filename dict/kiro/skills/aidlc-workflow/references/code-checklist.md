# Code Quality Checklist (for the post-coding Quality Gate)

> Use this checklist for the agent to self-check the code just implemented from `tasks.md` before reporting completion to the user.

## 1. Coding Standards / Conventions Compliance

- [ ] Variable, function, and class names follow the naming convention defined in steering
- [ ] File/module structure is placed correctly per project conventions
- [ ] Comments and docstrings (if any) follow the defined style
- [ ] No leftover dead code or unreplaced placeholders (e.g. `TODO`, `pass`, `// implement me`)

## 2. Directory Structure Compliance

- [ ] New files are created in the correct directory per the defined structure
- [ ] No new directory or layer was created outside the existing architecture
- [ ] Import paths / module paths are consistent with the actual directory structure

## 3. Design Principles

- [ ] **Single Responsibility / Separation of Concerns**: each function, class, module does one clear thing; responsibilities aren't mixed together in one place
- [ ] **DRY (Don't Repeat Yourself)**: no logic duplicated in multiple places that should have been extracted into a shared function/module
- [ ] **KISS (Keep It Simple, Stupid)**: code is simple enough for others to read and understand; no complex abstraction used when a simpler solution would suffice
- [ ] **YAGNI (You Ain't Gonna Need It)**: no unnecessary code/abstraction/feature that nobody has asked for; only implement exactly what the spec requires

## 4. Logic and Correctness

- [ ] The code logic exactly matches the spec's requirements (no missing or extra features)
- [ ] The **happy path** runs correctly end-to-end
- [ ] The **error path** returns the correct format and convention (status code, error message structure, etc.)
- [ ] Edge cases have been handled (null/empty input, boundary values, concurrent access)
- [ ] No hardcoded values that should come from config/env/constants
- [ ] Side effects are safe on retry (idempotency where the logic allows repeated calls)

## 5. Logging & Observability

- [ ] Sufficient logging to debug production issues (input, output, error detail)
- [ ] Log level is appropriate (info/warn/error), no excessive verbose logging
- [ ] No sensitive information is logged (password, token, PII, etc.)

## 6. Security & Safety

- [ ] No leaked credentials, secrets, or sensitive information in the code
- [ ] External input is validated before use
- [ ] No common vulnerabilities relevant to the type of code being reviewed (SQL injection, path traversal, etc.)

## 7. Dependency & Integration

- [ ] Added libraries/packages are intentional, not added arbitrarily by the AI
- [ ] New libraries have been **communicated and confirmed** with the lead/BrSE/client before use
- [ ] New libraries have been **quality-assessed**: star count, popularity, recent maintenance activity, license compatibility with the project
- [ ] Dependency versions are pinned to a specific version, no wildcards (`*` or `latest`)
- [ ] Code integrates correctly with the interface/contract of other modules in the project
- [ ] No breaking backward compatibility of API/shared interfaces unless it was planned

## 8. Overall

- [ ] All changes have been read through at least once (not just the AI's summary)
- [ ] No file was modified by the AI outside the requested scope
- [ ] The final result builds/runs (verified via build or minimal testing)
- [ ] **Regression**: existing tests still pass, old functionality isn't broken
- [ ] **Documentation**: if behavior changed, README / API docs / changelog have been updated accordingly
