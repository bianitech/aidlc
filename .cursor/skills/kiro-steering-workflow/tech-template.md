# tech.md — Tech Stack & Coding Standards

> **Agent Instructions:**
>
> - Read this file **before generating any code**.
> - All code output must conform to **Section 3 (Coding Standards)** and **Section 4 (Forbidden Patterns)**.
> - Need to add a package → check **Section 2 (Approved Libraries)** first. If not listed → ask; do not add on your own.
> - Not sure about a pattern → see **Section 8 (Code Examples)** before making your own decision.
> - Before implementing business logic → read `product.md` Section 6 (Business Rules) to know which validations to enforce.
> - Before creating a new file → read `structure.md` Section 6 (File Placement Rules) to place it correctly.
> - This file defines **HOW TO CODE** — business domain and feature specs are in `product.md` and spec files.
> - `[REQUIRED]` = must be filled in completely. `[OPTIONAL]` = only fill in if applicable.

---

## 1. Tech Stack `[REQUIRED]`

<!--
Fill in according to the actual project type. Delete unused rows.
Pin exact version when critical, range when flexible.
Agent uses this section to avoid using APIs/syntax from different versions.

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
Agent MUST use these libraries instead of finding alternatives.
Adding a new package: must have a clear reason; do not add if stdlib or existing library is sufficient.
-->

| Library | Purpose | Version | Import pattern |
| ------- | ------- | ------- | -------------- |
|         |         |         |                |
|         |         |         |                |

**Banned packages:**

| Package | Use instead | Reason |
| ------- | ----------- | ------ |
|         |             |        |

**Dependency policy:**

- Pin exact version for security-sensitive packages (auth, crypto)
- Commit lockfile to git (`package-lock.json` / `yarn.lock` / `pnpm-lock.yaml` / `pubspec.lock` / `Podfile.lock`...)
- Run the appropriate audit tool before each release (`npm audit` / `cargo audit` / `pip-audit`...)

---

## 3. Coding Standards `[REQUIRED]`

<!--
Agent must follow this entire section when generating code.
Adjust naming conventions to match the actual project language.
-->

### Naming Conventions

| Type              | Convention | Example |
| ----------------- | ---------- | ------- |
| File              |            |         |
| Class / Component |            |         |
| Interface / Type  |            |         |
| Function / Method |            |         |
| Variable          |            |         |
| Constant          |            |         |
| Enum              |            |         |

<!--
Suggestions by language:
  TypeScript/JS : file kebab-case, class PascalCase, fn camelCase, const UPPER_SNAKE
  Python        : file snake_case, class PascalCase, fn snake_case, const UPPER_SNAKE
  Swift/Kotlin  : file PascalCase, class PascalCase, fn camelCase, const camelCase
  Dart/Flutter  : file snake_case, class PascalCase, fn camelCase, const camelCase
-->

### Formatting

```
Package manager:  [npm / yarn / pnpm / pip / pub / cargo / ...] — choose 1, do NOT mix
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

Blank line between each group. Do NOT mix groups.
```

### Error Handling

```
✅ Use custom error class / typed error with error code
✅ Catch specific errors — do not catch-all then ignore
✅ Re-throw errors that cannot be handled
✅ Show user-friendly errors in UI layer, log details in service layer
❌ DO NOT swallow errors silently (empty catch block)
❌ DO NOT use null/undefined to represent errors — use Result type or throw
```

### Logging

```
Levels: error (needs immediate fix) | warn (recoverable) | info (business event) | debug (dev only)

✅ Structured logging with context (userId, requestId, screen name...)
✅ Log at service/domain layer — do not log in UI components
❌ DO NOT log sensitive data (password, token, PII, payment info)
❌ DO NOT use console.log / print in production code — use logger service
```

### Input Validation

```
✅ Validate all external input at the entry point (API handler / form submit / deep link param)
✅ Use schema validation library — do not validate manually with if/else
✅ Sanitize output when rendering dynamic content (XSS prevention)
❌ DO NOT trust input from client / external source without validating
```

### Async / Concurrency

```
✅ Use async/await (or the language equivalent) — do not use nested callbacks
✅ Run in parallel when operations have no dependency on each other
✅ Handle loading / error states clearly in UI
❌ DO NOT unnecessarily sequential await — wastes time
❌ DO NOT block the main thread / UI thread with heavy computation
```

### Type Safety

```
✅ Enable strict mode (TypeScript strict / Swift strict concurrency / Kotlin non-null by default...)
✅ Do not use any / dynamic / Object when it can be avoided
✅ Optional chaining and null-safe operators
❌ DO NOT force unwrap / non-null assertion unless there is a clear reason and an explanatory comment
```

