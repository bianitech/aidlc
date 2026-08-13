---
name: tasks-{feature-slug}
version: 1.0.0
description: {Tóm tắt 1 câu phạm vi implementation plan — không lặp lại nội dung Overview}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# tasks.md — Implementation Plan

> **Cách dùng file này:**
> 
> - **Input:** `requirements.md` (đã approved) + `design.md` (đã approved).
> - **AI generating this file:** Đọc kỹ cả `requirements.md`, `design.md`, và steering trước. Mỗi task phải trace về `Requirement N`, `GBR-XXX`, hoặc ID upstream mà requirement reference (VD: `SRS:FR-03`). Không tự thêm task ngoài scope.
> - **AI generating this file:** Chỉ tạo task group có bằng chứng từ design.md/tasks cần làm. Feature nhỏ nên có checklist ngắn; không tạo Database/API/Tests/Migration nếu design không yêu cầu.
> - **AI executing tasks:** Làm từng subtask theo thứ tự. Sau mỗi subtask, tự verify theo tiêu chí đã ghi. Không skip. Không tự sáng tạo implementation khác trừ khi spec không feasible — phải ghi chú rõ.
> - **AI executing tasks:** Nếu task/design cần phá steering về naming/stack/folder/security/coding standards, dừng lại và hỏi người dùng trước.
> - **Dev reviewing:** Dùng checkboxes để track tiến độ thực tế. Verify checkpoint trước khi chuyển sang task tiếp theo.

---

## Meta

```
Feature name:   [Phải match requirements.md và design.md]
Requirements:   [Path đến requirements.md]
Design:         [Path đến design.md]
Created:        [YYYY-MM-DD]
Status:         [ ] Draft  [ ] In Progress  [ ] Done
Estimated:      [X tasks / Y subtasks]
```

---

## Overview

<!--
Tóm tắt implementation plan trong 3–5 câu.
Ghi rõ: thứ tự ưu tiên, dependency giữa các task, rủi ro chính.
Agent đọc section này trước để hiểu toàn cảnh trước khi bắt đầu.
-->

**Thứ tự thực hiện:** <!-- e.g. Data layer → Business logic → API → Tests -->

**Dependencies:** <!-- Task nào phải xong trước task nào -->

**Rủi ro / chú ý:** <!-- Điều gì có thể sai, cần cẩn thận ở đâu -->

---

## Task List

<!--
HƯỚNG DẪN PHÂN TASK:
- Mỗi Task (1, 2, 3...) là một nhóm công việc liên quan (e.g. "Database", "Service Layer", "API")
- Mỗi Subtask (1.1, 1.2...) là một unit of work cụ thể, có thể verify độc lập
- Mỗi subtask chỉ làm 1 việc duy nhất — nếu mô tả cần chữ "và" nhiều lần, hãy tách ra
- Thứ tự subtask = thứ tự thực hiện — dependency phải được sắp xếp đúng
- Chỉ giữ task group áp dụng với design.md. Xóa toàn bộ nhóm Database/API/Auth/Tests/Integration nếu feature không cần.

TEMPLATE MỖI SUBTASK:
- [ ] X.Y — [Tên ngắn gọn]
  - **File:** `path/to/file.ts` [New / Modified]
  - **What:** [Làm gì cụ thể — đủ để implement không cần hỏi thêm]
  - **Refs:** Requirement N, GBR-XXX
  - **Verify:** [Làm sao biết subtask này đã done đúng]

PHÂN VAI 3 TẦNG VERIFY (không lặp nội dung giữa các tầng):
- **Verify** (mỗi subtask): 1 file/unit cụ thể chạy đúng — vd "hàm X trả về đúng type".
- **Checkpoint** (mỗi Task group): code của cả nhóm đã viết xong và chạy được cục bộ —
  vd "build/start không lỗi", "gọi thử API thấy đúng response shape". KHÔNG lặp lại
  câu Verify của từng subtask.
- **Final Verification Checklist** (cuối file): hành vi của TOÀN BỘ feature đúng theo
  requirements khi các phần đã ghép lại — dựa trên acceptance criteria, không dựa trên
  "đã implement" (đó là việc của Checkpoint).

─── GỢI Ý THỨ TỰ TASK THEO LOẠI DỰ ÁN ────────────────────────────────────────

