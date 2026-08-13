---
name: tech-{project name, kebab-case}
version: 1.0.0
description: {1-sentence summary — the stack's main language/framework, don't repeat the content of the Core Stack table}
based-on: {document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# tech.md — Tech Stack & Coding Standards

> **Agent Instructions:**
>
> - Read this file **before generating any code**.
> - Every code output must conform to **Section 3 (Coding Standards)** and **Section 4 (Forbidden Patterns)**.
> - Need to add a package → check **Section 2 (Approved Libraries)** first. If not there → ask, don't add it on your own.
> - Not sure about a pattern → check **Section 8 (Code Examples)** before deciding on your own.
> - Before implementing business logic → read `product.md` Section 6 (Global Business Rules) and the feature spec to know which rules to enforce.
> - Before creating a new file → read `structure.md` Section 6 (File Placement Rules) to place it correctly.
> - This file defines **HOW TO CODE** — business domain and feature spec are in `product.md` and spec files.
> - `[REQUIRED]` = must be fully filled in. `[OPTIONAL]` = fill in only if applicable.

---

## 1. Tech Stack `[REQUIRED]`

<!--
Fill in based on the actual project type. Delete unused rows.
Pin exact version when critical, range when flexible.
The agent uses this section to avoid using APIs/syntax from a different version.

Suggestions by project type:
  Backend/API  : Language + Runtime + Framework + Database + ORM
  Frontend SPA : Language + Framework + State Management + Styling
  SSR          : Language + Framework (Next.js / Nuxt / SvelteKit...) + Data Fetching
  Mobile       : Language + Framework (React Native / Flutter / Swift / Kotlin)
  Desktop      : Language + Framework (Electron / Tauri / .NET MAUI / SwiftUI)
-->

### Core Stack

| Component          | Technology | Version | Notes |
| ------------------ | ---------- | ------- | ----- |
| Language           |            |         |       |
| Runtime / Platform |            |         |       |
| Framework          |            |         |       |
| UI Library         |            |         |       |
| State Management   |            |         |       |
| Styling            |            |         |       |
| Data Fetching      |            |         |       |
| Database           |            |         |       |
| ORM / Query        |            |         |       |
| Cache              |            |         |       |
| Auth               |            |         |       |

> Delete rows not applicable to the project.

### Build & Tooling

| Tool | Config file | Command |
| ---- | ----------- | ------- |
|      |             |         |
|      |             |         |
|      |             |         |

### Commands

```bash
# Setup
[command]       # e.g. npm install / flutter pub get / pod install

# Development
[command]       # e.g. npm run dev / flutter run / npm run storybook

# Build
[command]       # e.g. npm run build / flutter build apk

# Preview / Production
[command]       # e.g. npm run preview / npm run start:prod

# Quality gates (run before committing)
[command]       # lint
[command]       # type check
[command]       # test
[command]       # e2e / integration test (if any)
```

---

## 2. Approved Libraries `[REQUIRED]`

<!--
The agent MUST use these libraries instead of looking for alternatives.
Adding a new package: must have a clear reason, don't add it if stdlib or an existing library already covers it.
-->

| Library | Purpose | Version | Import pattern |
| ------- | ------- | ------- | -------------- |
|         |         |         |                |
|         |         |         |                |

**Banned packages:**

| Package | Use instead | Reason |
| ------- | -------------- | ----- |
|         |                |       |

**Dependency policy:**

- Pin exact version for security-sensitive packages (auth, crypto)
- Commit the lockfile to git (`package-lock.json` / `yarn.lock` / `pnpm-lock.yaml` / `pubspec.lock` / `Podfile.lock`...)
- Run the appropriate audit tool before every release (`npm audit` / `cargo audit` / `pip-audit`...)

---

## 3. Coding Standards `[REQUIRED]`

<!--
The agent must follow this entire section when generating code.
Adjust naming conventions to the project's actual language.
-->

### Naming Conventions

| Category              | Convention | Example |
| ----------------- | ---------- | ----- |
| File              |            |       |
| Class / Component |            |       |
| Interface / Type  |            |       |
| Function / Method |            |       |
| Variable          |            |       |
| Constant          |            |       |
| Enum              |            |       |

<!--
Suggestions by language:
  TypeScript/JS : file kebab-case, class PascalCase, fn camelCase, const UPPER_SNAKE
  Python        : file snake_case, class PascalCase, fn snake_case, const UPPER_SNAKE
  Swift/Kotlin  : file PascalCase, class PascalCase, fn camelCase, const camelCase
  Dart/Flutter  : file snake_case, class PascalCase, fn camelCase, const camelCase
-->

### Formatting

```
Package manager:  [npm / yarn / pnpm / pip / pub / cargo / ...] — pick 1, DO NOT mix
Indentation:      [2 / 4] spaces  (or tabs if the language requires it)
Line length:      max [100 / 120 / 80] characters
Quotes:           [single / double]
Semicolons:       [yes / no]  (if applicable)
Trailing comma:   [always / es5 / never]  (if applicable)
```

### Import / Module Order

```
1. Platform / language built-ins
2. Third-party packages
3. Internal — absolute (path alias / barrel)
4. Internal — relative
5. Assets / styles (if applicable)

Blank line between each group. DO NOT mix groups.
```

### Error Handling

```
✅ Use a custom error class / typed error with an error code
✅ Catch specific errors — don't catch-all and swallow
✅ Re-throw errors you can't handle
✅ Show a user-friendly error at the UI layer, log detail at the service layer
❌ DO NOT swallow errors silently (empty catch block)
❌ DO NOT use null/undefined to represent an error at an internal boundary — use a Result type, typed error, or throw per the project's convention
```

### Logging

```
Levels: error (needs immediate fix) | warn (recoverable) | info (business event) | debug (dev only)

✅ Structured logging with context (userId, requestId, screen name...)
✅ Log at the service/domain layer — not in the UI component
❌ DO NOT log sensitive data (password, token, PII, payment info)
❌ DO NOT use console.log / print in production code — use a logger service
```

### Input Validation

```
✅ Validate all external input at the entry point (API handler / form submit / deep link param)
✅ Use a schema validation library — don't validate manually with if/else
✅ Sanitize output when rendering dynamic content (XSS prevention)
❌ DO NOT trust input from a client / external source without validating it
```

### Async / Concurrency

```
✅ Use async/await (or the language's equivalent idiom) — no nested callbacks
✅ Run in parallel when operations have no dependency on each other
✅ Handle loading / error state clearly in the UI
❌ DO NOT use unnecessary sequential await — wastes time
❌ DO NOT block the main thread / UI thread with heavy computation
```

### Type Safety

```
✅ Enable strict mode (TypeScript strict / Swift strict concurrency / Kotlin non-null by default...)
✅ Avoid any / dynamic / Object when it can be avoided
✅ Use optional chaining and null-safe operators
❌ DO NOT force unwrap / non-null assertion unless there's a clear reason with an explanatory comment
```

### Comment Rules

- Write comments that explain **WHY**, not WHAT — good code explains WHAT on its own
- Public API / exported functions need a doc comment if the behavior isn't self-evident
- TODOs must include a ticket: `// TODO(#123): Implement rate limiting`
- Don't comment out dead code — delete it outright, git already tracks history

---

## 4. Forbidden Patterns `[REQUIRED]`

<!--
The agent MUST absolutely avoid these patterns.
Add language/framework-specific patterns as needed.
-->

| Pattern                       | Use instead                  | Reason                    |
| ----------------------------- | --------------------------- | ------------------------ |
| `any` / dynamic type          | A specific type or `unknown` | Loses type safety          |
| Hardcoded secrets / API keys   | Environment variables      | Security risk            |
| `console.log` / `print` debug | Logger service             | No structure/level |
| String concatenation for SQL  | Parameterized queries      | SQL injection             |
| Catch-all error swallowing    | Explicit error handling    | Errors get hidden |
| Mutable shared/global state   | Scoped / immutable state   | Race condition / bugs      |
| Sync I/O on the main thread    | Async alternatives         | Blocking UI / event loop |
| `eval()` / dynamic code exec  | —                          | Security + performance   |

**Code smells to avoid:**

- **God function / God component:** > 50 lines of logic → split it up
- **Deep nesting:** > 3 levels → extract a function or use early return
- **Magic numbers/strings:** `if (status === 3)` → use an enum/constant
- **Duplicated logic:** copy-pasted > 3 times → extract into a utility / hook / helper
- **Prop drilling > 3 levels** (frontend): use context / state management

**Deprecated patterns in this project:**

| Old pattern | New pattern | Reason |
| ---------- | ----------- | ----- |
|            |             |       |

---

## 5. Security Standards `[REQUIRED]`

- Validate ALL external input at the entry point (API handler, form submit, CLI args, deep link, background job payload)
- Parameterized queries for all DB operations when the project has a database
- Rate limiting on public endpoints when the project has a backend/API
- Sanitize output when rendering dynamic HTML / deep link content

**Secrets:**

```
✅ Store in environment variables / secret manager / keychain
✅ Rotate periodically
❌ DO NOT commit to git (even in a comment)
❌ DO NOT log (even masked)
❌ DO NOT hardcode in source code or the bundle
❌ DO NOT pass via a URL parameter
```

**Auth:**

```
✅ Access token short-lived [e.g. 15 minutes], refresh token long-lived [e.g. 7 days]
✅ Password: bcrypt / argon2, salt rounds ≥ 12, don't store plaintext
✅ HTTPS only on staging and production
✅ Certificate pinning for mobile apps (if applicable)
```

---

## 6. Definition of Done `[REQUIRED]`

<!--
The agent checks this list before considering a task "done".
Add / remove items depending on the project type.
-->

**Code quality:**

- [ ] No type errors (typecheck passes)
- [ ] No lint errors (lint passes)
- [ ] No `any` / dynamic type, no debug logs, no hardcoded secrets
- [ ] No magic numbers — use enum/constant

**Testing:**

- [ ] Unit tests for new business logic
- [ ] Integration / E2E / Widget tests for new flows
- [ ] Coverage doesn't drop below the threshold

**UI / UX (if applicable):**

- [ ] Responsive / adaptive across target screen sizes
- [ ] Loading state and error state are handled
- [ ] Basic accessibility (label, contrast, keyboard nav)

**Documentation:**

- [ ] New env vars / config added to `.env.example` or config template
- [ ] Breaking changes noted in the commit message
- [ ] Public API / exported functions have a doc comment if needed

**Security:**

- [ ] Full input validation
- [ ] No sensitive data logged
- [ ] Dependency audit has no new critical/high issues

---

## 7. Testing Standards `[OPTIONAL]`

### Framework

```
Unit test:    [Jest / Vitest / XCTest / JUnit / pytest / ...]
E2E / UI:     [Playwright / Cypress / Detox / Espresso / XCUITest / ...]
Coverage:     [Istanbul / c8 / llvm-cov / ...]
Target:       [80%] overall, [100%] for critical business logic
```

### Naming Convention

```
describe('<Unit/Component/Screen name>', () => {
  describe('<method/action>', () => {
    it('should <expected result> when <condition>', () => { ... });
    it('should <throw/show error> when <invalid condition>', () => { ... });
  });
});
```

### Mock Rules

```
✅ Mock external dependencies (DB, HTTP, third-party services, native APIs)
✅ Mock at the unit's boundary — don't mock internal implementation
✅ Test behavior, not implementation
❌ DO NOT mock an internal module of the unit under test itself
❌ DO NOT write a test that only checks a mock was called without asserting the result
```

---

## 8. Code Examples `[OPTIONAL]`

<!--
Add examples when the agent tends to generate the wrong pattern.
This is "show don't tell" for the agent.
Fill in examples matching the project's actual language / framework.
Only use minimal or generic examples to illustrate the coding pattern.
Don't use a specific feature's endpoint/entity/DTO/schema/flow; those details belong to the feature spec's design.md.
-->

### Service / Business Logic

```typescript
// [Add the project's standard service / use case example]
```

### UI Component / Screen

```typescript
// [Add the project's standard component / screen example]
```

### Data Fetching / API Call

```typescript
// [Add the project's standard data fetching example]
```

### Schema Validation

```typescript
// [Add the project's standard validation example]
```

### Error Handling

```typescript
// [Add the project's standard error handling example]
```

---

## 9. Open Questions `[REQUIRED]`

<!--
Record questions needing user confirmation before tech.md is considered approved.
If there are none: write "None."
-->

-