### Comment Rules

- Write comments explaining **WHY**, not WHAT — good code explains WHAT through names
- Public API / exported functions need a doc comment if behavior is not self-evident
- TODOs must include a ticket: `// TODO(#123): Implement rate limiting`
- Do not comment out dead code — delete it; git already tracks history

---

## 4. Forbidden Patterns `[REQUIRED]`

<!--
Agent MUST absolutely avoid these patterns.
Add patterns specific to the project's language / framework.
-->

| Pattern                       | Use instead                | Reason                   |
| ----------------------------- | -------------------------- | ------------------------ |
| `any` / dynamic type          | Specific type or `unknown` | Loss of type safety      |
| Hardcode secrets / API keys   | Environment variables      | Security risk            |
| `console.log` / `print` debug | Logger service             | No structure/level       |
| String concatenation for SQL  | Parameterized queries      | SQL injection            |
| Catch-all error swallowing    | Explicit error handling    | Errors are hidden        |
| Mutable shared/global state   | Scoped / immutable state   | Race condition / bug     |
| Sync I/O on main thread       | Async alternatives         | Blocks UI / event loop   |
| `eval()` / dynamic code exec  | —                          | Security + performance   |

**Code smells to avoid:**

- **God function / God component:** > 50 lines of logic → break into smaller pieces
- **Deep nesting:** > 3 levels → extract function or use early return
- **Magic numbers/strings:** `if (status === 3)` → use enum/constant
- **Duplicated logic:** copy-paste > 3 times → extract utility / hook / helper
- **Prop drilling > 3 levels** (frontend): use context / state management

**Deprecated patterns in this project:**

| Old pattern | New pattern | Reason |
| ----------- | ----------- | ------ |
|             |             |        |

---

## 5. Security Standards `[REQUIRED]`

- Validate ALL external input at the entry point
- Parameterized queries for all DB operations
- Rate limiting on all public endpoints (backend/API)
- Sanitize output when rendering dynamic HTML / deep link content

**Secrets:**

```
✅ Store in environment variables / secret manager / keychain
✅ Rotate regularly
❌ DO NOT commit to git (even in comments)
❌ DO NOT log (even masked)
❌ DO NOT hardcode in source code or bundle
❌ DO NOT pass via URL parameters
```

**Auth:**

```
✅ Access token short-lived [e.g. 15 min], refresh token long-lived [e.g. 7 days]
✅ Password: bcrypt / argon2, salt rounds ≥ 12, do not store plaintext
✅ HTTPS only on staging and production
✅ Certificate pinning for mobile app (if applicable)
```

---

## 6. Definition of Done `[REQUIRED]`

<!--
Agent checks this list before considering a task "done".
Add / remove items according to project type.
-->

**Code quality:**

- [ ] No type errors (typecheck passes)
- [ ] No lint errors (lint passes)
- [ ] No `any` / dynamic type, no debug logs, no hardcoded secrets
- [ ] No magic numbers — use enum/constant

**Testing:**

- [ ] Unit tests for new business logic
- [ ] Integration / E2E / Widget tests for new flows
- [ ] Coverage does not drop below threshold

**UI / UX (if applicable):**

- [ ] Responsive / adaptive on target screen sizes
- [ ] Loading state and error state are handled
- [ ] Basic accessibility (labels, contrast, keyboard nav)

**Documentation:**

- [ ] New env vars / config added to `.env.example` or config template
- [ ] Breaking changes noted in commit message
- [ ] Public API / exported functions have doc comments if needed

**Security:**

- [ ] Input validation is complete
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
✅ Mock at the unit boundary — do not mock internal implementation
✅ Test behavior, not implementation
❌ DO NOT mock internal modules of the unit being tested
❌ DO NOT write tests that only verify a mock was called without asserting the result
```

---

## 8. Code Examples `[OPTIONAL]`

<!--
Add examples when you notice the agent frequently generates the wrong pattern.
This is "show don't tell" for the agent.
Fill in examples matching the actual language / framework of the project.
-->

### Service / Business Logic

```typescript
// [Add standard service / use case example for this project]
```

### UI Component / Screen

```typescript
// [Add standard component / screen example for this project]
```

### Data Fetching / API Call

```typescript
// [Add standard data fetching example for this project]
```

### Schema Validation

```typescript
// [Add standard validation example for this project]
```

### Error Handling

```typescript
// [Add standard error handling example for this project]
```
