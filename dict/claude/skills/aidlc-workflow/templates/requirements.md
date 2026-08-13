---
name: requirements-{feature-slug}
version: 1.0.0
description: {Tóm tắt 1 câu feature này làm gì — không lặp lại nội dung Introduction}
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
> - **Dev:** Viết Introduction (Section 1) vài câu, sau đó prompt AI generate toàn bộ file.
> - **AI generating this file:** Đọc steering files trước khi viết:
>   - `product.md` Section 2 (Actors) → dùng đúng persona trong User Story
>   - `product.md` Section 3 (Glossary) → dùng đúng term; term đã có ở đây thì không định nghĩa lại
>   - `product.md` Section 6 (Global Business Rules) → reference `GBR-XXX`, không duplicate
>   - `structure.md` Section 0 (Project Type) → xác định loại dự án
> - **AI generating this file:** File này chỉ đặc tả **WHAT** và **WHY**. Không viết schema, endpoint contract, component tree, thuật toán — những nội dung đó thuộc `design.md`.
> - **AI generating this file:** Mỗi requirement là đơn vị tự chứa (self-contained): rules (nếu có upstream) + user story + acceptance criteria. Không lặp thông tin ở section khác.
> - **AI generating this file:** Acceptance criteria viết theo **EARS** (bảng pattern ở Section 4), dạng danh sách đánh số — **không bọc trong code block**.
> - **AI generating this file — Upstream Source (SRS/Basic Design):** Nếu input là tài liệu **đã approved, ổn định, có ID cố định** (SRS từ skill `aidlc-srs`, Basic Design, hoặc tương đương — không phải ticket/note nháp) → dùng `**Rules:**` để trỏ tới `BR-XXX` / `FR-XX` / `VAL-XX` / `ERR-XXX` của tài liệu gốc. **Nội dung đã nêu đủ logic và case ở tài liệu gốc thì KHÔNG viết lại vào acceptance criteria** — chỉ reference; criteria khi đó chỉ bổ sung phần tài liệu gốc chưa nói (VD: hành vi UI cụ thể của spec này). Nếu input là brief/ticket/note thông thường (chưa qua review, có thể đổi/xóa) → **bỏ dòng `Rules`**, viết acceptance criteria đầy đủ như bình thường.
> - **AI generating this file:** Scale theo complexity. Feature nhỏ có thể dùng 1–2 requirements, bỏ Glossary/NFR/Integrations nếu không chạm tới.
> - **AI reading this file (khi execute tasks):** Đây là source of truth cho WHAT và WHY. Mỗi requirement đủ context để implement mà không cần cross-reference nhiều section.
> - **Truy vết:** `design.md` / `tasks.md` trỏ về requirement bằng `Requirement N`, hoặc `Requirement N.M` khi cần chỉ đúng một acceptance criterion. Số thứ tự requirement giữ ổn định — thêm requirement mới thì nối tiếp, không đánh số lại.
> - **Sections `[REQUIRED]`:** Phải có trước khi tạo `design.md`.
> - **Sections có điều kiện:** Chỉ thêm khi applicable — không để section trống gây noise.
> - Trước khi trình review: xóa placeholder chưa điền, comment template, section không dùng.

---

## 1. Introduction `[REQUIRED]`

<!--
Đoạn văn xuôi liền mạch (2–10 câu): feature này làm gì (mục tiêu), thuộc layer/phạm vi
nào, và ràng buộc lớn nhất phải tôn trọng. KHÔNG bullet, KHÔNG sub-heading.
Dev có thể viết nháp; AI expand từ đây ra toàn bộ file.

VD: "Bổ sung màn hình quản lý Organization trên frontend SPA, thay header
'Projects' bằng 'Workspaces' dropdown, phân quyền theo memberships model.
Feature thuộc layer frontend — chỉ consume Admin API có sẵn, không tạo backend
endpoint mới."
-->



**Upstream source** *(bỏ dòng này và block dưới nếu không có SRS/Basic Design làm input)*

<!--
Chỉ điền khi input là tài liệu đã approved, ổn định, ID cố định (không phải ticket/note nháp).
Từ đây, mỗi requirement dùng dòng `**Rules:**` trỏ tới ID tài liệu gốc,
không rewrite lại logic/case đã có ở đó.
-->

- **Tài liệu:** [SRS / Basic Design] — [đường dẫn file, VD: `docs/srs/{spec-name}/srs.md`]
- **Phạm vi lấy (scope slice):** [spec này implement phần nào của tài liệu gốc — VD: chỉ role Admin, chỉ FR-03/FR-05, không bao gồm mobile]

---

## 2. Glossary `[REQUIRED nếu feature có term/actor/component riêng]`

<!--
Định nghĩa thuật ngữ và TÊN COMPONENT được dùng xuyên suốt document — mục đích là
để acceptance criteria viết ngắn mà không mơ hồ.
Đặt tên component theo Pascal_Snake_Case để criteria gọi tên trực tiếp.

