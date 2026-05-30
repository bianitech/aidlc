# structure.md — Architecture & Directory Structure

> **Agent Instructions:**
>
> - When creating a new file → check **Section 6 (File Placement Rules)**.
> - When importing a module → check **Section 5 (Import & Dependency Rules)** to avoid circular dependencies.
> - When naming files/folders → check **Section 6 (Naming Conventions)**.
> - When adding a new feature → follow **Section 10 (Workflow)** step-by-step.
> - When naming modules/folders → use the correct terms from `product.md` Section 3 (Glossary) — do not invent names.
> - When writing code in a file → follow the coding standards in `tech.md` Section 3.
> - This file defines **WHERE** (structure, file locations, dependencies) — business domain is in `product.md`, coding standards are in `tech.md`.
> - `[REQUIRED]` = must be filled in completely. `[OPTIONAL]` = only fill in if applicable.

---

## 0. Project Type `[REQUIRED]`

<!--
Declare the project type so the agent reads the correct context in sections below.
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

**Reason for this choice:**

<!--
Example: "Modular Monolith + Layered. Small team < 5 devs, low traffic in early stage.
Modules are separated so microservices can be extracted later if scaling is needed."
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
[Fill in actual diagram]
```

### Main Components

| Component | Role | Technology |
| --------- | ---- | ---------- |
|           |      |            |

---

## 2. Directory Structure `[REQUIRED]`

<!--
MUST include inline comments explaining the purpose of each folder.
Replace the tree below with the actual project structure — keep the `# [description]` comment on each line.

─── TEMPLATE A: Backend API (NestJS / Express / FastAPI / ...) ────────────────
project-root/
├── src/
│   ├── modules/                  # Feature modules — one folder per business domain
│   │   ├── auth/
│   │   │   ├── controllers/      # HTTP handlers — parse request/response
│   │   │   ├── services/         # Business logic
│   │   │   ├── repositories/     # Data access
│   │   │   ├── dto/              # Input/output shapes
│   │   │   ├── entities/         # ORM models
│   │   │   └── auth.module.ts
│   │   └── [domain]/
│   ├── shared/                   # Shared code, no specific business logic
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
│   │   ├── auth/
│   │   │   ├── components/       # Components only used within this feature
│   │   │   ├── hooks/            # Feature-specific custom hooks
│   │   │   ├── store/            # Redux slice / Zustand store
│   │   │   ├── api/              # API calls
│   │   │   ├── types/
│   │   │   └── index.ts          # Public API — only export what is needed
│   │   └── [feature]/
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
│   │   ├── (public)/
│   │   │   ├── page.tsx
│   │   │   └── layout.tsx
│   │   ├── (auth)/
│   │   ├── api/                  # API Route Handlers
│   │   └── layout.tsx
│   ├── features/
│   │   └── [feature]/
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
│   │   └── auth/
│   │       ├── data/
│   │       │   ├── datasources/  # Remote (API) & Local (DB/cache)
│   │       │   ├── models/       # JSON serialization
│   │       │   └── repositories/ # Repository implementation
│   │       ├── domain/
│   │       │   ├── entities/     # Pure domain objects
│   │       │   ├── repositories/ # Abstract interfaces
│   │       │   └── usecases/
│   │       └── presentation/
│   │           ├── bloc/         # or providers/, viewmodels/
│   │           ├── pages/
│   │           └── widgets/
│   ├── core/                     # Shared across the entire app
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
│   │   ├── services/             # Native services
│   │   ├── database/
│   │   └── index.ts
│   ├── renderer/                 # Renderer process (Web app — use Template B)
│   └── preload/                  # Safe bridge between main and renderer
├── resources/
└── package.json
-->

```
[Replace with actual directory tree — delete the template comments above after choosing one]
```

### Key Rules

- [Rule 1 — example: "Each business domain = 1 folder in modules/"]
- [Rule 2 — example: "Features only export via index.ts — do not import deep into internal files"]

---

## 3. Module Responsibilities `[REQUIRED]`

<!--
Agent uses this section to know which module to implement a new feature in.
-->

| Module / Feature | Does                           | Does NOT do           | Dependencies                    |
| ---------------- | ------------------------------ | --------------------- | ------------------------------- |
| `auth`           |                                |                       |                                 |
| `shared`         | Utilities, shared components   | Specific business logic | Does not depend on any feature |
|                  |                                |                       |                                 |

### Dependency Graph

<!--
Rule: dependencies must form a DAG — no cycles.

Backend:  [auth] → [users] → [shared]
Frontend: [checkout] → [cart] → [shared]
Mobile:   [presentation] → [domain] ← [data]
-->

```
[Draw actual dependency graph]
```

