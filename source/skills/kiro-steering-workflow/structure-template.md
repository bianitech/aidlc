# structure.md — Architecture & Directory Structure

> **Agent Instructions:**
>
> - Khi tạo file mới → tra **Section 6 (File Placement Rules)**.
> - Khi import module → tra **Section 5 (Import & Dependency Rules)** để tránh circular dependency.
> - Khi đặt tên file/folder → tra **Section 6 (Naming Conventions)**.
> - Khi thêm feature mới → follow **Section 10 (Workflow)** step-by-step.
> - Khi đặt tên module/folder → dùng đúng term từ `product.md` Section 3 (Glossary) — không tự đặt tên.
> - Khi viết code trong file → tuân theo coding standards trong `tech.md` Section 3.
> - File này định nghĩa **WHERE** (cấu trúc, vị trí file, dependency) — business domain nằm trong `product.md`, coding standards nằm trong `tech.md`.
> - `[REQUIRED]` = phải điền đầy đủ. `[OPTIONAL]` = chỉ điền nếu applicable.

---

## 0. Project Type `[REQUIRED]`

<!--
Khai báo loại dự án để agent đọc đúng context ở các sections phía sau.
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

**Lý do chọn:**

<!--
Ví dụ: "Modular Monolith + Layered. Team nhỏ < 5 dev, traffic thấp giai đoạn đầu.
Modules tách biệt để sau có thể extract microservice nếu cần scale."
-->

### Architecture Diagram

<!--
Text diagram thể hiện các component chính và chiều data flow.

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
[Điền diagram thực tế]
```

### Main Components

| Component | Vai trò | Technology |
| --------- | ------- | ---------- |
|           |         |            |

---

## 2. Directory Structure `[REQUIRED]`

<!--
PHẢI có inline comment giải thích purpose của mỗi folder.
Thay tree dưới đây bằng cấu trúc thực tế của project — giữ comment `# [mô tả]` trên mỗi dòng.

⚠️ QUY TẮC ĐỘ SÂU LISTING:
- Liệt kê đến cấp FOLDER, không liệt kê file của từng feature.
- Dùng `[domain]/` hoặc `[feature]/` làm placeholder cho các feature module — không enumerate từng feature.
- Chỉ liệt kê file khi đó là file INFRASTRUCTURE CỐT LÕI (main.ts, app.tsx, pubspec.yaml...).
- File cụ thể của feature (UserController, OrderService...) là sản phẩm của việc tuân theo cấu trúc này — không khai báo ở đây.

✅ ĐÚNG (liệt kê folder skeleton + placeholder):
  src/modules/[domain]/       # Mỗi domain có cấu trúc: controllers/ services/ repositories/
  src/shared/

❌ SAI (liệt kê file đặc thù của feature):
  src/modules/auth/controllers/UserController.ts
  src/modules/auth/services/AuthService.ts

─── TEMPLATE A: Backend API (NestJS / Express / FastAPI / ...) ────────────────
project-root/
├── src/
│   ├── modules/                  # Feature modules — mỗi business domain 1 folder
│   │   └── [domain]/             # Cấu trúc trong mỗi domain: controllers/ services/ repositories/ dto/ entities/
│   ├── shared/                   # Code dùng chung, không có business logic riêng
│   │   ├── guards/
│   │   ├── middlewares/
│   │   ├── filters/
│   │   ├── pipes/
│   │   ├── decorators/
│   │   └── utils/
│   ├── config/
│   ├── database/
│   │   ├── migrations/           # KHÔNG sửa file đã apply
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
│   │   └── [feature]/            # Cấu trúc trong mỗi feature: components/ hooks/ store/ api/ types/ index.ts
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
│   │   ├── (public)/             # Route groups — mỗi group có page.tsx + layout.tsx
│   │   ├── (auth)/
│   │   ├── api/                  # API Route Handlers
│   │   └── layout.tsx
│   ├── features/
│   │   └── [feature]/            # Cấu trúc trong mỗi feature: components/ hooks/ actions/ types/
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
├── lib/                          # Flutter (hoặc src/ cho RN)
│   ├── features/
│   │   └── [feature]/            # Cấu trúc trong mỗi feature: data/ domain/ presentation/
│   │       ├── data/             # datasources/ models/ repositories/
│   │       ├── domain/           # entities/ repositories/ usecases/
│   │       └── presentation/     # bloc/ pages/ widgets/
│   ├── core/                     # Dùng chung toàn app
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
│   │   ├── services/             # Native services (infrastructure, không liệt kê từng service file)
│   │   └── database/
│   ├── renderer/                 # Renderer process (Web app — dùng Template B)
│   └── preload/                  # Bridge an toàn giữa main và renderer
├── resources/
└── package.json
-->

