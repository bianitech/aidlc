---
name: structure-{project name, kebab-case}
version: 1.0.0
description: {1-sentence summary — project type + main architecture pattern, don't repeat the content of Section 1 Architecture Overview}
based-on: {document path / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# structure.md — Architecture & Directory Structure

> **Agent Instructions:**
>
> - When creating a new file → check **Section 6 (File Placement Rules)**.
> - When importing a module → check **Section 5 (Import & Dependency Rules)** to avoid circular dependencies.
> - When naming a file/folder → check **Section 6 (Naming Conventions)**.
> - When adding a new feature → use **Section 10 (Feature Scaffolding)** to lay out files per pattern; the detailed implementation order lives in the feature spec's `tasks.md`.
> - When naming a module/folder → use the exact term from `product.md` Section 3 (Glossary) — don't invent names.
> - When writing code in a file → follow the coding standards in `tech.md` Section 3.
> - This file defines **WHERE** (structure, file location, dependency) — business domain is in `product.md`, coding standards are in `tech.md`.
> - `[REQUIRED]` = must be fully filled in. `[OPTIONAL]` = fill in only if applicable.

---

## 0. Project Type `[REQUIRED]`

<!--
Declare the project type so the agent reads the correct context in the sections below.
-->

```
Project Type: [Backend API | Frontend SPA | SSR Web App | Mobile App | Desktop App | Monorepo]
Language:     [TypeScript | Dart | Swift | Kotlin | Python | ...]
```

---

## 1. Architecture Overview `[REQUIRED]`

### Pattern

```
Pattern:  [Monolith | Modular Monolith | Microservices | Serverless | Client-only]
Style:    [Layered | Clean Architecture | DDD | Hexagonal | MVC | MVVM | BLoC | Flux/Redux]
```

**Rationale:**

<!--
Example: "Modular Monolith + Layered. Small team < 5 devs, low traffic in the early phase.
Modules are decoupled so a microservice can be extracted later if needed to scale."
-->

### Architecture Diagram

<!--
Text diagram showing the main components and data flow direction.

Backend:
  [Client] → [API Gateway] → [App Server: Module A, Module B, Shared] → [DB | Cache | Queue]

Frontend SPA:
  [Browser] → [React App] → [Feature Modules] → [API calls]
                          → [Shared / Design System]

SSR (Next.js):
  [Browser] → [Next.js Server] → [Server Components] → [DB / External APIs]
                               → [Client Components]
                               → [API Routes / Server Actions]

Mobile (Flutter/RN):
  [UI] → [BLoC/ViewModel] → [UseCase] → [Repository] → [Remote DS | Local DS]

Desktop (Electron/Tauri):
  [Renderer/WebView] ←IPC→ [Main Process] → [Native APIs | File System | Local DB]
-->

```
[Fill in the actual diagram]
```

### Main Components

| Component | Role | Technology |
| --------- | ------- | ---------- |
|           |         |            |

---

## 2. Directory Structure `[REQUIRED]`

<!--
MUST have an inline comment explaining the purpose of each folder.
Replace the tree below with the project's actual structure — keep the `# [description]` comment on each line.

⚠️ LISTING DEPTH RULE:
- List down to the FOLDER level, don't list files for each feature.
- Use `[domain]/` or `[feature]/` as a placeholder for feature modules — don't enumerate every feature.
- Only list files that are CORE INFRASTRUCTURE files (main.ts, app.tsx, pubspec.yaml...).
- Feature-specific files (UserController, OrderService...) are a byproduct of following this structure — don't declare them here.

✅ CORRECT (list the folder skeleton + placeholder):
  src/modules/[domain]/       # Each domain has structure: controllers/ services/ repositories/
  src/shared/

❌ WRONG (listing feature-specific files):
  src/modules/auth/controllers/UserController.ts
  src/modules/auth/services/AuthService.ts

─── TEMPLATE A: Backend API (NestJS / Express / FastAPI / ...) ────────────────
project-root/
├── src/
│   ├── modules/                  # Feature modules — one folder per business domain
│   │   └── [domain]/             # Structure within each domain: controllers/ services/ repositories/ dto/ entities/
│   ├── shared/                   # Shared code, no domain-specific business logic
│   │   ├── guards/
│   │   ├── middlewares/
│   │   ├── filters/
│   │   ├── pipes/
│   │   ├── decorators/
│   │   └── utils/
│   ├── config/
│   ├── database/
│   │   ├── migrations/           # DO NOT modify already-applied files
│   │   └── seeds/
│   └── main.ts
├── test/                         # E2E tests
├── docs/
├── scripts/
├── .env.example
└── docker-compose.yml

─── TEMPLATE B: Frontend SPA (React / Vue / Angular) ─────────────────────────
project-root/
├── src/
│   ├── features/                 # Feature modules
│   │   └── [feature]/            # Structure within each feature: components/ hooks/ store/ api/ types/ index.ts
│   ├── shared/
│   │   ├── components/           # Reusable UI components
│   │   ├── hooks/
│   │   └── utils/
│   ├── app/
│   │   ├── router/
│   │   ├── store/                # Root store
│   │   └── App.tsx
│   ├── assets/
│   └── styles/
├── tests/                        # E2E tests
└── package.json

─── TEMPLATE C: SSR Web App (Next.js / Nuxt / Remix) ─────────────────────────
project-root/
├── src/
│   ├── app/                      # File-based routing
│   │   ├── (public)/             # Route groups — each group has page.tsx + layout.tsx
│   │   ├── (auth)/
│   │   ├── api/                  # API Route Handlers
│   │   └── layout.tsx
│   ├── features/
│   │   └── [feature]/            # Structure within each feature: components/ hooks/ actions/ types/
│   ├── shared/
│   │   ├── components/
│   │   └── utils/
│   └── server/                   # Server-only code
│       ├── db/
│       ├── services/
│       └── auth/
├── public/
└── package.json

─── TEMPLATE D: Mobile App (Flutter / React Native) ──────────────────────────
project-root/
├── lib/                          # Flutter (or src/ for RN)
│   ├── features/
│   │   └── [feature]/            # Structure within each feature: data/ domain/ presentation/
│   │       ├── data/             # datasources/ models/ repositories/
│   │       ├── domain/           # entities/ repositories/ usecases/
│   │       └── presentation/     # bloc/ pages/ widgets/
│   ├── core/                     # App-wide shared code
│   │   ├── network/
│   │   ├── storage/
│   │   ├── error/
│   │   └── constants/
│   ├── shared/
│   │   ├── widgets/
│   │   └── theme/
│   └── main.dart
├── test/
├── assets/
└── pubspec.yaml

─── TEMPLATE E: Desktop App (Electron / Tauri) ────────────────────────────────
project-root/
├── src/
│   ├── main/                     # Main process
│   │   ├── ipc/                  # IPC handlers
│   │   ├── services/             # Native services (infrastructure, don't list individual service files)
│   │   └── database/
│   ├── renderer/                 # Renderer process (Web app — use Template B)
│   └── preload/                  # Safe bridge between main and renderer
├── resources/
└── package.json
-->

```
[Replace with the actual directory tree — delete the template comments above after choosing]
```

### Key Rules

- [Rule 1 — e.g.: "Each business domain = 1 folder under modules/"]
- [Rule 2 — e.g.: "A feature only exports via index.ts — no deep imports into internal files"]

---

## 3. Module Responsibilities `[REQUIRED]`

<!--
The agent uses this section to know which module to implement a new feature into.
-->

| Module / Feature | Does what                           | Does NOT do          | Dependencies                    |
| ---------------- | -------------------------------- | ---------------------- | -------------------------------- |
| `auth`           |                                  |                       |                                 |
| `shared`         | Shared utilities, components | Domain-specific business logic | Must not depend on any feature |
|                  |                                  |                       |                                 |

### Dependency Graph

<!--
Rule: dependencies must form a DAG — no cycles.

Backend:  [auth] → [users] → [shared]
Frontend: [checkout] → [cart] → [shared]
Mobile:   [presentation] → [domain] ← [data]
-->

```
[Draw the actual dependency graph]
```

---

## 4. Layer Definitions `[REQUIRED]`

<!--
The agent uses this section to know which layer to put logic in.
Choose the appropriate model, remove the unused ones.

─── Backend (Layered) ────────────────────────────────────────
Controller → Service → Repository → Database

Layer        | Contains                          | Does NOT contain
Controller   | Parse req, validate, call service | Business logic, DB calls
Service      | Business rules, orchestration     | HTTP context, direct DB queries
Repository   | DB queries, data mapping          | Business rules, HTTP context

─── Frontend (Feature-based) ─────────────────────────────────
Page → Component → Hook/Store → API Layer

Layer     | Contains                      | Does NOT contain
Page      | Compose layout, route setup  | Business logic, raw API calls
Component | Render UI, handle events     | Direct store mutations, API calls
Hook/Store| State management, effects    | UI rendering
API Layer | HTTP calls, data transform   | Business logic, UI state

─── Mobile (Clean Architecture) ──────────────────────────────
Presentation → Domain (UseCase) → Data (Repository → DataSource)

Layer        | Contains                        | Does NOT contain
Presentation | UI, BLoC/ViewModel             | Business rules, DB/API calls
Domain       | Entities, UseCases, Interfaces | Framework deps, implementation
Data         | Repository impl, DataSource    | UI logic, business rules
-->

```
[Fill in the actual layer diagram]
```

| Layer | Contains | Does NOT contain |
| ----- | ------- | ------------- |
|       |         |               |

**Dependency direction:**

```
✅ [A] → [B] → [C]
❌ [C] → [A] (reverse direction)
❌ [A] ↔ [B] (circular)
```

---

## 5. Import & Dependency Rules `[REQUIRED]`

### Path Convention

```typescript
// ✅ Absolute imports using path alias (cross-module)
import { UserService } from '@/features/users';
import { Button } from '@/shared/components/Button';

// ✅ Relative imports only within the same module/folder
import { CreateUserDto } from './dto/create-user.dto';

// ❌ Deep relative path cross-module
import { UserService } from '../../../features/users/services/user.service';
```

### Path Aliases

```json
// tsconfig.json
{
  "@/*": ["src/*"],
  "@features/*": ["src/features/*"],
  "@shared/*": ["src/shared/*"]
}
// Flutter: package imports — import 'package:[app]/features/auth/...';
```

### Dependency Matrix

<!--
Fill in the actual module/feature names.
-->

```
               feat_A  feat_B  shared  config
feat_A           -       ?      ✅      ✅
feat_B           ❌      -      ✅      ✅
shared           ❌      ❌     -       ✅

✅ can import | ❌ cannot import | ? fill in later
```

```bash
# Detect circular imports
[command]  # npx madge --circular src/
```

---

## 6. File & Folder Naming `[REQUIRED]`

<!--
Fill in the convention appropriate to the project type.
-->

```
Folders:                 kebab-case              users/, order-items/
TypeScript files:        [name].[type].ts        user.service.ts, create-user.dto.ts
React components:        PascalCase.tsx           LoginForm.tsx
Flutter/Dart files:      snake_case.dart          user_repository.dart
Test files (TS):         [name].spec.ts           user.service.spec.ts
Test files (Dart):       [name]_test.dart         user_repository_test.dart
```

**File Placement Rules:**

| File type | Location | Naming pattern | Example |
| --------- | ----- | -------------- | ----- |
|           |       |                |       |

<!--
─── Backend suggestions ──────────────────────────────────────────────────────────
| Controller      | src/modules/[domain]/controllers/   | [domain].controller.ts    |
| Service         | src/modules/[domain]/services/      | [domain].service.ts       |
| Repository      | src/modules/[domain]/repositories/  | [domain].repository.ts    |
| DTO             | src/modules/[domain]/dto/           | [action]-[domain].dto.ts  |
| Entity          | src/modules/[domain]/entities/      | [domain].entity.ts        |
| DB Migration    | src/database/migrations/            | [timestamp]_[desc].ts     |
| Unit Test       | Next to the source file             | [filename].spec.ts        |
| E2E Test        | test/[domain]/                      | [domain].e2e-spec.ts      |

─── Frontend SPA suggestions ─────────────────────────────────────────────────────
| Page            | src/features/[feat]/pages/          | [Name]Page.tsx            |
| Component (feat)| src/features/[feat]/components/     | [Name].tsx                |
| Component (shared)| src/shared/components/            | [Name].tsx                |
| Hook (feature)  | src/features/[feat]/hooks/          | use[Name].ts              |
| Hook (shared)   | src/shared/hooks/                   | use[Name].ts              |
| Store/Slice     | src/features/[feat]/store/          | [feat].slice.ts           |
| API call        | src/features/[feat]/api/            | [feat].api.ts             |
| Feature barrel  | src/features/[feat]/                | index.ts                  |

─── Mobile Flutter suggestions ───────────────────────────────────────────────────
| Widget          | lib/features/[feat]/presentation/widgets/   | [Name]Widget.dart      |
| Page            | lib/features/[feat]/presentation/pages/     | [name]_page.dart       |
| BLoC            | lib/features/[feat]/presentation/bloc/      | [name]_bloc.dart       |
| UseCase         | lib/features/[feat]/domain/usecases/        | [action]_[entity].dart |
| Entity          | lib/features/[feat]/domain/entities/        | [name].dart            |
| Repository impl | lib/features/[feat]/data/repositories/      | [name]_repo_impl.dart  |
| Model           | lib/features/[feat]/data/models/            | [name]_model.dart      |
-->

---

## 7. Configuration & Environments `[REQUIRED]`

```
project-root/
├── .env                    # Local values — DO NOT commit
├── .env.example            # Template — MUST commit, update when adding a var
└── .env.test               # Test env — can commit (no secrets)
```

| Profile       | Database      | Log Level | Notes             |
| ------------- | ------------- | --------- | ----------------- |
| `development` | Local DB      | `debug`   | Hot reload        |
| `test`        | Test DB       | `error`   | No external calls |
| `staging`     | Staging DB    | `info`    | Production-like   |
| `production`  | Production DB | `warn`    | Secret manager    |

**Config access:**

```typescript
// ✅ Read via an abstraction — don't read process.env directly in business code
const dbUrl = configService.get<string>('database.url');           // NestJS
const apiUrl = import.meta.env.VITE_API_URL;                       // Vite/React (API layer only)
const apiUrl = const String.fromEnvironment('API_URL');            // Flutter

// ❌ process.env.DATABASE_URL in a service/component — only allowed in config files
```

---

## 8. Testing Structure `[OPTIONAL]`

```
─── Backend / Frontend ──────────────────────────────────────────
src/features/[feat]/services/
├── user.service.ts
└── user.service.spec.ts         ← Unit test next to source

test/[feat]/
└── users.e2e-spec.ts            ← E2E tests

─── Flutter ─────────────────────────────────────────────────────
lib/features/[feat]/domain/usecases/get_user.dart
test/features/[feat]/domain/usecases/get_user_test.dart  ← Mirrors lib/ structure
```

| Category     | Scope                 | Mock                        |
| ------------ | --------------------- | --------------------------- |
| Unit         | Single class/function | Mock all dependencies    |
| Integration  | Module + real infra   | Mock external HTTP          |
| E2E / Widget | Full flow             | Mock external services only |

---

## 9. Logging & Monitoring `[REQUIRED]`

<!--
Adjust per project type. Backend/API needs request tracing; frontend/mobile/desktop needs screen/action context, crash reporting, or appropriate telemetry.
-->

```json
{
  "timestamp": "2024-01-01T00:00:00.000Z",
  "level": "info",
  "message": "Order created",
  "context": "OrderService",
  "requestId": "uuid",
  "userId": "uuid",
  "meta": {}
}
```

- Backend/API: every HTTP request must have a `requestId` (UUID) at entry, passed through the whole lifecycle; response header `X-Request-Id`
- Frontend/mobile/desktop: logs must have screen/route/action context and a correlation id when calling the backend
- Background jobs/workers: logs must have job id, queue/topic, retry count, and a correlation id if applicable

```
Development:  stdout / console
Production:   [CloudWatch | Datadog | ELK | Firebase Crashlytics | Sentry]
```

---

## 10. Feature Scaffolding `[REQUIRED]`

<!--
After filling in Section 0 (Project Type), uncomment the matching checklist below and delete the unused ones.
This checklist only describes the file-placement scaffolding/pattern for the project type.
It does NOT replace an implementation plan; task order, concrete file lists, API/data design, test cases, and acceptance criteria belong to `context/specs/<feature-slug>/tasks.md` + `design.md`.
The checklist must be plain text, no comments.
-->

<!--
⚠️ INSTRUCTIONS FOR FILLING IN THE TEMPLATE:
1. Check the Project Type declared in Section 0
2. Copy the matching checklist below out of the comment block
3. Delete the unused checklists
4. Delete this comment block once done
-->

<!-- ─── Backend API ─────────────────────────────────────────────────
### Scaffold a new feature — Backend API

- [ ] 1. Determine which module it belongs to (`product.md` Section 5 — Entity Map)
- [ ] 2. Create the folder/layer shell per Section 2 and Section 4
- [ ] 3. Place DTO/entity/repository/service/controller per Section 6 when `design.md` requires it
- [ ] 4. Register the module/barrel per project convention
- [ ] 5. Place test files per Section 8 when `tasks.md` requires it
- [ ] 6. Update `.env.example` if the feature spec adds an env var
-->

<!-- ─── Frontend SPA ──────────────────────────────────────────────
### Scaffold a new feature — Frontend SPA

- [ ] 1. Determine the feature folder (Section 2 — Directory Structure)
- [ ] 2. Create shell folders for components/hooks/store/api/types per Section 2 if the feature spec needs it
- [ ] 3. Place page/component/hook/store/api files per Section 6
- [ ] 4. Export via the feature `index.ts` if the project uses barrels
- [ ] 5. Place test files per Section 8 when `tasks.md` requires it
-->

<!-- ─── SSR Web App (Next.js / Nuxt / Remix) ─────────────────────
### Scaffold a new feature — SSR Web App

- [ ] 1. Create the feature module (Section 2 — Directory Structure)
- [ ] 2. Place server-side/client-side files per layer and route convention
- [ ] 3. Create the API route/server action shell when `design.md` requires it
- [ ] 4. Place test files per Section 8 when `tasks.md` requires it
-->

<!-- ─── Mobile App (Flutter / React Native) ──────────────────────
### Scaffold a new feature — Mobile App

- [ ] 1. Create shell folders for domain/data/presentation per Section 2
- [ ] 2. Place Entity/UseCase/Repository/Model/BLoC/Page/Widget per Section 6 when `design.md` requires it
- [ ] 3. Register DI/routes per project convention if the feature spec requires it
- [ ] 4. Place unit/widget tests per Section 8 when `tasks.md` requires it
-->

<!-- ─── Mobile App (Swift / Kotlin / Java / Objective-C) ─────────
### Scaffold a new feature — Native Mobile

- [ ] 1. Place Model/Entity/Repository/ViewModel/View per project convention when `design.md` requires it
- [ ] 2. Register DI/navigation per convention if the feature spec requires it
- [ ] 3. Place unit/UI tests per Section 8 when `tasks.md` requires it
-->

### Adding a new module

- [ ] 1. Create the folder per the Section 2 structure
- [ ] 2. Determine dependencies with other modules (update Section 3 & 5)
- [ ] 3. Create the barrel file / module definition
- [ ] 4. Follow the "Scaffold a new feature" checklist for the first item

### Refactoring

- [ ] 1. Ensure tests cover the code about to be refactored
- [ ] 2. Refactor in small steps — not many files at once
- [ ] 3. Run tests after each step
- [ ] 4. Update this file if the structure changes
- [ ] 5. Check import rules after refactoring (Section 5)

---

## 11. Deployment `[OPTIONAL]`

```
Backend:  npm run build → dist/ → Docker image
Frontend: npm run build → dist/ → CDN / static hosting
Mobile:   flutter build apk/ipa → App store
Desktop:  npm run make → out/ → Installer
```

```
project-root/
├── Dockerfile
├── Dockerfile.dev
├── docker-compose.yml       # Local dev
└── docker-compose.test.yml  # Test env
```

---

## 12. Quick Reference `[OPTIONAL]`

| I want to...           | Do this                                   |
| --------------------- | ----------------------------------------- |
| Add a new feature      | Use Section 10 to scaffold; follow `tasks.md` to implement |
| Know where to put file X | Section 6 File Placement Rules           |
| Import from another module | Section 5 Dependency Matrix              |
| Add an env var          | Add it to `.env.example` + tech.md        |
| Add a DB table/column  | Migration in `database/migrations/`   |
| Debug a request         | Find `X-Request-Id` in the response header |

### Module ↔ Business Domain

| Module / Feature | Business Domain (product.md)        |
| ---------------- | ----------------------------------- |
| `auth`           | Authentication & Session Management |
|                  |                                     |

---

## 13. Open Questions `[REQUIRED]`

<!--
Record questions needing user confirmation before structure.md is considered approved.
If there are none: write "None."
-->

-
