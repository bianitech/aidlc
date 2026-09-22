# AI Review Criteria (Step 1)

> The AI uses this list in Step 1 to self-review the implemented code. If the project has `context/steering/`, prefer the conventions in steering over the default best practices.
>
> Criteria are labeled `[GROUP-NN]` to be traceable in the report. Some criteria carry the label `(apply if relevant)` — mark N/A with a reason if it does not apply.

---

## Group 1 — Coding Conventions & Structure (CONV)

**Why this group matters:** AI sometimes creates files in the wrong directory, uses inconsistent naming, writes code that doesn't match the tech stack's code style, or leaves placeholders in — small mistakes but they create a lot of noise during review.

- **[CONV-01]** Naming conventions (variables, functions, classes, files) follow the conventions defined in steering or the tech stack's conventions.
- **[CONV-02]** Code style and formatting (indentation, line length, spacing, newlines, trailing whitespace) follow this priority order: steering → linter/formatter config in the repo → the convention already common in the existing code → the language's default standard (PSR-12 for PHP, PEP 8 for Python, Google Style for Java/Go, StandardJS for JS…).
- **[CONV-03]** New files are created in the correct directory per the existing architecture; no self-invented new layers/directories outside the design.
- **[CONV-04]** Import paths/module paths are consistent with the actual directory structure.
- **[CONV-05]** Comments and docstrings (if any) follow the project's convention style (e.g. JSDoc, Python docstrings, Godoc).
- **[CONV-06]** No dead code, `TODO`, `FIXME`, `pass`, or unreplaced placeholders.

---

## Group 2 — Correct Spec Scope (SCOPE)

**Why this group matters:** AI tends to "add on" features beyond the requirements or edit files outside the scope, causing side effects that are hard to control.

**Prerequisite:** This group applies only when at least one identifiable requirements source exists (in priority order: `tasks.md` → `requirements.md` → PR description → the user's request in session). **If no source exists → mark the entire group as N/A with reason "No requirements".**

- **[SCOPE-01]** The code logic matches the requirements exactly — no missing features, no features beyond the spec.
- **[SCOPE-02]** No file was modified outside the agreed scope.

---

## Group 3 — Clean Code (CLEAN)

**Why this group matters:** AI tends to write long, repetitive code, or add unnecessary abstraction — especially when the prompt does not tightly constrain the scope.

- **[CLEAN-01]** **SRP** (Single Responsibility): each function/class does one clear thing, without bloating its responsibility.
- **[CLEAN-02]** **DRY** (Don't Repeat Yourself): no copy-pasted logic; repeated parts are extracted into a shared function/module.
- **[CLEAN-03]** **KISS/YAGNI**: choose the simplest solution that suffices; do not add abstractions/parameters/branches for situations no one has asked for.

---

## Group 4 — Correctness (CORR)

**Why this group matters:** AI usually writes the happy path well but often misses the error path, edge cases, and does not handle idempotency for operations that can be retried.

- **[CORR-01]** The happy path runs correctly end-to-end per the design.
- **[CORR-02]** The error path returns responses in the correct format and convention (status code, error message structure).
- **[CORR-03]** Edge cases are handled: null/empty input, boundary values.
- **[CORR-04]** Concurrent access is handled correctly (apply if there is shared state, a race condition, or a lock). _(apply if relevant)_
- **[CORR-05]** No hardcoded configuration values; take them from config / env / constants.
- **[CORR-06]** Side effects are safe on retry — idempotency is guaranteed if the operation can be called again (HTTP retry, queue re-delivery, scheduled job). _(apply if relevant)_

---

## Group 5 — Logging & Observability (LOG)

**Why this group matters:** AI often forgets to log or logs too much. Missing logs at important points makes debugging production very hard; logging sensitive data is a security risk.

- **[LOG-01]** There are enough logs to debug when a production error occurs (log input, output, error detail at important points).
- **[LOG-02]** Log levels are appropriate (info / warn / error) — not overly verbose, not too sparse.
- **[LOG-03]** No sensitive information logged (password, token, session, PII).

---

## Group 6 — Security (SEC)

**Why this group matters:** AI sometimes leaves credentials in the code, skips input validation, or doesn't filter output — basic but serious security mistakes.

- **[SEC-01]** No exposed credentials, secrets, or sensitive information in the code (including in comments or string literals).
- **[SEC-02]** External input is validated at the correct layer per the design (not validated at the wrong layer, not skipped).
- **[SEC-03]** No common vulnerabilities: SQL injection, path traversal, XSS, mass assignment, insecure deserialization.

---

## Group 7 — Dependency & Integration (DEP)

**Why this group matters:** AI often uses wildcard versions or integrates against the wrong defined interface, breaking the contract after a dependency update.

- **[DEP-01]** New dependency versions are pinned specifically (no `*`, `latest` — unless that is a project convention defined in steering).
- **[DEP-02]** Integration code correctly matches the interface/contract of other modules in the project.
- **[DEP-03]** No breaking backward compatibility of a shared API/interface unless the design explicitly defines a migration path.