Backend API (Layered):
  Task 1: Database / Migration
  Task 2: Repository / Data Access
  Task 3: DTOs / Validation
  Task 4: Service / Business Logic
  Task 5: Controller / API Layer
  Task 6: Module Wiring / DI Registration
  Task 7: Tests [OPTIONAL]
  Task 8: Integration / External Services [OPTIONAL]

Frontend SPA (Feature-based):
  Task 1: Types / Interfaces  ← dùng term từ product.md Glossary
  Task 2: API Layer           ← API call functions
  Task 3: State / Store       ← Redux slice / Zustand / hook
  Task 4: Components          ← UI components của feature
  Task 5: Page / Route        ← kết nối vào router, export index.ts
  Task 6: Tests [OPTIONAL]

SSR Web App (Next.js / Nuxt):
  Task 1: Types / Interfaces
  Task 2: Server-side Logic   ← server/services/
  Task 3: Server Components   ← data fetching
  Task 4: Client Components   ← interactivity
  Task 5: Page / Route        ← app/[route]/page.tsx
  Task 6: API Route / Server Action [OPTIONAL]
  Task 7: Tests [OPTIONAL]

Mobile App — Flutter (Clean Architecture):
  Task 1: Domain Layer        ← Entity, Repository interface, UseCase
  Task 2: Data Layer          ← Model, DataSource, Repository impl
  Task 3: Presentation        ← BLoC/ViewModel, Widgets, Page
  Task 4: DI / Routes         ← register get_it, add routes
  Task 5: Tests [OPTIONAL]

Mobile App — Native (Swift / Kotlin / Java / Objective-C):
  Task 1: Model / Entity
  Task 2: Repository / DataSource
  Task 3: ViewModel / Presenter
  Task 4: View / Screen       ← ViewController / Fragment / Activity
  Task 5: DI / Navigation     ← register DI, add navigation
  Task 6: Tests [OPTIONAL]

Xóa comment này sau khi chọn thứ tự phù hợp với project type.
────────────────────────────────────────────────────────────────────────────────
-->

---

### Task 1: [Tên nhóm — e.g. Database / Schema]

<!--
Refs: Requirement N
Thường là task đầu tiên vì các task khác depend vào data layer.
-->

- [ ] 1.1 — [Tên subtask]
  
  - **File:** `[path/to/file]` [New]
  - **What:** [Mô tả cụ thể — e.g. "Tạo migration file, define table X với các columns theo Section 2 của design.md"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "Migration chạy không lỗi, table tồn tại với đúng columns và indexes"]

- [ ] 1.2 — [Tên subtask]
  
  - **File:** `[path/to/file]` [New / Modified]
  - **What:** [Mô tả]
  - **Refs:** Requirement N
  - **Verify:** [Tiêu chí verify]

<!-- Thêm subtask nếu cần -->

**✓ Checkpoint 1:** <!-- Ghi điều kiện để coi Task 1 là DONE trước khi qua Task 2 -->

- [ ] [Điều kiện 1 — e.g. Migration apply thành công trên môi trường local]
- [ ] [Điều kiện 2]

---

### Task 2: [Tên nhóm — e.g. Repository / Data Access Layer]

<!--
Refs: Requirement N
Depends on: Task 1
-->

- [ ] 2.1 — [Tên subtask]
  
  - **File:** `[path/to/repository.ts]` [New]
  - **What:** [e.g. "Implement XxxRepository với các methods: findById, findMany, create, update theo interface trong design.md Section 5"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "Có thể gọi từng method và nhận đúng kiểu trả về"]

- [ ] 2.2 — [Tên subtask]
  
  - **File:** `[path/to/file]` [Modified]
  - **What:** [Mô tả]
  - **Refs:** Requirement N
  - **Verify:** [Tiêu chí verify]

**✓ Checkpoint 2:**

- [ ] [Điều kiện 1]
- [ ] [Điều kiện 2]

---

### Task 3: [Tên nhóm — e.g. DTOs / Validation]

<!--
Refs: Requirement N
Depends on: Task 1
-->

- [ ] 3.1 — [Tên subtask]
  
  - **File:** `[path/to/dto.ts]` [New]
  - **What:** [e.g. "Tạo CreateXxxDto với validation decorators theo Data Validation trong design.md Section 2"]
  - **Refs:** Requirement N, GBR-XXX
  - **Verify:** [e.g. "DTO reject input thiếu required field với đúng error code"]

- [ ] 3.2 — [Tên subtask]
  
  - **File:** `[path/to/response.dto.ts]` [New]
  - **What:** [Mô tả]
  - **Refs:** Requirement N
  - **Verify:** [Tiêu chí verify]