---

## 4. Layer Definitions `[REQUIRED]`

<!--
Agent uses this section to know which layer to put logic in.
Choose the appropriate model, delete unused parts.

─── Backend (Layered) ────────────────────────────────────────
Controller → Service → Repository → Database

Layer        | Contains                         | Does NOT contain
Controller   | Parse req, validate, call service | Business logic, DB calls
Service      | Business rules, orchestration     | HTTP context, direct DB queries
Repository   | DB queries, data mapping          | Business rules, HTTP context

─── Frontend (Feature-based) ─────────────────────────────────
Page → Component → Hook/Store → API Layer

Layer     | Contains                     | Does NOT contain
Page      | Compose layout, route setup  | Business logic, raw API calls
Component | Render UI, handle events     | Direct store mutations, API calls
Hook/Store| State management, effects    | UI rendering
API Layer | HTTP calls, data transform   | Business logic, UI state

─── Mobile (Clean Architecture) ──────────────────────────────
Presentation → Domain (UseCase) → Data (Repository → DataSource)

Layer        | Contains                       | Does NOT contain
Presentation | UI, BLoC/ViewModel             | Business rules, DB/API calls
Domain       | Entities, UseCases, Interfaces | Framework deps, implementation
Data         | Repository impl, DataSource    | UI logic, business rules
-->

```
[Fill in actual layer diagram]
```

| Layer | Contains | Does NOT contain |
| ----- | -------- | ---------------- |
|       |          |                  |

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
Fill in actual module/feature names.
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
Fill in the convention appropriate for the project type.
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

| File type | Place in | Naming pattern | Example |
| --------- | -------- | -------------- | ------- |
|           |          |                |         |

<!--
─── Backend suggestions ──────────────────────────────────────────────────────
| Controller      | src/modules/[domain]/controllers/   | [domain].controller.ts    |
| Service         | src/modules/[domain]/services/      | [domain].service.ts       |
| Repository      | src/modules/[domain]/repositories/  | [domain].repository.ts    |
| DTO             | src/modules/[domain]/dto/           | [action]-[domain].dto.ts  |
| Entity          | src/modules/[domain]/entities/      | [domain].entity.ts        |
| DB Migration    | src/database/migrations/            | [timestamp]_[desc].ts     |
| Unit Test       | Next to source file                 | [filename].spec.ts        |
| E2E Test        | test/[domain]/                      | [domain].e2e-spec.ts      |

─── Frontend SPA suggestions ─────────────────────────────────────────────────
| Page            | src/features/[feat]/pages/          | [Name]Page.tsx            |
| Component (feat)| src/features/[feat]/components/     | [Name].tsx                |
| Component (shared)| src/shared/components/            | [Name].tsx                |
| Hook (feature)  | src/features/[feat]/hooks/          | use[Name].ts              |
| Hook (shared)   | src/shared/hooks/                   | use[Name].ts              |
| Store/Slice     | src/features/[feat]/store/          | [feat].slice.ts           |
| API call        | src/features/[feat]/api/            | [feat].api.ts             |
| Feature barrel  | src/features/[feat]/                | index.ts                  |

─── Mobile Flutter suggestions ───────────────────────────────────────────────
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
├── .env.example            # Template — MUST commit, update when adding vars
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
// ✅ Read via abstraction — do not read process.env directly in business code
const dbUrl = configService.get<string>('database.url');           // NestJS
const apiUrl = import.meta.env.VITE_API_URL;                       // Vite/React (API layer only)
const apiUrl = const String.fromEnvironment('API_URL');            // Flutter