Nên có: app/hệ thống, từng screen/page/component xuất hiện trong criteria, actor/role,
field hoặc cờ cấu hình chi phối hành vi.

VD:
- **Frontend_App**: Ứng dụng SPA phía client
- **Organization_List_Page**: Trang hiển thị danh sách organization
- **effective_relation_type**: Field từ API response, biểu thị quyền thực tế của user trên entity
- **allow_member_invite**: Cờ trong project settings, kiểm soát quyền invite member

Term đã có trong product.md Section 3 (Glossary) thì KHÔNG định nghĩa lại ở đây.
Bỏ toàn bộ section nếu feature không có term riêng.
-->

- **{Term}**: {Định nghĩa 1 dòng}

---

## 3. Scope `[REQUIRED]`

<!--
Chỉ liệt kê những gì thuộc phạm vi. Mọi thứ không có trong danh sách này
đều được coi là ngoài phạm vi — không cần section Out-of-scope.
Nếu có hạng mục dễ bị hiểu là in-scope nhưng thực tế không làm, ghi rõ ở
Introduction (ràng buộc) hoặc Open Questions.
-->

-

---

## 4. Requirements `[REQUIRED]`

<!--
CẤU TRÚC MỖI REQUIREMENT (đúng thứ tự):
  ### Requirement N: <tiêu đề>
  **Rules:**            ← chỉ khi có Upstream source; bỏ dòng này nếu không có
  **User Story:**       ← As a / I want to / so that
  #### Acceptance Criteria  ← list đánh số, EARS, KHÔNG bọc code block

CÚ PHÁP EARS:
  | Pattern         | Cấu trúc                                  | Dùng khi                        |
  | --------------- | ----------------------------------------- | ------------------------------- |
  | Ubiquitous      | THE <component> SHALL <hành vi>           | Luôn đúng, không điều kiện      |
  | Event-driven    | WHEN <sự kiện>, THE ... SHALL ...         | Phản ứng với một hành động      |
  | State-driven    | WHILE <trạng thái>, THE ... SHALL ...     | Đúng trong suốt một trạng thái  |
  | Unwanted event  | IF <điều kiện lỗi>, THEN THE ... SHALL ...| Xử lý lỗi, edge case            |
  | Optional feature| WHERE <feature có mặt>, THE ... SHALL ... | Hành vi phụ thuộc cấu hình      |

  <component> lấy đúng tên đã định nghĩa ở Section 2 (Glossary).

Mỗi criterion phải kiểm tra được mà không cần đoán: nêu rõ điều kiện, component,
và kết quả quan sát được. Bao gồm cả field-level validation (required, format,
min/max) — viết trực tiếp trong criterion, không tách section riêng.
-->

### Requirement 1: [Tiêu đề requirement]

**Rules:** <!-- CHỈ khi có Upstream source (Section 1). VD: SRS:FR-03, SRS:BR-002, SRS:VAL-01. Nội dung đã đặc tả đủ ở các ID này thì không viết lại xuống Acceptance Criteria. Bỏ hẳn dòng này nếu không có upstream. -->

**User Story:** As a [persona từ product.md], I want to [hành động cụ thể], so that [giá trị mang lại].

#### Acceptance Criteria

1. WHEN [sự kiện], THE [component] SHALL [hành vi quan sát được]
2. WHILE [trạng thái], THE [component] SHALL [hành vi]
3. IF [điều kiện lỗi], THEN THE [component] SHALL [xử lý lỗi]

**UI/UX notes:** *(bỏ dòng này nếu không có)*

-

---

<!-- Lặp block trên cho mỗi requirement, đánh số tiếp: Requirement 2, Requirement 3, ... -->

---

## 5. Non-Functional Requirements `[OPTIONAL]`

<!--
Chỉ NFR đặc thù của feature. NFR chung đã có trong tech.md.
Bỏ section nếu không có NFR đặc biệt.
Cột Refs: ghi rõ NFR áp dụng cho requirement nào (VD: Requirement 3, Requirement 5.2)
— tránh AI áp dụng tràn lan toàn feature khi design.md thiết kế performance/caching/security.
Nếu có Upstream source: NFR đã có trong tài liệu gốc (PERF-XX/SEC-XX) thì
reference ID kèm tóm tắt 1 dòng, không rewrite chi tiết.
-->

| Loại | Yêu cầu | Cách measure | Refs |
| ---- | -------- | ------------ | ---- |
|      |          |              |      |

---

## 6. External Integrations `[OPTIONAL]`

<!--
Bỏ section này nếu feature không gọi/nhận từ external system.
Chỉ ghi mức business: hệ thống nào, để làm gì, chiều gọi. Endpoint/retry/timeout thuộc design.md.
-->

| System | Mục đích | Chiều gọi | Refs |
| ------ | -------- | ---------- | ---- |
|        |          |            |      |

---

## 7. Open Questions `[REQUIRED]`

<!--
Câu hỏi cần người dùng xác nhận trước khi approve.
Nếu không còn: ghi "Không có."
-->

-
