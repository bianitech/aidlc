---
name: structure-{tên dự án, kebab-case}
version: 1.0.0
description: {Tóm tắt 1 câu — project type + pattern kiến trúc chính, không lặp lại nội dung Section 1 Architecture Overview}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# structure.md — Architecture & Directory Structure

> **Agent Instructions:**
>
> - Khi tạo file mới → tra **Section 6 (File Placement Rules)**.
> - Khi import module → tra **Section 5 (Import & Dependency Rules)** để tránh circular dependency.
> - Khi đặt tên file/folder → tra **Section 6 (Naming Conventions)**.
> - Khi thêm feature mới → dùng **Section 10 (Feature Scaffolding)** để đặt khung file đúng pattern; thứ tự triển khai chi tiết nằm trong `tasks.md` của feature spec.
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

<!--
Điều chỉnh theo project type. Backend/API cần request tracing; frontend/mobile/desktop cần screen/action context, crash reporting hoặc telemetry phù hợp.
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

- Backend/API: mỗi HTTP request phải có `requestId` (UUID) tại entry, pass qua toàn bộ lifecycle; response header `X-Request-Id`
- Frontend/mobile/desktop: log phải có screen/route/action context và correlation id khi gọi backend
- Background jobs/workers: log phải có job id, queue/topic, retry count, và correlation id nếu có

```
Development:  stdout / console
Production:   [CloudWatch | Datadog | ELK | Firebase Crashlytics | Sentry]
```

---

## 10. Feature Scaffolding `[REQUIRED]`

<!--
Sau khi điền Section 0 (Project Type), uncomment đúng checklist bên dưới và xóa các loại không dùng.
Checklist này chỉ mô tả scaffolding/pattern đặt file theo project type.
Nó KHÔNG thay thế implementation plan; thứ tự task, file list cụ thể, API/data design, test cases và acceptance criteria thuộc `context/specs/<feature-slug>/tasks.md` + `design.md`.
Checklist phải ở dạng plain text, không comment.
-->

<!--
⚠️ HƯỚNG DẪN CHO NGƯỜI ĐIỀN TEMPLATE:
1. Xem Project Type đã khai báo ở Section 0
2. Copy checklist tương ứng bên dưới ra ngoài comment block
3. Xóa các checklist không dùng
4. Xóa comment block này sau khi hoàn tất
-->

<!-- ─── Backend API ─────────────────────────────────────────────────
### Scaffold feature mới — Backend API

- [ ] 1. Xác định thuộc module nào (`product.md` Section 5 — Entity Map)
- [ ] 2. Tạo folder/layer shell theo Section 2 và Section 4
- [ ] 3. Đặt DTO/entity/repository/service/controller theo Section 6 khi `design.md` yêu cầu
- [ ] 4. Register module/barrel theo convention của project
- [ ] 5. Đặt test files theo Section 8 khi `tasks.md` yêu cầu
- [ ] 6. Update `.env.example` nếu feature spec thêm env var
-->

<!-- ─── Frontend SPA ──────────────────────────────────────────────
### Scaffold feature mới — Frontend SPA

- [ ] 1. Xác định feature folder (Section 2 — Directory Structure)
- [ ] 2. Tạo shell folders cho components/hooks/store/api/types theo Section 2 nếu feature spec cần
- [ ] 3. Đặt page/component/hook/store/api files theo Section 6
- [ ] 4. Export qua feature `index.ts` nếu project dùng barrel
- [ ] 5. Đặt test files theo Section 8 khi `tasks.md` yêu cầu
-->

<!-- ─── SSR Web App (Next.js / Nuxt / Remix) ─────────────────────
### Scaffold feature mới — SSR Web App

- [ ] 1. Tạo feature module (Section 2 — Directory Structure)
- [ ] 2. Đặt server-side/client-side files theo layer và route convention
- [ ] 3. Tạo API route/server action shell khi `design.md` yêu cầu
- [ ] 4. Đặt test files theo Section 8 khi `tasks.md` yêu cầu
-->

<!-- ─── Mobile App (Flutter / React Native) ──────────────────────
### Scaffold feature mới — Mobile App

- [ ] 1. Tạo shell folders domain/data/presentation theo Section 2
- [ ] 2. Đặt Entity/UseCase/Repository/Model/BLoC/Page/Widget theo Section 6 khi `design.md` yêu cầu
- [ ] 3. Register DI/routes theo convention của project nếu feature spec yêu cầu
- [ ] 4. Đặt unit/widget tests theo Section 8 khi `tasks.md` yêu cầu
-->

<!-- ─── Mobile App (Swift / Kotlin / Java / Objective-C) ─────────
### Scaffold feature mới — Native Mobile

- [ ] 1. Đặt Model/Entity/Repository/ViewModel/View theo convention của project khi `design.md` yêu cầu
- [ ] 2. Register DI/navigation theo convention nếu feature spec yêu cầu
- [ ] 3. Đặt unit/UI tests theo Section 8 khi `tasks.md` yêu cầu
-->

### Thêm module mới

- [ ] 1. Tạo folder theo cấu trúc Section 2
- [ ] 2. Xác định dependencies với modules khác (cập nhật Section 3 & 5)
- [ ] 3. Tạo barrel file / module definition
- [ ] 4. Follow checklist "Scaffold feature mới" cho item đầu tiên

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
| Thêm feature mới      | Dùng Section 10 để scaffold; làm theo `tasks.md` để implement |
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

---

## 13. Open Questions `[REQUIRED]`

<!--
Ghi các câu hỏi cần người dùng xác nhận trước khi coi structure.md là approved.
Nếu không còn câu hỏi: ghi "Không có."
-->

-