// ❌ process.env.DATABASE_URL in service/component — only allowed in config files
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
test/features/[feat]/domain/usecases/get_user_test.dart  ← Mirror lib/ structure
```

| Category     | Scope                 | Mock                        |
| ------------ | --------------------- | --------------------------- |
| Unit         | Single class/function | Mock all dependencies       |
| Integration  | Module + real infra   | Mock external HTTP          |
| E2E / Widget | Full flow             | Mock external services only |

---

## 9. Logging & Monitoring `[REQUIRED]`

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

- Every HTTP request must have a `requestId` (UUID) at entry, passed through the entire lifecycle
- Response header: `X-Request-Id`

```
Development:  stdout / console
Production:   [CloudWatch | Datadog | ELK | Firebase Crashlytics | Sentry]
```

---

## 10. Workflow: Adding New Feature `[REQUIRED]`

<!--
After filling in Section 0 (Project Type), uncomment the correct checklist below and delete unused types.
AI will follow this checklist every time a new feature is added — MUST be in plain text, not commented.
-->

<!--
⚠️ INSTRUCTIONS FOR TEMPLATE AUTHOR:
1. See the Project Type declared in Section 0
2. Copy the corresponding checklist below out of the comment block
3. Delete unused checklists
4. Delete this comment block when done
-->

<!-- ─── Backend API ─────────────────────────────────────────────────
### Adding a new feature — Backend API

- [ ] 1. Identify which module it belongs to (`product.md` Section 5 — Entity Map)
- [ ] 2. Create/update DTO (input validation per `product.md` Section 6)
- [ ] 3. Update entity if needed
- [ ] 4. Create DB migration if schema changes
- [ ] 5. Implement Repository method
- [ ] 6. Implement Service logic (enforce business rules from `product.md` Section 6)
- [ ] 7. Implement Controller endpoint
- [ ] 8. Register in Module file
- [ ] 9. Unit tests + E2E tests (if project requires — see `tech.md` Section 7)
- [ ] 10. Update `.env.example` if adding env vars
- [ ] 11. Run lint + typecheck + tests (`tech.md` Section 1 — Commands)
-->

<!-- ─── Frontend SPA ──────────────────────────────────────────────
### Adding a new feature — Frontend SPA

- [ ] 1. Identify feature folder (Section 2 — Directory Structure)
- [ ] 2. Define types/interfaces (use terms from `product.md` Section 3)
- [ ] 3. Write API call function
- [ ] 4. Implement state (store / hook)
- [ ] 5. Create components
- [ ] 6. Create Page, connect to router
- [ ] 7. Export via feature `index.ts`
- [ ] 8. Unit tests + E2E tests (if project requires — see `tech.md` Section 7)
- [ ] 9. Run lint + typecheck + tests (`tech.md` Section 1 — Commands)
-->

<!-- ─── SSR Web App (Next.js / Nuxt / Remix) ─────────────────────
### Adding a new feature — SSR Web App

- [ ] 1. Create feature module (Section 2 — Directory Structure)
- [ ] 2. Server-side logic (`server/services/`)
- [ ] 3. Server Components (data fetching)
- [ ] 4. Client Components (interactivity)
- [ ] 5. Page (`app/[route]/page.tsx`)
- [ ] 6. API Route / Server Action if needed
- [ ] 7. Tests (if project requires — see `tech.md` Section 7)
- [ ] 8. Run lint + typecheck + tests (`tech.md` Section 1 — Commands)
-->

<!-- ─── Mobile App (Flutter / React Native) ──────────────────────
### Adding a new feature — Mobile App

- [ ] 1. Domain layer: Entity, Repository interface, UseCase
- [ ] 2. Data layer: Model, DataSource, Repository implementation
- [ ] 3. Presentation: BLoC/ViewModel, Widgets, Page
- [ ] 4. Register DI (get_it / injectable / provider)
- [ ] 5. Add routes
- [ ] 6. Unit tests (domain & data) + Widget tests (if project requires)
- [ ] 7. Run analyze + tests (`tech.md` Section 1 — Commands)
-->

<!-- ─── Mobile App (Swift / Kotlin / Java / Objective-C) ─────────
### Adding a new feature — Native Mobile

- [ ] 1. Define Model / Entity
- [ ] 2. Implement Repository / DataSource
- [ ] 3. Implement ViewModel / Presenter
- [ ] 4. Create View / ViewController / Fragment
- [ ] 5. Register in DI container / AppDelegate / Application
- [ ] 6. Add navigation
- [ ] 7. Unit tests + UI tests (if project requires)
- [ ] 8. Run build + lint + tests (`tech.md` Section 1 — Commands)
-->

### Adding a new module

- [ ] 1. Create folder following the structure in Section 2
- [ ] 2. Identify dependencies with other modules (update Sections 3 & 5)
- [ ] 3. Create barrel file / module definition
- [ ] 4. Follow the "Adding a new feature" checklist for the first item

### Refactoring

- [ ] 1. Ensure there are tests covering the code about to be refactored
- [ ] 2. Refactor in small steps — not many files at once
- [ ] 3. Run tests after each step
- [ ] 4. Update this file if structure changes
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

| I want to...              | Do this                                  |
| ------------------------- | ---------------------------------------- |
| Add a new feature         | Follow Section 10 checklist              |
| Know where to place file X| Section 6 File Placement Rules           |
| Import from another module| Section 5 Dependency Matrix              |
| Add an env var            | Add to `.env.example` + tech.md          |
| Add a DB table/column     | Migration in `database/migrations/`      |
| Debug a request           | Find `X-Request-Id` in response header   |

### Module ↔ Business Domain

| Module / Feature | Business Domain (product.md)        |
| ---------------- | ----------------------------------- |
| `auth`           | Authentication & Session Management |
|                  |                                     |
