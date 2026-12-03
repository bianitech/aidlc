---
name: design-{spec}-{detail}
version: 1.0.0
description: {Tóm tắt 1 câu approach kỹ thuật của feature — không lặp lại nội dung Section 1 Design Overview}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# design.md — Feature Detail Design

> **Cách dùng file này:**
> 
> - **Input:** `requirements.md` (đã approved) + phần base-on trong scope slice của `requirements.md` (nếu có) + steering (`overview.md` + `product.md` của `{project}`, cùng các file `product.md` Section 0 (Bản đồ steering) chỉ tới khi khớp).
> - **AI generating this file:** Đọc theo thứ tự sau trước khi viết:
>   1. `requirements.md` — hiểu WHAT cần build. Có base-on → đọc thêm phần base-on trong scope slice (`requirements.md` chỉ ghi phần bổ sung/khác; requirement `Khác` thắng base-on)
>   2. Entity map trong `details/` (nếu `product.md` Section 0 có liệt kê) — đối chiếu tên entity, lifecycle state, relationship trước khi thiết kế schema; attribute chi tiết lấy từ requirements/design của feature
>   3. `product.md` Section 5 (Global Business Rules) — enforce đúng `GBR-XXX` được requirements reference
>   4. `structure.md` Section 6 (File Placement Rules) — đặt file đúng vị trí theo project type
>   5. `tech.md` Section 1 (Tech Stack) — dùng đúng DB, ORM, framework khi viết schema và API
> - **AI generating this file:** Mọi design decision phải trace về `Requirement N`, `GBR-XXX`, hoặc ID base-on trong scope slice (VD: `SRS:FR-03`). Không thêm scope không có trong requirements.
> - **AI generating this file:** Nếu design cần phá steering về naming/stack/folder/security/coding standards, dừng lại và hỏi người dùng trước.
> - **AI generating this file:** Scale theo complexity. Feature nhỏ dùng design tối giản; chỉ giữ sections có bằng chứng từ requirements hoặc steering.
> - **AI generating this file:** Dùng PHẢI (bắt buộc implement) vs NÊN (recommended) rõ ràng khi mô tả behavior. Khi liên quan persistence: ghi thứ tự migration và cách rollback.
> - **AI reading this file (khi execute tasks):** Đây là source of truth cho HOW. Implement đúng theo spec — không tự sáng tạo solution khác trừ khi spec không feasible, và phải note lại.
> - **Sections `[REQUIRED]`:** Phải điền đầy đủ trước khi trình người dùng review. Agent không bắt đầu tạo `tasks.md` cho đến khi `design.md` có `Status: Approved` hoặc người dùng xác nhận rõ trong chat.
> - **Sections `[OPTIONAL]`:** Bỏ nếu không applicable.

---

## Meta `[OPTIONAL]`

```
Feature name:   [Phải match requirements.md]
Requirements:   [Link / path đến requirements.md]
Created:        [YYYY-MM-DD]
Status:         [ ] Draft  [ ] Reviewed  [ ] Approved
```

---

## 1. Design Overview `[REQUIRED]`

<!--
Mô tả ngắn approach kỹ thuật tổng thể.
Agent đọc section này đầu tiên để hiểu "big picture" trước khi đọc detail.
Phải trả lời: implement cái gì, theo pattern nào, tại sao chọn approach này.
-->

**Approach:** <!-- 3–5 câu mô tả giải pháp kỹ thuật tổng thể, kể tên module/layer chính sẽ động tới -->

<!-- Danh sách file cụ thể (mới/sửa) chỉ liệt kê ở Section 5 — không lặp lại ở đây. -->

**Decisions & trade-offs:**

<!--
Ghi lại các quyết định design quan trọng và lý do — agent không được tự thay đổi những quyết định này.
Chỉ dùng format 4 mục (Bối cảnh/Phương án/Quyết định/Lý do) dưới đây cho quyết định
thiết kế QUAN TRỌNG có ≥ 2 phương án thực sự được cân nhắc. Quyết định hiển nhiên
(không có phương án khác đáng kể để so sánh) vẫn ghi 1 dòng dạng
"- **Quyết định:** [nội dung] — **Lý do:** [nội dung]" như trước, không cần đủ 4 mục.
-->

**Decision: [Tên ngắn quyết định]**

