# structure.md — Architecture & Directory Structure

> **Agent Instructions:**
>
> - For new files, check File Placement Rules.
> - For imports, check Import & Dependency Rules.
> - For feature scaffolding, use Section 10 for placement patterns; concrete implementation order belongs in feature `tasks.md`.
> - Use terms from `product.md` Glossary for module/folder names.
> - Follow `tech.md` coding standards when writing code.

---

## 0. Project Type `[REQUIRED]`

```text
Project Type: [Backend API | Frontend SPA | SSR Web App | Mobile App | Desktop App | Monorepo]
Language:
```

---

## 1. Architecture Overview `[REQUIRED]`

```text
Pattern:
Style:
```

**Reasoning:**

**Architecture diagram:**

```text
[actual diagram]
```

**Main components:**

| Component | Responsibility | Technology |
| --------- | -------------- | ---------- |
|           |                |            |

---

## 2. Directory Structure `[REQUIRED]`

List folder skeletons and core infrastructure files only. Do not enumerate feature-specific files.

```text
project-root/
├── src/ or lib/
│   ├── [modules/features]/
│   │   └── [domain-or-feature]/
│   └── shared/
└── [config files]
```

### Key Rules

-

---

## 3. Module Responsibilities `[REQUIRED]`

| Module / Feature | Owns | Does not own | Dependencies |
| ---------------- | ---- | ------------ | ------------ |
| shared | shared utilities/components | feature business logic | no feature deps |

### Dependency Graph

```text
[actual graph]
```

---

## 4. Layer Definitions `[REQUIRED]`

| Layer | Contains | Must not contain |
| ----- | -------- | ---------------- |
|       |          |                  |

**Dependency direction:**

```text
[A] -> [B] -> [C]
```

---

## 5. Import & Dependency Rules `[REQUIRED]`

### Path Convention

```typescript
// Cross-module imports use aliases or public barrels.
// Relative imports stay within the same module/folder.
```

### Path Aliases

```json
{
  "@/*": ["src/*"]
}
```

### Dependency Matrix

```text
          featureA  featureB  shared
featureA     -        ?       yes
featureB    no        -       yes
shared      no       no        -
```

### Circular Dependency Check

```bash
[command]
```

---

## 6. File & Folder Naming `[REQUIRED]`

```text
Folders:
Source files:
Components:
Tests:
```

**File Placement Rules:**

| File type | Location | Naming pattern | Example |
| --------- | -------- | -------------- | ------- |
|           |          |                |         |

---

## 7. Configuration & Environments `[REQUIRED]`

| Profile | Config source | Notes |
| ------- | ------------- | ----- |
| development | | |
| test | | |
| staging | | |
| production | | |

Rules:

- Do not commit local secrets.
- Update env/config examples when adding variables.
- Access config through project-approved abstractions.

---

## 8. Testing Structure `[OPTIONAL]`

| Category | Location | Notes |
| -------- | -------- | ----- |
| Unit | | |
| Integration | | |
| E2E/UI | | |

---

## 9. Logging & Monitoring `[REQUIRED]`

Use structured logs.

- Backend/API: include request/correlation id.
- Frontend/mobile/desktop: include screen/route/action context and correlation id when calling backend.
- Jobs/workers: include job id, queue/topic, retry count, and correlation id when available.

Production sink:

```text
[CloudWatch | Datadog | ELK | Sentry | Firebase Crashlytics | etc.]
```

---

## 10. Feature Scaffolding `[REQUIRED]`

This section describes placement patterns only. It does not replace feature `tasks.md`.

### Scaffold a new feature

- [ ] Identify the module/folder using product glossary and Section 2.
- [ ] Create only the shell folders/files required by approved design.
- [ ] Place DTO/entity/repository/service/controller/component/page/test files according to Section 6.
- [ ] Register module/barrel/DI/routes only when the feature spec requires it.

### Add a new module

- [ ] Create folder according to Section 2.
- [ ] Define dependencies in Sections 3 and 5.
- [ ] Add public module/barrel definition if project convention requires it.

### Refactor

- [ ] Ensure relevant tests or verification exist.
- [ ] Refactor in small steps.
- [ ] Update this file if structure changes.
- [ ] Re-check import/dependency rules.

---

## 11. Deployment `[OPTIONAL]`

```text
[build/deploy flow]
```

---

## 12. Quick Reference `[OPTIONAL]`

| I want to... | Use |
| ------------ | --- |
| Add a feature | Section 10 for scaffolding; feature `tasks.md` for implementation |
| Place a file | Section 6 |
| Import another module | Section 5 |
| Add env var | Section 7 + tech.md |

### Module ↔ Business Domain

| Module / Feature | Business Domain |
| ---------------- | --------------- |
|                  |                 |

---

## 13. Open Questions `[REQUIRED]`

Write `None.` when resolved.

-