```
[Thay bằng directory tree thực tế — xóa comment templates phía trên sau khi chọn]
```

### Key Rules

- [Rule 1 — ví dụ: "Mỗi business domain = 1 folder trong modules/"]
- [Rule 2 — ví dụ: "Feature chỉ export qua index.ts — không import sâu vào internal files"]

---

## 3. Module Responsibilities `[REQUIRED]`

<!--
Agent dùng section này để biết implement feature mới vào module nào.
-->

| Module / Feature | Làm gì                           | KHÔNG làm gì          | Dependencies                    |
| ---------------- | -------------------------------- | --------------------- | ------------------------------- |
| `auth`           |                                  |                       |                                 |
| `shared`         | Utilities, components dùng chung | Business logic cụ thể | Không depend bất kỳ feature nào |
|                  |                                  |                       |                                 |

### Dependency Graph

<!--
Rule: dependency phải là DAG — không có vòng tròn.

Backend:  [auth] → [users] → [shared]
Frontend: [checkout] → [cart] → [shared]
Mobile:   [presentation] → [domain] ← [data]
-->

```
[Vẽ dependency graph thực tế]
```

---

## 4. Layer Definitions `[REQUIRED]`

<!--
Agent dùng section này để biết đặt logic vào layer nào.
Chọn mô hình phù hợp, xóa phần không dùng.

─── Backend (Layered) ────────────────────────────────────────
Controller → Service → Repository → Database

Layer        | Chứa gì                          | KHÔNG chứa gì
Controller   | Parse req, validate, call service | Business logic, DB calls
Service      | Business rules, orchestration     | HTTP context, DB queries trực tiếp
Repository   | DB queries, data mapping          | Business rules, HTTP context

─── Frontend (Feature-based) ─────────────────────────────────
Page → Component → Hook/Store → API Layer

Layer     | Chứa gì                      | KHÔNG chứa gì
Page      | Compose layout, route setup  | Business logic, raw API calls
Component | Render UI, handle events     | Direct store mutations, API calls
Hook/Store| State management, effects    | UI rendering
API Layer | HTTP calls, data transform   | Business logic, UI state

─── Mobile (Clean Architecture) ──────────────────────────────
Presentation → Domain (UseCase) → Data (Repository → DataSource)

Layer        | Chứa gì                        | KHÔNG chứa gì
Presentation | UI, BLoC/ViewModel             | Business rules, DB/API calls
Domain       | Entities, UseCases, Interfaces | Framework deps, implementation
Data         | Repository impl, DataSource    | UI logic, business rules
-->

```
[Điền layer diagram thực tế]
```

| Layer | Chứa gì | KHÔNG chứa gì |
| ----- | ------- | ------------- |
|       |         |               |

**Dependency direction:**

```
✅ [A] → [B] → [C]
❌ [C] → [A] (ngược chiều)
❌ [A] ↔ [B] (circular)
```

---

## 5. Import & Dependency Rules `[REQUIRED]`

### Path Convention

```typescript
// ✅ Absolute imports dùng path alias (cross-module)
import { UserService } from '@/features/users';
import { Button } from '@/shared/components/Button';

// ✅ Relative imports chỉ trong cùng module/folder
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
Điền tên modules/features thực tế.
-->

```
               feat_A  feat_B  shared  config
feat_A           -       ?      ✅      ✅
feat_B           ❌      -      ✅      ✅
shared           ❌      ❌     -       ✅

