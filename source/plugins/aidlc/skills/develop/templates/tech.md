---
name: tech-{tên project, kebab-case}
version: 1.0.0
description: {Tóm tắt 1 câu — ngôn ngữ/framework chính của stack, không lặp lại nội dung bảng Core Stack}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# tech.md — Tech Stack & Coding Standards

> **Agent Instructions:**
>
> - Đọc file này **trước khi generate bất kỳ code nào**.
> - Mọi code output phải conform **Section 3 (Coding Standards)** và **Section 4 (Forbidden Patterns)**.
> - Cần thêm package → kiểm tra **Section 2 (Approved Libraries)** trước. Nếu chưa có → hỏi, không tự ý thêm.
> - Không chắc về pattern → xem **Section 8 (Code Examples)** trước khi tự quyết định.
> - Trước khi implement business logic → đọc `product.md` Section 6 (Global Business Rules) và feature spec để biết rule cần enforce.
> - Trước khi tạo file mới → đọc `structure.md` Section 6 (File Placement Rules) để đặt đúng chỗ.
> - File này định nghĩa **HOW TO CODE** — business domain và feature spec nằm trong `product.md` và spec files.
> - `[REQUIRED]` = phải điền đầy đủ. `[OPTIONAL]` = chỉ điền nếu applicable.

---

## 1. Tech Stack `[REQUIRED]`

<!--
Điền theo loại dự án thực tế. Xóa các row không dùng.
Pin exact version khi critical, range khi flexible.
Agent dùng section này để không dùng API/syntax của version khác.

Gợi ý theo loại dự án:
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

> Xóa các row không applicable với dự án.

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

# Quality gates (chạy trước khi commit)
[command]       # lint
[command]       # type check
[command]       # test
[command]       # e2e / integration test (nếu có)
```

---

## 2. Approved Libraries `[REQUIRED]`

<!--
Agent PHẢI dùng những library này thay vì tìm alternatives.
Thêm package mới: phải có lý do rõ ràng, không thêm nếu stdlib hoặc library đã có đủ dùng.
-->

| Library | Purpose | Version | Import pattern |
| ------- | ------- | ------- | -------------- |
|         |         |         |                |
|         |         |         |                |

**Banned packages:**

| Package | Dùng thay bằng | Lý do |
| ------- | -------------- | ----- |
|         |                |       |

**Dependency policy:**

- Pin exact version cho security-sensitive packages (auth, crypto)
- Commit lockfile vào git (`package-lock.json` / `yarn.lock` / `pnpm-lock.yaml` / `pubspec.lock` / `Podfile.lock`...)
- Chạy audit tool phù hợp trước mỗi release (`npm audit` / `cargo audit` / `pip-audit`...)

---

## 3. Coding Standards `[REQUIRED]`

<!--
Agent phải follow toàn bộ section này khi generate code.
Điều chỉnh naming convention theo ngôn ngữ thực tế của dự án.
-->

### Naming Conventions

| Loại              | Convention | Ví dụ |
| ----------------- | ---------- | ----- |
| File              |            |       |
| Class / Component |            |       |
| Interface / Type  |            |       |
| Function / Method |            |       |
| Variable          |            |       |
| Constant          |            |       |
| Enum              |            |       |

<!--
Gợi ý theo ngôn ngữ:
  TypeScript/JS : file kebab-case, class PascalCase, fn camelCase, const UPPER_SNAKE
  Python        : file snake_case, class PascalCase, fn snake_case, const UPPER_SNAKE
  Swift/Kotlin  : file PascalCase, class PascalCase, fn camelCase, const camelCase
  Dart/Flutter  : file snake_case, class PascalCase, fn camelCase, const camelCase
-->

### Formatting

```
Package manager:  [npm / yarn / pnpm / pip / pub / cargo / ...] — chọn 1, KHÔNG mix
Indentation:      [2 / 4] spaces  (hoặc tabs nếu ngôn ngữ yêu cầu)
Line length:      max [100 / 120 / 80] characters
Quotes:           [single / double]
Semicolons:       [yes / no]  (nếu applicable)
Trailing comma:   [always / es5 / never]  (nếu applicable)
```

### Import / Module Order

```
1. Platform / language built-ins
2. Third-party packages
3. Internal — absolute (path alias / barrel)
4. Internal — relative
5. Assets / styles (nếu applicable)