**✓ Checkpoint 3:**

- [ ] [Điều kiện 1]
- [ ] [Điều kiện 2]

---

### Task 4: [Tên nhóm — e.g. Service / Business Logic]

<!--
Refs: Requirement N, GBR-XXX
Depends on: Task 2, Task 3
Đây thường là task phức tạp nhất — implement đúng các flow trong design.md Section 4.
-->

- [ ] 4.1 — [Tên subtask]
  
  - **File:** `[path/to/service.ts]` [New]
  - **What:** [e.g. "Implement method createXxx() theo Flow trong design.md Section 4: validate input → check acceptance criteria của Requirement 1 và GBR-001 → persist → return response"]
  - **Refs:** Requirement 1, GBR-001
  - **Verify:** [e.g. "Happy path tạo thành công; vi phạm criteria của Requirement 1 / GBR-001 throw đúng error code"]

- [ ] 4.2 — [Tên subtask — e.g. implement flow thứ 2]
  
  - **File:** `[path/to/service.ts]` [Modified]
  - **What:** [Mô tả]
  - **Refs:** Requirement N, GBR-XXX
  - **Verify:** [Tiêu chí verify]

- [ ] 4.3 — [Error handling]
  
  - **File:** `[path/to/service.ts]` [Modified]
  - **What:** [e.g. "Đảm bảo tất cả error cases trong design.md Section 6 được throw đúng error code và HTTP status"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "Mỗi error case trong bảng Section 6 được handle — không có case nào throw generic 500"]

**✓ Checkpoint 4:** <!-- Code đã viết xong — kiểm tra hành vi rule/exception thật ở Final Verification -->

- [ ] [Điều kiện 1 — e.g. Tất cả flow trong design.md Section 4 đã có code implement, không còn TODO]
- [ ] [Điều kiện 2 — e.g. Mỗi exception path đã throw đúng ErrorCode tham chiếu Section 6]

---

### Task 5: [Tên nhóm — e.g. Controller / API Layer]

<!--
Refs: Requirement N
Depends on: Task 3, Task 4
-->

- [ ] 5.1 — [Tên subtask — e.g. implement endpoint 1]
  
  - **File:** `[path/to/controller.ts]` [New]
  - **What:** [e.g. "Implement POST /xxx theo spec design.md Section 3: bind DTO, gọi service, trả về đúng HTTP status 201 và response shape"]
  - **Refs:** Requirement 1, Requirement 2
  - **Verify:** [e.g. "curl POST /xxx với body hợp lệ trả về 201 + object; body thiếu field trả về 400 VALIDATION_ERROR"]

- [ ] 5.2 — [Tên subtask — e.g. implement endpoint 2]
  
  - **File:** `[path/to/controller.ts]` [Modified]
  - **What:** [Mô tả]
  - **Refs:** Requirement N
  - **Verify:** [Tiêu chí verify]

- [ ] 5.3 — [Auth / Guard]
  
  - **File:** `[path/to/controller.ts hoặc guard]` [New / Modified]
  - **What:** [e.g. "Apply authentication guard, kiểm tra role theo design.md Section 7"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "Request không có token trả về 401; sai role trả về 403"]

**✓ Checkpoint 5:** <!-- Code đã viết xong, chạy cục bộ được — hành vi đúng theo requirements kiểm tra ở Final Verification -->

- [ ] [Điều kiện 1 — e.g. Tất cả endpoints trong design.md Section 3 đã có route, build không lỗi]
- [ ] [Điều kiện 2 — e.g. Guard/middleware đã wire vào đúng endpoint theo design.md Section 7]

---

### Task 6: [Tên nhóm — e.g. Module Wiring / DI Registration]

<!--
Refs: (không cần US/BR/GBR cụ thể — task kỹ thuật thuần, không trace requirement)
Depends on: Tất cả tasks trước
-->

- [ ] 6.1 — [Register providers vào module]
  
  - **File:** `[path/to/module.ts]` [Modified]
  - **What:** [e.g. "Import và register Controller, Service, Repository vào XxxModule. Thêm import dependencies (TypeOrmModule, v.v.)"]
  - **Refs:** design.md Section 5
  - **Verify:** [e.g. "App khởi động không lỗi dependency injection"]

