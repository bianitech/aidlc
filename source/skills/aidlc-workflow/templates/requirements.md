---
name: requirements-{feature-slug}
version: 2.2.0
description: {Tóm tắt 1 câu feature này làm gì — không lặp lại nội dung Section 1 Brief}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
status: draft
reviewer:
reviewed-at:
---

# requirements.md — Feature Requirements

> **Cách dùng file này:**
>
> - **Dev:** Viết Brief (Section 1), sau đó prompt AI generate toàn bộ file.
> - **AI generating this file:** Đọc steering files trước khi viết:
>   - `product.md` Section 2 (Actors) → dùng đúng persona trong User Stories
>   - `product.md` Section 3 (Glossary) → dùng đúng term
>   - `product.md` Section 6 (Global Business Rules) → reference `GBR-XXX`, không duplicate
>   - `structure.md` Section 0 (Project Type) → xác định loại dự án
> - **AI generating this file:** Mỗi User Story là đơn vị tự chứa (self-contained): behavior + rules + AC + UI notes. Không lặp thông tin ở section khác.
> - **AI generating this file — Upstream Source (SRS/Basic Design):** Nếu input là tài liệu **đã approved, ổn định, có ID cố định** (SRS từ skill `aidlc-srs`, Basic Design, hoặc tương đương — không phải ticket/note nháp) → dùng cơ chế **reference, không rewrite**: `{SRC}:{ID} (ref): [tóm tắt 1 dòng]`. Nếu input là brief/ticket/note thông thường (chưa qua review, có thể đổi/xóa) → viết đầy đủ như bình thường, không dùng reference.
>   - **Matrix/bảng** (Traceability Matrix): ID-only được phép — bảng dùng để tra cứu, không cần tự chứa nghĩa.
>   - **Narrative** (Rules trong User Story, Validation, NFR): luôn kèm tóm tắt 1 dòng sau `(ref)` — không để bare ID, tránh bắt dev mở tài liệu gốc mới hiểu được.
>   - Khai báo nguồn upstream và scope slice (phần nào của tài liệu gốc thuộc spec này) ở Section 1 (Brief).
> - **AI generating this file:** Scale theo complexity. Feature nhỏ có thể dùng 1–2 stories, bỏ Data/NFR/Integrations nếu không chạm tới.
> - **AI reading this file (khi execute tasks):** Đây là source of truth cho WHAT và WHY. Mỗi User Story đủ context để implement mà không cần cross-reference nhiều section.
> - **Sections `[REQUIRED]`:** Phải có trước khi tạo `design.md`.
> - **Sections có điều kiện:** Chỉ thêm khi applicable — không để section trống gây noise.
> - Trước khi trình review: xóa placeholder chưa điền, comment template, section không dùng.

---

## 1. Brief `[OPTIONAL — Dev input]`

<!--
Dev viết tay — ngắn gọn, không cần hoàn chỉnh.
AI expand từ section này ra toàn bộ file.
-->

**Mục tiêu:**

**Người dùng liên quan:**

**Mô tả ngắn:**

**Constraints / edge cases đã biết:**

**Upstream source** *(bỏ nếu không có SRS/Basic Design làm input)*

<!--
Chỉ điền khi input là tài liệu đã approved, ổn định, ID cố định (không phải ticket/note nháp).
Từ đây, User Stories/Rules/Validation phía dưới dùng cơ chế reference (ID + tóm tắt 1 dòng),
không rewrite lại nội dung đã có ở tài liệu gốc.
-->

- **Tài liệu:** [SRS / Basic Design] — [đường dẫn file, VD: `docs/srs/{spec-name}/srs.md`]
- **Phạm vi lấy (scope slice):** [spec này implement phần nào của tài liệu gốc — VD: chỉ role Admin, chỉ FR-03/FR-05, không bao gồm mobile]

---

## 2. Scope `[REQUIRED]`

### In-scope

-

### Out-of-scope

<!-- Quan trọng: ghi rõ để agent không implement thêm -->

-

---

## 3. User Stories `[REQUIRED]`

<!--
Mỗi story là đơn vị tự chứa: persona, action, value, rules, AC, UI notes.
AI đọc một story → đủ context để implement story đó.
-->

### US-001: [Tên story]

**As a** [persona từ product.md]
**I want to** [hành động cụ thể]
**So that** [giá trị mang lại]

**Rules:**

