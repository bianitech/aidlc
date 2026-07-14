# tech.md — Tech Stack & Coding Standards

> **Agent Instructions:**
>
> - Read this file before generating code.
> - All code must follow Coding Standards and Forbidden Patterns.
> - Check Approved Libraries before adding a package.
> - For business logic, read `product.md` Global Business Rules and the feature spec.
> - For new files, read `structure.md` File Placement Rules.
> - This file defines HOW TO CODE at project level.

---

## 1. Tech Stack `[REQUIRED]`

### Core Stack

| Component | Technology | Version | Notes |
| --------- | ---------- | ------- | ----- |
| Language | | | |
| Runtime / Platform | | | |
| Framework | | | |
| Database | | | |
| Auth | | | |

### Build & Tooling

| Tool | Config file | Command |
| ---- | ----------- | ------- |
|      |             |         |

### Commands

```bash
# Setup
[command]

# Development
[command]

# Build
[command]

# Quality gates
[command] # lint
[command] # type check
[command] # test
```

---

## 2. Approved Libraries `[REQUIRED]`

| Library | Purpose | Version | Import pattern |
| ------- | ------- | ------- | -------------- |
|         |         |         |                |

**Banned packages:**

| Package | Use instead | Reason |
| ------- | ----------- | ------ |
|         |             |        |

**Dependency policy:**

- Pin exact versions for security-sensitive packages.
- Commit lockfiles.
- Run the appropriate audit tool before releases.

---

## 3. Coding Standards `[REQUIRED]`

### Naming

| Type | Convention | Example |
| ---- | ---------- | ------- |
| File | | |
| Class / Component | | |
| Function / Method | | |
| Variable | | |

### Formatting

```text
Package manager: [npm/yarn/pnpm/pip/pub/cargo/etc.]
Indentation:
Line length:
Quotes:
Semicolons:
```

### Error Handling

- Use typed/custom errors with error codes.
- Catch specific errors; do not swallow errors.
- Re-throw errors that cannot be handled.
- Do not use null/undefined as internal error signaling unless project convention allows it.

### Logging

- Use structured logs with context.
- Do not log secrets, tokens, PII, or payment data.
- Do not use debug prints in production code.

### Validation

- Validate external input at entry points.
- Prefer schema validation libraries.
- Sanitize dynamic output where relevant.

### Type Safety

- Enable strict mode where available.
- Avoid `any` / dynamic types when possible.
- Avoid force unwrap/non-null assertions unless justified.

### Comments

- Explain WHY, not WHAT.
- Public APIs need comments when behavior is not self-evident.
- TODOs must include a ticket/reference.

---

## 4. Forbidden Patterns `[REQUIRED]`

| Pattern | Use instead | Reason |
| ------- | ----------- | ------ |
| `any` / dynamic type | Specific type / `unknown` | Type safety |
| Hardcoded secrets | Environment variables / secret manager | Security |
| Debug prints in production | Logger service | Observability |
| SQL string concatenation | Parameterized queries | Injection risk |
| Swallowed catch-all errors | Explicit handling | Hidden failures |
| Mutable shared global state | Scoped/immutable state | Race conditions |
| `eval()` / dynamic code execution | Static alternatives | Security |

---

## 5. Security Standards `[REQUIRED]`

- Validate all external input at entry points.
- Use parameterized DB operations when the project has a database.
- Rate-limit public endpoints when the project has backend/API.
- Store secrets in environment variables, secret managers, or keychains.
- Never commit, log, hardcode, or pass secrets in URL parameters.

---

## 6. Definition of Done `[REQUIRED]`

- [ ] Typecheck passes.
- [ ] Lint passes.
- [ ] Tests pass or skipped with explicit reason.
- [ ] No debug logs, hardcoded secrets, or avoidable dynamic types.
- [ ] New config/env vars are documented.
- [ ] Security-sensitive changes were reviewed.

---

## 7. Testing Standards `[OPTIONAL]`

| Category | Framework / command | Notes |
| -------- | ------------------- | ----- |
| Unit | | |
| Integration | | |
| E2E/UI | | |

---

## 8. Code Examples `[OPTIONAL]`

Use only minimal generic examples that show coding patterns. Do not include feature-specific endpoints, entities, DTOs, schemas, or flows.

---

## 9. Open Questions `[REQUIRED]`

Write `None.` when resolved.

-