✅ có thể import | ❌ không được import | ? điền sau
```

```bash
# Detect circular imports
[command]  # npx madge --circular src/
```

---

## 6. File & Folder Naming `[REQUIRED]`

<!--
Điền convention phù hợp với project type.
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

| Loại file | Đặt ở | Naming pattern | Ví dụ |
| --------- | ----- | -------------- | ----- |
|           |       |                |       |

<!--
─── Gợi ý Backend ──────────────────────────────────────────────────────────
| Controller      | src/modules/[domain]/controllers/   | [domain].controller.ts    |
| Service         | src/modules/[domain]/services/      | [domain].service.ts       |
| Repository      | src/modules/[domain]/repositories/  | [domain].repository.ts    |
| DTO             | src/modules/[domain]/dto/           | [action]-[domain].dto.ts  |
| Entity          | src/modules/[domain]/entities/      | [domain].entity.ts        |
| DB Migration    | src/database/migrations/            | [timestamp]_[desc].ts     |
| Unit Test       | Cạnh source file                    | [filename].spec.ts        |
| E2E Test        | test/[domain]/                      | [domain].e2e-spec.ts      |

─── Gợi ý Frontend SPA ─────────────────────────────────────────────────────
| Page            | src/features/[feat]/pages/          | [Name]Page.tsx            |
| Component (feat)| src/features/[feat]/components/     | [Name].tsx                |
| Component (shared)| src/shared/components/            | [Name].tsx                |
| Hook (feature)  | src/features/[feat]/hooks/          | use[Name].ts              |
| Hook (shared)   | src/shared/hooks/                   | use[Name].ts              |
| Store/Slice     | src/features/[feat]/store/          | [feat].slice.ts           |
| API call        | src/features/[feat]/api/            | [feat].api.ts             |
| Feature barrel  | src/features/[feat]/                | index.ts                  |

─── Gợi ý Mobile Flutter ───────────────────────────────────────────────────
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
├── .env                    # Local values — KHÔNG commit
├── .env.example            # Template — PHẢI commit, update khi thêm var
└── .env.test               # Test env — có thể commit (no secrets)
```

| Profile       | Database      | Log Level | Notes             |
| ------------- | ------------- | --------- | ----------------- |
| `development` | Local DB      | `debug`   | Hot reload        |
| `test`        | Test DB       | `error`   | No external calls |
| `staging`     | Staging DB    | `info`    | Production-like   |
| `production`  | Production DB | `warn`    | Secret manager    |

**Config access:**

```typescript
// ✅ Đọc qua abstraction — không đọc process.env trực tiếp trong business code
const dbUrl = configService.get<string>('database.url');           // NestJS
const apiUrl = import.meta.env.VITE_API_URL;                       // Vite/React (API layer only)
const apiUrl = const String.fromEnvironment('API_URL');            // Flutter

// ❌ process.env.DATABASE_URL trong service/component — chỉ được dùng trong config files
```

---

## 8. Testing Structure `[OPTIONAL]`

```
─── Backend / Frontend ──────────────────────────────────────────
src/features/[feat]/services/
├── user.service.ts
└── user.service.spec.ts         ← Unit test cạnh source

test/[feat]/
└── users.e2e-spec.ts            ← E2E tests

─── Flutter ─────────────────────────────────────────────────────
lib/features/[feat]/domain/usecases/get_user.dart
test/features/[feat]/domain/usecases/get_user_test.dart  ← Mirror cấu trúc lib/
```

| Category     | Scope                 | Mock                        |
| ------------ | --------------------- | --------------------------- |
| Unit         | Single class/function | Mock tất cả dependencies    |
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

- Mỗi HTTP request phải có `requestId` (UUID) tại entry, pass qua toàn bộ lifecycle
- Response header: `X-Request-Id`

```
Development:  stdout / console
Production:   [CloudWatch | Datadog | ELK | Firebase Crashlytics | Sentry]
```

---

## 10. Workflow: Adding New Feature `[REQUIRED]`

<!--
Sau khi điền Section 0 (Project Type), uncomment đúng checklist bên dưới và xóa các loại không dùng.
Checklist này AI sẽ follow mỗi khi thêm feature mới — PHẢI ở dạng plain text, không comment.
-->

<!--
⚠️ HƯỚNG DẪN CHO NGƯỜI ĐIỀN TEMPLATE:
1. Xem Project Type đã khai báo ở Section 0
2. Copy checklist tương ứng bên dưới ra ngoài comment block
3. Xóa các checklist không dùng
4. Xóa comment block này sau khi hoàn tất
-->

<!-- ─── Backend API ─────────────────────────────────────────────────
### Thêm feature mới — Backend API

- [ ] 1. Xác định thuộc module nào (`product.md` Section 5 — Entity Map)
- [ ] 2. Tạo/update DTO (input validation theo `product.md` Section 6)
- [ ] 3. Update entity nếu cần
- [ ] 4. Tạo DB migration nếu schema thay đổi
- [ ] 5. Implement Repository method
- [ ] 6. Implement Service logic (enforce business rules từ `product.md` Section 6)
- [ ] 7. Implement Controller endpoint
- [ ] 8. Register trong Module file
- [ ] 9. Unit tests + E2E tests (nếu project yêu cầu — xem `tech.md` Section 7)
- [ ] 10. Update `.env.example` nếu thêm env var
- [ ] 11. Chạy lint + typecheck + tests (`tech.md` Section 1 — Commands)
-->