- **Bối cảnh (Context):** [Vấn đề/constraint cần quyết định, tại sao cần quyết định này]
- **Phương án đã xét (Options):**
  1. [Phương án 1]
  2. [Phương án 2]
- **Quyết định (Decision):** [Phương án được chọn]
- **Lý do (Rationale):** [Vì sao chọn phương án này, vì sao loại các phương án khác]

<!-- Lặp lại block trên cho mỗi quyết định quan trọng khác. -->

---

## 2. Data Design `[REQUIRED nếu feature có Database]`

<!--
Schema cụ thể — agent implement theo đúng spec này.
Trước khi viết schema: đối chiếu với entity map trong steering `details/` (nếu có) — dùng đúng tên entity, lifecycle state và relationship; attribute chi tiết thuộc requirements/design của feature.
Đặt tên file migration theo convention trong structure.md Section 6 (File Placement Rules).
-->

### Database Changes

#### New Tables

```sql
-- [table_name]
-- Refs: Requirement N, GBR-XXX
CREATE TABLE [table_name] (
  id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  -- [column]  [type]  [constraints]  -- [mô tả]
  created_at  TIMESTAMP NOT NULL DEFAULT NOW(),
  updated_at  TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_[table]_[column] ON [table_name]([column]);
```

#### Modified Tables

```sql
-- Thêm/sửa columns vào existing table
-- Refs: Requirement N
ALTER TABLE [table_name]
  ADD COLUMN [column] [type] [constraints];
```

#### Migration File

```
Location:  src/database/migrations/[timestamp]_[description].ts
Rollback:  [Mô tả cách rollback nếu migration fail]
```

### Data Validation (Technical)

<!--
Technical-level validation — implement trong DTO/schema.
Business-level validation đã có trong acceptance criteria của requirements.md Section 4 (Requirements) hoặc trong base-on.
-->

| Field | Schema rule | Error code | HTTP status |
| ----- | ----------- | ---------- | ----------- |
|       |             |            |             |

---

## 3. API Design `[REQUIRED nếu feature có API]`

<!--
Spec đầy đủ để agent implement không cần đoán.
Dùng đúng naming convention từ structure.md Section 6.
-->

### Endpoints

---

#### `[METHOD] /[resource]`

**Refs:** Requirement N  
**Auth:** [Required / Public / Role-based: admin]  
**Description:** [Mô tả ngắn]

**Request:**

```typescript
// Headers
Authorization: Bearer <token>    // nếu required
Content-Type: application/json

// Params (nếu có)
:id  string  UUID

// Query (nếu có)
page?     number   default: 1
pageSize? number   default: 20, max: 100

// Body (nếu có)
{
  field:    type    // [required/optional] — mô tả
}
```

**Response:**

```typescript
// 200 OK / 201 Created
{
  "success": true,
  "data": {
    // fields trả về
  }
}

// 400 Bad Request
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "...",
    "details": [{ "field": "...", "message": "..." }]
  }
}
```

**Error Cases:** <!-- Chỉ liệt kê Error Code — chi tiết HTTP status/nguyên nhân xem Section 6 (Error Handling) -->

- `[ERROR_CODE]` <!-- thêm mỗi dòng 1 error code áp dụng cho endpoint này -->

<!-- Nếu endpoint có error case đặc thù chưa có trong Section 6, thêm case đó vào bảng Section 6, không tạo bảng riêng ở đây. -->

---

<!-- Lặp lại block trên cho mỗi endpoint -->

---

## 4. Business Logic `[REQUIRED]`

<!--
Đây là section quan trọng nhất cho agent.
Mô tả đủ chi tiết để agent implement đúng — không quá abstract.
Dùng pseudo-code hoặc step-by-step flow, không phải prose.
-->

### Flow: [Tên flow chính]

**Refs:** Requirement N <!-- liệt kê thêm requirement khác nếu flow phục vụ nhiều requirement -->

```
INPUT: [params]

STEP 1: [Validate input]
  - Check [criterion của Requirement N / GBR-XXX] → nếu fail: throw [ErrorCode]
  - Check [criterion của Requirement N / GBR-XXX] → nếu fail: throw [ErrorCode]

STEP 2: [Business logic chính]
  - IF [condition] THEN [action]
  - ELSE [action]

STEP 3: [Persist data]
  - [DB operation]
  - [Side effects: emit event, send notification, v.v.]

STEP 4: [Return]
  - Map sang ResponseDto
  - Return

EXCEPTION PATHS: <!-- Chỉ liệt kê Error Code — chi tiết HTTP status/nguyên nhân xem Section 6 -->
  - [Condition] → [ErrorCode]
  - [Condition] → [ErrorCode]
```