<!--
Rule riêng feature dùng BR-XXX. Global rule reference GBR-XXX kèm giải thích áp dụng.
Chỉ ghi business logic/decision rule ở đây (có thể multi-field, có side effect,
cần backend enforce). Field-level input check (format, required, unique...) ghi
ở Section 4 (Validation) — không lặp lại cùng một rule ở cả 2 nơi.
Nếu có Upstream source (Section 1): rule đã tồn tại trong SRS/Basic Design thì
reference — KHÔNG mint BR-XXX mới trùng ý. Format: {SRC}:{ID} (ref): [tóm tắt 1
dòng, không copy nguyên văn Note/Source của tài liệu gốc]. Chỉ mint BR-XXX mới
cho rule thực sự spec-only (không có trong tài liệu gốc).
-->

- BR-001: [mô tả] — `HARD` | `SOFT`
- GBR-XXX (ref): [cách áp dụng trong story này]
- SRS:BR-002 (ref): [tóm tắt 1 dòng — VD "Sai mật khẩu 5 lần → khóa 30 phút"] <!-- chỉ dùng khi có Upstream source -->

**Acceptance Criteria:** <!-- Nếu có Upstream source: chuyển thể 1:1 từ Main Flow/Alternative-Error của FR tương ứng — không đổi logic, chỉ đổi format sang Gherkin. Ghi rõ nguồn ở dòng comment ngay dưới, VD "Derived từ SRS:FR-03". -->

```gherkin
GIVEN [context]
WHEN  [action]
THEN  [outcome]

GIVEN [error context]
WHEN  [action]
THEN  [error handling]
```

**UI/UX notes:** *(bỏ dòng này nếu không có)*

-

---

<!-- Lặp US-XXX cho mỗi story -->

---

## 4. Data Requirements `[REQUIRED nếu feature thay đổi data model]`

<!--
Mô tả data ở business level — schema chi tiết thuộc design.md.
Bỏ toàn bộ section này nếu feature không đọc/ghi/thay đổi data.
-->

### Entities

| Entity | Mới / Existing | Thay đổi gì |
| ------ | -------------- | ------------ |
|        |                |              |

### Validation

<!--
Chỉ field-level input check (format, required, min/max, unique...).
Business logic/decision rule (multi-field, side effect) đã ghi ở Rules
trong User Story tương ứng — không lặp lại ở đây.
Nếu có Upstream source (Section 1): validation đã có trong SRS (VAL-XX/ERR-XXX)
thì reference thay vì rewrite — cột Rule ghi "{SRC}:VAL-XX (ref): [tóm tắt 1
dòng]" thay vì lặp lại chi tiết Trigger/Condition đầy đủ.
-->

| Field | Rule | Error message |
| ----- | ---- | ------------- |
|       |      |               |

### Lifecycle *(bỏ nếu không relevant)*

- Tạo khi:
- Archive / xóa khi:

---

## 5. External Integrations `[OPTIONAL]`

<!--
Bỏ section này nếu feature không gọi/nhận từ external system.
-->

| System | Mục đích | Chiều gọi | Refs |
| ------ | -------- | ---------- | ---- |
|        |          |            |      |

---

## 6. Non-Functional Requirements `[OPTIONAL]`

<!--
Chỉ NFR đặc thù của feature. NFR chung đã có trong tech.md.
Bỏ section nếu không có NFR đặc biệt.
Cột Refs: ghi rõ NFR áp dụng cho US-XXX nào — tránh AI áp dụng tràn lan
toàn feature khi design.md thiết kế performance/caching/security.
-->

| Loại | Yêu cầu | Cách measure | Refs |
| ---- | -------- | ------------ | ---- |
|      |          |              |      |

---

## 7. Traceability Matrix `[REQUIRED]`

<!--
Bảng tổng hợp cho AI verify coverage và cho design.md/tasks.md reference.
User skim nhanh để thấy bức tranh toàn cảnh.
Cột Upstream Ref: chỉ điền khi có Upstream source (Section 1) — ID-only được
phép ở đây (bảng dùng để tra cứu, không cần tự chứa nghĩa như phần narrative).
Bỏ cột này nếu feature không có Upstream source.
-->

| US     | Rules áp dụng    | Data entities | Integrations | NFR | Upstream Ref |
| ------ | ---------------- | ------------- | ------------ | --- | ------------ |
| US-001 | BR-001, GBR-XXX  |               |              |     | SRS:FR-03    |

---

## 8. Open Questions `[REQUIRED]`

<!--
Câu hỏi cần người dùng xác nhận trước khi approve.
Nếu không còn: ghi "Không có."
-->

-
