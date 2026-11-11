---
name: product-{tên project, kebab-case}
version: 1.0.0
description: {Tóm tắt 1 câu sản phẩm/dự án là gì — không lặp lại nội dung Section 1 Product Overview}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# product.md — Domain & Business Knowledge

> **Agent Instructions:**
>
> - Đọc file này **trước tiên**, trước khi viết business logic, đặt tên entity, hoặc implement flow.
> - Đây là **source of truth** cho domain language đã được duyệt. Khi conflict với code/tài liệu hiện hữu → dừng lại, báo mismatch, không tự chọn bên thắng.
> - Gặp thuật ngữ không có trong **Section 3 (Glossary)** → dừng lại và hỏi, không tự suy diễn.
> - Khi đặt tên module, folder, class → dùng đúng term từ **Section 3 (Glossary)**, đối chiếu với `structure.md`.
> - File này mô tả **WHAT** (domain, entities, rules tổng quát) — **HOW** implement từng feature nằm trong spec (`requirements.md` → `design.md` → `tasks.md`). Không tìm step-by-step ở đây.
> - File này thuộc một project (`{steering_dir}/{project}/`). Thuật ngữ và `GBR-XXX` dùng chung nhiều project nằm ở `overview.md` — trỏ tới, không định nghĩa lại.
> - Global business rules trong file này dùng ID `GBR-XXX`. Feature specs diễn đạt rule riêng của feature thành acceptance criteria (EARS) và chỉ reference `GBR-XXX`, không duplicate.
> - `[REQUIRED]` = phải điền đầy đủ. `[OPTIONAL]` = chỉ điền khi applicable.

---

## 1. Product Overview `[REQUIRED]`

<!--
3–5 câu. Mục tiêu: AI hiểu "big picture" — sản phẩm làm gì, cho ai, tại sao tồn tại.
Không ghi feature list, không ghi implementation detail.
-->

**Sản phẩm:** <!-- Tên -->

**Mô tả:** <!-- Sản phẩm làm gì, cho ai, tại sao tồn tại -->

**Problem statement:** <!-- Vấn đề cụ thể đang giải quyết -->

**Triết lý / Giá trị cốt lõi:** <!-- Nguyên tắc thiết kế / giá trị đo được -->

---

## 2. Actors `[REQUIRED]`

<!--
Liệt kê ai tương tác với hệ thống và quyền hạn tổng quát.
Không ghi access control rule chi tiết (thuộc auth spec của từng feature).
-->

| Actor | Mô tả | Quyền hạn tổng quát | Không được làm |
| ----- | ----- | ------------------- | -------------- |
|       |       |                     |                |

---

## 3. Ubiquitous Language & Glossary `[REQUIRED]`

<!--
Đây là section QUAN TRỌNG NHẤT.
AI PHẢI dùng đúng các term này trong: tên biến, class, function, API endpoint, DB column.
- Dùng tiếng Anh cho code identifier, tiếng Việt cho mô tả.
- Khi có nhiều cách gọi → chọn một canonical term, ghi alias bị cấm vào cột cuối.
-->

### Canonical Terms

| Term (EN) | Nghĩa (VI) | Định nghĩa ngắn | Alias bị cấm |
| --------- | ---------- | --------------- | ------------ |
|           |            |                 |              |

### Forbidden Terms

| Từ bị cấm | Dùng thay bằng | Lý do |
| --------- | -------------- | ----- |
|           |                |       |

---

## 4. Domain Scope `[REQUIRED]`

<!--
Xác định ranh giới rõ ràng để AI không tự thêm feature ngoài scope.
Ghi external integrations để AI biết boundary khi gọi/nhận data từ hệ thống khác.
-->

**In-scope** — hệ thống này chịu trách nhiệm:
-

**Out-of-scope** — hệ thống này KHÔNG làm:
-

**External integrations:** *(bỏ nếu không có)*

| Hệ thống | Vai trò | Chiều tương tác |
| -------- | ------- | --------------- |
|          |         |                 |

---

## 5. Entity Map `[REQUIRED]`

<!--
Mục tiêu: AI biết entity nào tồn tại, chúng liên quan nhau thế nào, và state nào là hợp lệ.
Đây là bản đồ domain ở mức CAO — không phải DB schema, không phải design của từng feature.

Chỉ ghi:
✅ Tên entity + mô tả ngắn (1 câu)
✅ State lifecycle nếu entity có trạng thái (draft / active / archived...)
✅ Relationship và cardinality giữa các entity

Không ghi ở đây:
❌ Attribute table chi tiết → thuộc DB schema / feature spec
❌ Transition rule chi tiết (ai được chuyển state nào, điều kiện gì) → thuộc feature spec
❌ Validation rule per attribute → thuộc feature spec
❌ Business rule đặc thù của 1 feature → thuộc Section 6 chỉ khi rule đó span nhiều feature
-->

### Entities

| Entity | Mô tả | States (nếu có) |
| ------ | ----- | --------------- |
|        |       |                 |

### Relationships

<!--
Dùng ký hiệu ERD ngắn gọn hoặc bảng.
-->

| Relationship | Cardinality | Ghi chú |
| ------------ | ----------- | ------- |
|              |             |         |

---

## 6. Global Business Rules `[OPTIONAL]`

<!--
Chỉ ghi ở đây các rule áp dụng XUYÊN SUỐT nhiều feature — rule mà AI cần nhớ ở MỌI context.
Mỗi rule phải có ID ổn định `GBR-XXX`.
Feature specs trong `{specs_dir}/{spec}/details/{detail}/` diễn đạt rule riêng của feature thành acceptance criteria (EARS) và reference `GBR-XXX` khi cần.

Ví dụ đúng: "Mọi entity đều phải có createdBy và updatedBy", "Soft delete áp dụng toàn hệ thống"
Ví dụ sai: "Email phải unique khi đăng ký" (thuộc auth spec), "Order không thể hủy sau khi SHIPPED" (thuộc order spec)

Nếu rule chỉ áp dụng cho 1 feature → ghi trong spec của feature đó, không ghi ở đây.
-->

| ID | Rule | Applies to | Feature specs reference |
| -- | ---- | ---------- | ----------------------- |
| GBR-001 |      |            |                         |

---

## 7. Core Business Flows `[OPTIONAL]`

<!--
Chỉ điền khi flow đó quan trọng ở mức TOÀN DỰ ÁN — AI cần biết nó TỒN TẠI để không tự sáng tạo flow khác.

Điều kiện để ghi ở đây:
✅ Flow span nhiều module (AI cần biết boundary giữa các module)
✅ Flow có precondition đặc biệt mà AI cần nhớ xuyên suốt tất cả các feature

Không ghi ở đây:
❌ Step-by-step của flow → thuộc design.md trong spec của feature đó
❌ Happy path / exception path chi tiết → thuộc design.md trong spec của feature đó
❌ Flow chỉ liên quan đến 1 feature → thuộc spec của feature đó, không phải ở đây

Cột "Spec" trỏ đến file spec nơi detail của flow được mô tả đầy đủ.
-->

| Flow | Actor | Trigger | Kết quả | Spec |
| ---- | ----- | ------- | ------- | ---- |
|      |       |         |         |      |

---

## 8. Open Questions `[REQUIRED]`

<!--
Ghi các câu hỏi cần người dùng xác nhận trước khi coi product.md là approved.
Nếu không còn câu hỏi: ghi "Không có."
-->

-