- [ ] 6.2 — [Export nếu cần]
  
  - **File:** `[path/to/module.ts]` [Modified]
  - **What:** [e.g. "Export Service nếu module khác cần dùng"]
  - **Refs:** design.md Section 5
  - **Verify:** [Module khác có thể inject service này]

**✓ Checkpoint 6:**

- [ ] App build thành công, không lỗi
- [ ] App start không lỗi runtime

---

### Task 7: [Tên nhóm — e.g. Tests] `[OPTIONAL]`

<!--
Bỏ task này nếu project không yêu cầu viết test.
Depends on: Tất cả tasks trước
-->

- [ ] 7.1 — [Unit tests cho Service]
  
  - **File:** `[path/to/service.spec.ts]` [New]
  - **What:** [e.g. "Viết unit tests theo test cases trong design.md Section 9: happy path, error cases, edge cases"]
  - **Refs:** Requirement N, GBR-XXX
  - **Verify:** [e.g. "Tất cả test cases trong design.md Section 9 đều pass"]

- [ ] 7.2 — [E2E / Integration tests]
  
  - **File:** `[path/to/xxx.e2e-spec.ts]` [New]
  - **What:** [e.g. "Viết E2E tests cho tất cả endpoints theo bảng trong design.md Section 9"]
  - **Refs:** Requirement N
  - **Verify:** [e.g. "npm run test:e2e pass 100%"]

**✓ Checkpoint 7:**

- [ ] [e.g. Unit test coverage > X%]
- [ ] [e.g. E2E tests pass trên môi trường CI]

---

### Task 8: [Tên nhóm — e.g. Integration Points / External Services] `[OPTIONAL]`

<!--
Bỏ task này nếu feature không integrate với external system.
Refs: design.md Section 10
-->

- [ ] 8.1 — [Tên subtask]
  - **File:** `[path/to/file]` [New / Modified]
  - **What:** [Mô tả integration cụ thể]
  - **Refs:** Requirement N
  - **Verify:** [Tiêu chí verify]

**✓ Checkpoint 8:**

- [ ] [Điều kiện 1]

---

## Final Verification Checklist

<!--
Khác với Checkpoint (xác nhận CODE đã viết xong): mục này xác nhận HÀNH VI thật của
feature đúng theo spec khi chạy — thử bằng request/test thật, không phải đọc code.
Copy từng acceptance criterion (EARS) từ requirements.md Section 4 (Requirements) — mỗi requirement một nhóm criterion.
Agent tự check toàn bộ list này sau khi hoàn thành tất cả tasks.
Dev verify lần cuối trước khi merge.
-->

### Functional (từ requirements.md Section 4 — Requirements)

- [ ] [Requirement 1.1] [Acceptance criterion — copy từ requirements.md, thử bằng request/action thật]
- [ ] [Requirement 1.2] [Acceptance criterion]

  <!-- Copy từng acceptance criterion của mỗi requirement -->

### Technical (từ design.md)

- [ ] Mỗi error case trong bảng design.md Section 6 — thử trigger thật, nhận đúng HTTP status + error code
- [ ] Data ownership / role check trong design.md Section 7 — thử với user sai quyền, nhận đúng 401/403
- [ ] Không có raw SQL — dùng ORM parameterized queries
- [ ] Sensitive fields không bị log (theo design.md Section 7)

### Edge Cases & Error Handling

- [ ] [Edge case 1 — copy từ criterion dạng `IF ... THEN ...` trong requirements.md Section 4]
- [ ] [Edge case 2]

  <!-- Copy từ criterion `IF ... THEN ...` của mỗi requirement -->

### Non-Functional

- [ ] [NFR 1 từ requirements.md Section 6]
- [ ] [NFR 2]

  <!-- Copy từ requirements.md Section 6 — Non-Functional Requirements -->

---

## Notes / Deviations

<!--
Agent ghi vào đây nếu:
- Gặp vấn đề khi implement — spec không feasible, conflict với existing code
- Gặp conflict với steering — KHÔNG tự phá steering, chờ confirm
- Phải implement khác so với design.md — ghi rõ lý do
- Phát hiện scope creep — ghi lại và KHÔNG implement, chờ confirm
- Câu hỏi cần clarify với dev trước khi tiếp tục

Format:
[YYYY-MM-DD] [TASK-X.Y] [DEVIATION / ISSUE / QUESTION]: [Mô tả]
-->

| Ngày | Task | Loại                         | Mô tả |
| ---- | ---- | ---------------------------- | ----- |
|      |      | DEVIATION / ISSUE / QUESTION |       |