---

<!-- Thêm flow khác nếu có -->

### Decision Logic

<!--
Các quyết định có nhiều nhánh — ghi rõ để agent không tự quyết định.
-->

**[Tên decision]:**

```
IF [condition A]
  → [result A]
ELSE IF [condition B]
  → [result B]
ELSE
  → [default result]
```

---

## 5. Module / Component Design `[REQUIRED]`

<!--
Ghi rõ module/class/component nào cần tạo hoặc sửa, method/prop nào, signature như thế nào.
Agent dùng section này để biết implement ở đâu — không tự sáng tạo structure.
Đặt file theo structure.md (File Placement Rules).

Điền theo loại dự án thực tế, xóa các block không applicable:
  Backend/API  → Service Interface + Repository Interface
  Frontend SPA → Component Tree + Hook/Store Interface
  SSR          → Page/Layout + Server Action/Loader Interface
  Mobile       → Screen/Widget + ViewModel/Store Interface
  Desktop      → View/Panel + Controller/ViewModel Interface
-->

### Files cần tạo / sửa

#### New Files

```
[Liệt kê đường dẫn file mới — theo cấu trúc trong structure.md]

Ví dụ Backend:
  src/modules/[domain]/
  ├── [name].service.ts        ← Mới
  ├── [name].repository.ts     ← Mới
  └── dto/[action]-[name].dto.ts

Ví dụ Frontend:
  src/features/[domain]/
  ├── components/[Name].tsx    ← Mới
  ├── hooks/use[Name].ts       ← Mới
  └── [name].store.ts          ← Mới / Sửa

Ví dụ Mobile:
  src/screens/[Domain]/
  ├── [Name]Screen.tsx         ← Mới
  ├── [Name]ViewModel.ts       ← Mới
  └── components/[Name]Card.tsx
```

#### Modified Files

```
[Liệt kê file hiện có cần sửa và lý do]
[path/to/file]  ← [Mô tả thay đổi: thêm method / thêm prop / sửa logic]
```

---

### Service / Use Case Interface

<!--
Backend: Service class xử lý business logic
Frontend/Mobile: Custom hook, store action, use case, view model method
SSR: Server action, loader function
Điền theo ngôn ngữ thực tế của dự án.
-->

```
// [Name]Service / use[Name] / [Name]ViewModel
// Location: [path theo structure.md]

// Refs: Requirement N
methodName(input):
  - Input:  [mô tả params]
  - Output: [mô tả return value / state change]
  - Side effects: [emit event / update store / navigate / v.v.]

// Refs: Requirement N
anotherMethod(id):
  - Input:  [mô tả]
  - Output: [mô tả]
```

---

### Data Access Interface

<!--
Backend: Repository / DAO pattern
Frontend/Mobile: API client method, local DB query, cache layer
SSR: Data fetching function (getServerSideProps / loader / server component)
Bỏ block này nếu feature không có data access layer riêng.
-->

```
// [Name]Repository / [name]Api / [name]Query
// Location: [path theo structure.md]

findById(id)      → [Entity | null]
findMany(filter)  → [[Entity], totalCount]
create(data)      → [Entity]
update(id, data)  → [Entity]
// Thêm / bỏ methods theo nhu cầu thực tế
```

---

### UI Component Tree

<!--
Chỉ điền cho Frontend / Mobile / Desktop / SSR.
Bỏ block này cho Backend/API thuần.
-->

```
[ParentScreen / PageComponent]
├── [ChildComponent A]          ← Props: [list props chính]
│   └── [GrandchildComponent]  ← Props: [list props chính]
├── [ChildComponent B]          ← Props: [list props chính]
└── [SharedComponent]           ← Reused từ [path]
```

**State & Props:**

| Component | Props (input) | Local state | Emits / Callbacks |
| --------- | ------------- | ----------- | ----------------- |
|           |               |             |                   |

---

## 6. Error Handling `[REQUIRED]`