Blank line giữa mỗi group. KHÔNG mix groups.
```

### Error Handling

```
✅ Dùng custom error class / typed error với error code
✅ Catch specific errors — không catch-all rồi bỏ qua
✅ Re-throw error không xử lý được
✅ Hiển thị lỗi thân thiện với user ở UI layer, log chi tiết ở service layer
❌ KHÔNG swallow errors silently (empty catch block)
❌ KHÔNG dùng null/undefined để biểu thị lỗi trong boundary nội bộ — dùng Result type, typed error, hoặc throw theo convention của project
```

### Logging

```
Levels: error (cần fix ngay) | warn (recoverable) | info (business event) | debug (dev only)

✅ Structured logging với context (userId, requestId, screen name...)
✅ Log ở service/domain layer — không log ở UI component
❌ KHÔNG log sensitive data (password, token, PII, payment info)
❌ KHÔNG dùng console.log / print trong production code — dùng logger service
```

### Input Validation

```
✅ Validate tất cả external input tại entry point (API handler / form submit / deep link param)
✅ Dùng schema validation library — không validate thủ công bằng if/else
✅ Sanitize output khi render dynamic content (XSS prevention)
❌ KHÔNG trust input từ client / external source mà không validate
```

### Async / Concurrency

```
✅ Dùng async/await (hoặc idiom tương đương của ngôn ngữ) — không dùng callback lồng nhau
✅ Parallel khi các operation không có dependency lẫn nhau
✅ Handle loading / error state rõ ràng ở UI
❌ KHÔNG sequential await không cần thiết — lãng phí thời gian
❌ KHÔNG block main thread / UI thread với heavy computation
```

### Type Safety

```
✅ Bật strict mode (TypeScript strict / Swift strict concurrency / Kotlin non-null by default...)
✅ Không dùng any / dynamic / Object khi có thể tránh
✅ Optional chaining và null-safe operators
❌ KHÔNG force unwrap / non-null assertion trừ khi có lý do rõ ràng và comment giải thích
```

### Comment Rules

- Viết comment giải thích **WHY**, không giải thích WHAT — code tốt tự giải thích WHAT
- Public API / exported function cần doc comment nếu behavior không self-evident
- TODO phải kèm ticket: `// TODO(#123): Implement rate limiting`
- Không comment out dead code — xóa thẳng, git đã track history

---

## 4. Forbidden Patterns `[REQUIRED]`

<!--
Agent PHẢI tránh tuyệt đối những pattern này.
Bổ sung thêm pattern đặc thù của ngôn ngữ / framework.
-->

| Pattern                       | Thay bằng                  | Lý do                    |
| ----------------------------- | -------------------------- | ------------------------ |
| `any` / dynamic type          | Type cụ thể hoặc `unknown` | Mất type safety          |
| Hardcode secrets / API keys   | Environment variables      | Security risk            |
| `console.log` / `print` debug | Logger service             | Không có structure/level |
| String concatenation cho SQL  | Parameterized queries      | SQL injection            |
| Catch-all error swallowing    | Explicit error handling    | Errors bị ẩn             |
| Mutable shared/global state   | Scoped / immutable state   | Race condition / bug     |
| Sync I/O trên main thread     | Async alternatives         | Blocking UI / event loop |
| `eval()` / dynamic code exec  | —                          | Security + performance   |

**Code smells cần tránh:**

- **God function / God component:** > 50 lines logic → tách nhỏ
- **Deep nesting:** > 3 levels → extract function hoặc early return
- **Magic numbers/strings:** `if (status === 3)` → dùng enum/constant
- **Duplicated logic:** copy-paste > 3 lần → extract utility / hook / helper
- **Prop drilling > 3 levels** (frontend): dùng context / state management

**Deprecated patterns trong project này:**

| Pattern cũ | Pattern mới | Lý do |
| ---------- | ----------- | ----- |
|            |             |       |