<!-- ─── Frontend SPA ──────────────────────────────────────────────
### Thêm feature mới — Frontend SPA

- [ ] 1. Xác định feature folder (Section 2 — Directory Structure)
- [ ] 2. Định nghĩa types/interfaces (dùng term từ `product.md` Section 3)
- [ ] 3. Viết API call function
- [ ] 4. Implement state (store / hook)
- [ ] 5. Tạo components
- [ ] 6. Tạo Page, kết nối vào router
- [ ] 7. Export qua feature `index.ts`
- [ ] 8. Unit tests + E2E tests (nếu project yêu cầu — xem `tech.md` Section 7)
- [ ] 9. Chạy lint + typecheck + tests (`tech.md` Section 1 — Commands)
-->

<!-- ─── SSR Web App (Next.js / Nuxt / Remix) ─────────────────────
### Thêm feature mới — SSR Web App

- [ ] 1. Tạo feature module (Section 2 — Directory Structure)
- [ ] 2. Server-side logic (`server/services/`)
- [ ] 3. Server Components (data fetching)
- [ ] 4. Client Components (interactivity)
- [ ] 5. Page (`app/[route]/page.tsx`)
- [ ] 6. API Route / Server Action nếu cần
- [ ] 7. Tests (nếu project yêu cầu — xem `tech.md` Section 7)
- [ ] 8. Chạy lint + typecheck + tests (`tech.md` Section 1 — Commands)
-->

<!-- ─── Mobile App (Flutter / React Native) ──────────────────────
### Thêm feature mới — Mobile App

- [ ] 1. Domain layer: Entity, Repository interface, UseCase
- [ ] 2. Data layer: Model, DataSource, Repository implementation
- [ ] 3. Presentation: BLoC/ViewModel, Widgets, Page
- [ ] 4. Register DI (get_it / injectable / provider)
- [ ] 5. Add routes
- [ ] 6. Unit tests (domain & data) + Widget tests (nếu project yêu cầu)
- [ ] 7. Chạy analyze + tests (`tech.md` Section 1 — Commands)
-->

<!-- ─── Mobile App (Swift / Kotlin / Java / Objective-C) ─────────
### Thêm feature mới — Native Mobile

- [ ] 1. Định nghĩa Model / Entity
- [ ] 2. Implement Repository / DataSource
- [ ] 3. Implement ViewModel / Presenter
- [ ] 4. Tạo View / ViewController / Fragment
- [ ] 5. Register trong DI container / AppDelegate / Application
- [ ] 6. Add navigation
- [ ] 7. Unit tests + UI tests (nếu project yêu cầu)
- [ ] 8. Chạy build + lint + tests (`tech.md` Section 1 — Commands)
-->

### Thêm module mới

- [ ] 1. Tạo folder theo cấu trúc Section 2
- [ ] 2. Xác định dependencies với modules khác (cập nhật Section 3 & 5)
- [ ] 3. Tạo barrel file / module definition
- [ ] 4. Follow checklist "Thêm feature mới" cho item đầu tiên

### Refactor

- [ ] 1. Đảm bảo có tests cover code sắp refactor
- [ ] 2. Refactor từng bước nhỏ — không nhiều files cùng lúc
- [ ] 3. Chạy tests sau mỗi bước
- [ ] 4. Cập nhật file này nếu structure thay đổi
- [ ] 5. Kiểm tra import rules sau refactor (Section 5)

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

| Tôi muốn...           | Làm gì                                   |
| --------------------- | ---------------------------------------- |
| Thêm feature mới      | Follow Section 10 checklist              |
| Biết đặt file X ở đâu | Section 6 File Placement Rules           |
| Import từ module khác | Section 5 Dependency Matrix              |
| Thêm env var          | Thêm vào `.env.example` + tech.md        |
| Thêm DB table/column  | Migration trong `database/migrations/`   |
| Debug request         | Tìm `X-Request-Id` trong response header |

### Module ↔ Business Domain

| Module / Feature | Business Domain (product.md)        |
| ---------------- | ----------------------------------- |
| `auth`           | Authentication & Session Management |
|                  |                                     |
