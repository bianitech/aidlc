---
version: 1.0.0
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# requirements.md — Feature Requirements

> **Cách dùng file này:**
> 
> - **Dev:** Viết brief ngắn (Section 1), sau đó prompt AI generate toàn bộ file từ brief đó.
> - **AI generating this file:** Đọc steering files trước khi viết bất cứ thứ gì:
>   - `product.md` Section 2 (Actors) → dùng đúng persona trong User Stories
>   - `product.md` Section 3 (Glossary) → dùng đúng term trong mọi mô tả, entity, field name
>   - `product.md` Section 6 (Global Business Rules) → reference `GBR-XXX`, không duplicate, không contradict
>   - `structure.md` Section 0 (Project Type) → xác định loại dự án để điền đúng Interface Requirements
> - **AI generating this file:** Điền đầy đủ tất cả sections `[REQUIRED]`. Dùng Acceptance Criteria dạng `GIVEN/WHEN/THEN`. Mọi business rule feature-specific phải có ID `BR-XXX`; global rule từ steering chỉ được reference bằng `GBR-XXX`.
> - **AI generating this file:** Scale theo complexity. Feature nhỏ có thể dùng ít stories/rules và bỏ sections optional; không tạo data/API/NFR nếu feature không chạm tới.
> - **AI reading this file (khi execute tasks):** Đây là source of truth cho WHAT và WHY. Khi có ambiguity trong tasks.md, quay lại file này.
> - **Sections `[REQUIRED]`:** Phải có trước khi tạo `design.md`.
> - **Sections `[OPTIONAL]`:** Bỏ qua nếu không applicable — đừng để trống gây noise.

---

## Meta `[OPTIONAL]`

```
Feature name:   [Tên feature ngắn gọn]
Feature ID:     [FEAT-XXX]
Created:        [YYYY-MM-DD]
Status:         [ ] Draft  [ ] Reviewed  [ ] Approved
Refs:           [Link ticket / Notion / Jira nếu có]
```

---

## 1. Brief (Dev input) `[OPTIONAL]`

<!--
ĐÂY LÀ PHẦN DEV VIẾT TAY — ngắn gọn, không cần hoàn chỉnh.
AI sẽ expand từ section này ra toàn bộ file.

Viết dạng bullet hoặc prose tự nhiên. Ghi:
- User muốn làm gì?
- Vấn đề đang giải quyết là gì?
- Có constraint hoặc edge case nào dev đã biết không?
-->

**Mục tiêu:**

**Người dùng liên quan:**

**Mô tả ngắn:**

**Constraints / edge cases dev đã biết:**

---

## 2. Scope `[REQUIRED]`

<!--
In-scope / Out-of-scope phải rõ ràng để agent không tự thêm feature.
Out-of-scope đặc biệt quan trọng — ghi những gì "trông có vẻ liên quan nhưng KHÔNG làm".
-->

### In-scope

- 
- 

### Out-of-scope

<!-- Quan trọng: Ghi rõ để agent không implement thêm -->

- 
- 

---

## 3. User Stories `[REQUIRED]`

<!--
Format: As a [persona], I want to [action], so that [value].
Mỗi story có ID để tasks.md reference.
Acceptance Criteria dùng GIVEN/WHEN/THEN — agent dùng để verify sau khi implement.
-->

---

### US-001: [Tên story]

**As a** [persona từ product.md]
**I want to** [hành động cụ thể]
**So that** [giá trị mang lại]

**Acceptance Criteria:**

```gherkin
GIVEN [trạng thái ban đầu]
WHEN  [hành động xảy ra]
THEN  [kết quả mong đợi]

GIVEN [trạng thái ban đầu khác]
WHEN  [hành động]
THEN  [kết quả khác / error case]
```

---

<!-- Lặp lại block US-XXX cho mỗi user story -->

---

## 4. Functional Requirements `[REQUIRED]`

<!--
Danh sách chức năng cụ thể agent phải implement.
Mỗi FR có ID để traceability với tasks.md.
Format: FR-XXX | Mô tả | Input → Output | Business rules áp dụng
-->

| FR ID  | Mô tả | Input | Output | Business Rules |
| ------ | ----- | ----- | ------ | -------------- |
| FR-001 |       |       |        | BR-XXX, GBR-XXX |
| FR-002 |       |       |        |                |

---

## 5. Business Rules `[REQUIRED]`

<!--
Rule riêng của feature dùng ID `BR-XXX`.
Global rule từ product.md dùng ID `GBR-XXX` và chỉ được reference ở bảng Global Rule References, không copy lại nội dung rule.
Phân loại HARD (không được vi phạm) vs SOFT (cảnh báo, có thể override).
Agent dùng section này khi implement validation và decision logic.
-->

### Feature-specific Rules

| Rule ID | Mô tả | Loại        | Áp dụng cho |
| ------- | ----- | ----------- | ----------- |
| BR-001  |       | HARD / SOFT |             |
| BR-002  |       | HARD / SOFT |             |

### Global Rule References

| GBR ID | Áp dụng thế nào trong feature này | Refs |
| ------ | --------------------------------- | ---- |
| GBR-001 |                                   | FR-XXX |

---

## 6. Data Requirements `[REQUIRED]`

<!--
Mô tả data ở business level — không phải DB schema (schema thuộc design.md).
Agent dùng section này để hiểu data semantics trước khi thiết kế schema.
Nếu feature không đọc/ghi/thay đổi data model, ghi "Không thay đổi data requirements." và bỏ các subsection không áp dụng.
-->

### Entities liên quan

<!-- Liệt kê entity từ product.md có liên quan, hoặc entity mới nếu feature tạo mới -->

| Entity | Mới / Existing | Thay đổi gì |
| ------ | -------------- | ----------- |
|        |                |             |

### Data Validation Rules

<!-- Business-level validation — không phải kỹ thuật -->

| Field | Rule | Error message hiển thị cho user |
| ----- | ---- | ------------------------------- |
|       |      |                                 |

### Data Lifecycle

<!-- Nếu feature tạo/xóa/archive data — ghi rõ lifecycle -->

- Tạo khi: 
- Expire / archive khi: 
- Xóa cứng khi: 

---

## 7. Interface Requirements `[OPTIONAL]`

<!--
Bỏ section này nếu feature không có UI mới hoặc không integrate với external system.
-->

### UI Requirements

<!-- Mô tả behavior-level, không phải visual design -->

- 
- 

### External API / Integrations

| System | Mục đích | Chiều gọi |
| ------ | -------- | --------- |
|        |          |           |

---

## 8. Non-Functional Requirements `[OPTIONAL]`

<!--
Chỉ ghi NFR đặc thù của feature này.
NFR chung của project đã có trong tech.md và product.md.
Bỏ section này nếu feature không có NFR đặc biệt.
-->

| NFR         | Yêu cầu | Cách measure |
| ----------- | ------- | ------------ |
| Performance |         |              |
| Security    |         |              |

---

## 9. Acceptance Criteria Summary `[REQUIRED]`

<!--
Copy/tóm tắt tất cả acceptance criteria từ User Stories để tasks.md dùng làm Final Verification Checklist.
Mỗi item phải trace về US-XXX và có thể verify được.
-->

| Story | Acceptance criterion | Verify |
| ----- | -------------------- | ------ |
| US-001 |                      |        |

---

## 10. Open Questions `[REQUIRED]`

<!--
Ghi các câu hỏi cần người dùng xác nhận trước khi coi requirements.md là approved.
Nếu không còn câu hỏi: ghi "Không có."
-->

-