---

## 5. Security Standards `[REQUIRED]`

- Validate ALL external input tại entry point (API handler, form submit, CLI args, deep link, background job payload)
- Parameterized queries cho tất cả DB operations khi project có database
- Rate limiting trên public endpoints khi project có backend/API
- Sanitize output khi render dynamic HTML / deep link content

**Secrets:**

```
✅ Lưu trong environment variables / secret manager / keychain
✅ Rotate định kỳ
❌ KHÔNG commit vào git (kể cả trong comment)
❌ KHÔNG log (kể cả masked)
❌ KHÔNG hardcode trong source code hoặc bundle
❌ KHÔNG truyền qua URL parameter
```

**Auth:**

```
✅ Access token short-lived [e.g. 15 phút], refresh token long-lived [e.g. 7 ngày]
✅ Password: bcrypt / argon2, salt rounds ≥ 12, không lưu plaintext
✅ HTTPS only trên staging và production
✅ Certificate pinning cho mobile app (nếu applicable)
```

---

## 6. Definition of Done `[REQUIRED]`

<!--
Agent check list này trước khi coi một task là "done".
Bổ sung / bỏ bớt item theo loại dự án.
-->

**Code quality:**

- [ ] Không có type error (typecheck pass)
- [ ] Không có lint error (lint pass)
- [ ] Không có `any` / dynamic type, không có debug log, không có hardcoded secret
- [ ] Không có magic numbers — dùng enum/constant

**Testing:**

- [ ] Unit tests cho business logic mới
- [ ] Integration / E2E / Widget tests cho flow mới
- [ ] Coverage không giảm xuống dưới threshold

**UI / UX (nếu applicable):**

- [ ] Responsive / adaptive trên các screen size target
- [ ] Loading state và error state được handle
- [ ] Accessibility cơ bản (label, contrast, keyboard nav)

**Documentation:**

- [ ] Env vars / config mới thêm vào `.env.example` hoặc config template
- [ ] Breaking changes ghi trong commit message
- [ ] Public API / exported function có doc comment nếu cần

**Security:**

- [ ] Input validation đầy đủ
- [ ] Không log sensitive data
- [ ] Dependency audit không có critical/high issues mới

---

## 7. Testing Standards `[OPTIONAL]`

### Framework

```
Unit test:    [Jest / Vitest / XCTest / JUnit / pytest / ...]
E2E / UI:     [Playwright / Cypress / Detox / Espresso / XCUITest / ...]
Coverage:     [Istanbul / c8 / llvm-cov / ...]
Target:       [80%] overall, [100%] cho critical business logic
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
✅ Mock ở boundary của unit — không mock internal implementation
✅ Test behavior, không test implementation
❌ KHÔNG mock internal module của chính unit đang test
❌ KHÔNG test chỉ kiểm tra mock đã được gọi mà không assert kết quả
```

---

## 8. Code Examples `[OPTIONAL]`

<!--
Thêm example khi phát hiện agent hay generate sai pattern.
Đây là "show don't tell" cho agent.
Điền example phù hợp với ngôn ngữ / framework thực tế của dự án.
Chỉ dùng ví dụ tối giản hoặc generic để minh họa coding pattern.
Không dùng endpoint/entity/DTO/schema/flow cụ thể của một feature; các chi tiết đó thuộc design.md của feature spec.
-->

### Service / Business Logic

```typescript
// [Thêm ví dụ service / use case chuẩn của project]
```

### UI Component / Screen

```typescript
// [Thêm ví dụ component / screen chuẩn của project]
```

### Data Fetching / API Call

```typescript
// [Thêm ví dụ data fetching chuẩn của project]
```

### Schema Validation

```typescript
// [Thêm ví dụ validation chuẩn của project]
```

### Error Handling

```typescript
// [Thêm ví dụ error handling chuẩn của project]
```

---

## 9. Open Questions `[REQUIRED]`

<!--
Ghi các câu hỏi cần người dùng xác nhận trước khi coi tech.md là approved.
Nếu không còn câu hỏi: ghi "Không có."
-->

-