<!--
SINGLE SOURCE OF TRUTH cho mọi error code của feature này.
Section 3 (API) và Section 4 (Business Logic) chỉ reference Error Code từ bảng
này — không lặp lại HTTP status/nguyên nhân. Nếu phát sinh error case mới khi
viết Section 3/4, thêm case đó vào bảng này trước, sau đó reference ngược lại.
Dùng error format chuẩn của project nếu đã có trong tech.md hoặc codebase; nếu chưa có, dùng format trong Section 3 của file này và ghi rõ trong design.
-->

| Error Code                | HTTP Status | Nguyên nhân                        | Xử lý          |
| ------------------------- | ----------- | ---------------------------------- | -------------- |
| `[ENTITY]_NOT_FOUND`      | 404         | Entity không tồn tại với ID đã cho | Throw AppError |
| `[ENTITY]_ALREADY_EXISTS` | 409         | Duplicate theo unique constraint   | Throw AppError |
| `UNAUTHORIZED`            | 401         | Token missing/invalid              | Guard xử lý    |
| `FORBIDDEN`               | 403         | Đủ auth nhưng không có quyền       | Throw AppError |
| `VALIDATION_ERROR`        | 400         | Input không hợp lệ                 | Pipe xử lý     |
|                           |             |                                    |                |

---

## 7. Security Considerations `[REQUIRED]`

<!--
Ghi rõ để agent không bỏ sót security implementation.
Nếu feature không có security concern đặc biệt, ghi "No additional security requirements beyond tech.md standards."
-->

### Authentication & Authorization

- **Auth required:** Yes / No
- **Roles allowed:** [list roles]
- **Data ownership rule:** [e.g. User chỉ truy cập data của chính mình]

### Input Security

- [ ] All inputs validated bằng DTO schema
- [ ] No raw SQL — dùng ORM parameterized queries
- [ ] File upload validation (nếu có): allowed types, max size
- [ ] Rate limiting required: Yes / No — [limit nếu Yes]

### Sensitive Data

<!-- Có field nào cần encrypt / mask không? -->

- Fields cần encrypt: [list hoặc "None"]
- Fields không được log: [list hoặc "None"]

---

## 8. Performance Considerations `[OPTIONAL]`

<!--
Bỏ section này nếu feature không có performance concern đặc biệt.
Chỉ ghi nếu cần xử lý đặc biệt so với standard.
-->

### Bottlenecks dự kiến

-

### Caching Strategy

```
Cache key:    [pattern]
Cache TTL:    [seconds]
Invalidate:   [khi nào invalidate cache]
```

### Query Optimization

<!-- Các query cần chú ý optimize — index đã có trong Section 2 -->

-

---

## 9. Testing Strategy `[OPTIONAL]`

<!--
Ghi rõ test cases cần viết để agent (hoặc dev) implement đúng.
Unit test là optional theo workflow, nhưng design vẫn phải ghi để dev biết cần test gì.
-->

### Unit Test Cases (cho Service layer)

| Test case           | Input | Expected output  | Refs   |
| ------------------- | ----- | ---------------- | ------ |
| Happy path: [mô tả] |       |                  | Requirement N |
| Error: [condition]  |       | AppError([code]) | Requirement N, GBR-XXX |
| Edge case: [mô tả]  |       |                  |        |

### E2E Test Cases (cho API)

| Endpoint              | Scenario               | Expected HTTP        | Refs   |
| --------------------- | ---------------------- | -------------------- | ------ |
| `POST /[resource]`    | Valid input            | 201 + created object | Requirement N |
| `POST /[resource]`    | Missing required field | 400 VALIDATION_ERROR | Requirement N |
| `GET /[resource]/:id` | Non-existent ID        | 404 NOT_FOUND        |        |
| `GET /[resource]/:id` | Unauthorized           | 401                  |        |

---

## 10. Integration Points `[OPTIONAL]`

<!--
Bỏ section này nếu feature không integrate với external system.
-->

### External Systems

| System | Endpoint | Method | Retry strategy | Timeout |
| ------ | -------- | ------ | -------------- | ------- |
|        |          |        |                |         |

### Events / Queues

<!-- Nếu feature emit hoặc consume events -->

| Event | Direction      | Payload | Trigger |
| ----- | -------------- | ------- | ------- |
|       | Emit / Consume |         |         |

---

## 11. Open Questions `[REQUIRED]`

<!--
Ghi các câu hỏi cần người dùng xác nhận trước khi coi design.md là approved.
Nếu không còn câu hỏi: ghi "Không có."
-->

-
