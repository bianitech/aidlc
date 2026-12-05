---
name: requirements-{spec}-{detail}
version: 1.0.0
description: {Tóm tắt 1 câu feature này làm gì — không lặp lại nội dung Introduction}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# requirements.md — Feature Requirements

> **Cách dùng file này:**
>
> - **Dev:** Viết Introduction (Section 1) vài câu, sau đó prompt AI generate toàn bộ file.
> - **AI generating this file:** Đọc steering trước khi viết — `overview.md` (thuật ngữ, `GBR-XXX` dùng chung) và các file của `{project}`:
>   - `product.md` Section 2 (Actors) → dùng đúng persona trong User Story
>   - `product.md` Section 3 (Glossary) → dùng đúng term; term đã có ở đây thì không định nghĩa lại
>   - `product.md` Section 5 (Global Business Rules) → reference `GBR-XXX`, không duplicate
>   - `structure.md` Section 0 (Project Type) → xác định loại dự án
> - **AI generating this file:** File này chỉ đặc tả **WHAT** và **WHY**. Không viết schema, endpoint contract, component tree, thuật toán — những nội dung đó thuộc `design.md`.
> - **AI generating this file:** Mỗi requirement là đơn vị tự chứa (self-contained): user story + base-on (nếu có) + acceptance criteria. Không lặp thông tin ở section khác.
> - **AI generating this file:** Acceptance criteria viết theo **EARS** (bảng pattern ở Section 4), dạng danh sách đánh số — **không bọc trong code block**. Tài liệu không phải tiếng Anh: dịch từ khóa EARS sang ngôn ngữ tài liệu, viết HOA (`references/ears-patterns.md` § 2).
> - **AI generating this file — Tài liệu base-on (dạng delta):** Dự án có SRS/BD (skill `aidlc:spec`) hoặc tài liệu requirement khác **đã hoàn thiện** — đã approved/ổn định, có ID hoặc heading cố định để trỏ tới, đặc tả đủ actor, flow, rule, validation, lỗi cho phạm vi detail này — thì file này **chỉ ghi requirement chưa có trong base-on hoặc khác base-on**:
>   - Phần base-on đã đặc tả đủ: chỉ liệt kê ID/heading ở scope slice (Section 1). **Không** viết lại thành requirement, user story hay acceptance criteria.
>   - Mỗi requirement delta có dòng `**Base-on:**` ghi loại — `Bổ sung` (base-on chưa có) hoặc `Khác {ID}` (nêu ngắn base-on ghi gì → ở đây đổi thành gì). Trỏ ID dạng `SRS:FR-03`, `BD:SCR-02`, hoặc `{tên file} > {heading}` với tài liệu không có mã.
>   - Không có delta → Section 4 ghi `Không có — triển khai đúng base-on trong scope slice.`
>   - Base-on chưa hoàn thiện (brief, ticket, note nháp — có thể đổi/xóa) → bỏ block base-on, viết đầy đủ như bình thường. Không chắc tài liệu đủ hoàn thiện → hỏi người dùng.
>   - Mục tiêu: file ngắn, người đọc chỉ thấy điểm mới so với base-on.
> - **AI generating this file:** Scale theo complexity. Feature nhỏ có thể dùng 1–2 requirements, bỏ Glossary/NFR/Integrations nếu không chạm tới.
> - **AI reading this file (khi execute tasks):** Đây là source of truth cho WHAT và WHY. Mỗi requirement đủ context để implement mà không cần cross-reference nhiều section. Có base-on → đọc thêm phần base-on trong scope slice; requirement `Khác` ở đây thắng base-on cho detail này.
> - **Truy vết:** `design.md` / `tasks.md` trỏ về requirement bằng `Requirement N`, hoặc `Requirement N.M` khi cần chỉ đúng một acceptance criterion. Số thứ tự requirement giữ ổn định — thêm requirement mới thì nối tiếp, không đánh số lại.
> - **Sections `[REQUIRED]`:** Phải điền đầy đủ trước khi trình người dùng review. Agent không bắt đầu tạo `design.md` cho đến khi `requirements.md` có `Status: Approved` hoặc người dùng xác nhận rõ trong chat.
> - **Sections có điều kiện:** Chỉ thêm khi applicable — không để section trống gây noise.
> - Trước khi trình review: xóa placeholder chưa điền, comment template, section không dùng.

---

## 1. Introduction `[REQUIRED]`

<!--
Tóm tắt rõ ràng và súc tích về tính năng này: vấn đề cần giải quyết, lý do cần thiết, và phạm vi feature. Có base-on → 1-2 câu là đủ, không tóm tắt lại base-on.
-->


**Base-on** *(bỏ dòng này và block dưới nếu không có tài liệu base-on hoàn thiện)*

<!--
Chỉ điền khi base-on đã hoàn thiện (xem blockquote đầu file).
Scope slice là danh sách phần base-on detail này triển khai nguyên trạng —
Section 4 chỉ ghi phần bổ sung/khác.
-->

- **Tài liệu:** [SRS / Basic Design / tài liệu khác] — [đường dẫn file, VD: `docs/specs/{spec}/SRS.md`]
- **Phạm vi lấy (scope slice):** [ID/heading base-on thuộc detail này — VD: `SRS:FR-03`, `SRS:FR-05`, chỉ role Admin, không bao gồm mobile]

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

Term đã có trong product.md Section 3 (Glossary) hoặc trong base-on thì KHÔNG định nghĩa lại ở đây.
Bỏ toàn bộ section nếu feature không có term riêng.
-->

- **{Term}**: {Định nghĩa 1 dòng}

---

## 3. Scope `[REQUIRED — trừ khi có base-on]`

<!--
Chỉ liệt kê những gì thuộc phạm vi.
Nếu có hạng mục dễ bị hiểu là in-scope nhưng thực tế không làm, ghi rõ ở Out of Scope hoặc Open Questions.
Có base-on: scope slice ở Section 1 đã là scope — chỉ ghi phần ngoài scope dễ hiểu nhầm; không có thì bỏ section.
-->

-

---

## 4. Requirements `[REQUIRED]`

<!--
CẤU TRÚC MỖI REQUIREMENT (đúng thứ tự):
  ### Requirement N: <tiêu đề>
  **User Story:**       ← As a / I want to / so that
  **Base-on:**          ← chỉ khi có base-on: `Bổ sung` hoặc `Khác {ID}`; bỏ dòng này nếu không có
  #### Acceptance Criteria  ← list đánh số, EARS, KHÔNG bọc code block

Có base-on: chỉ ghi requirement bổ sung/khác base-on. Requirement `Khác` viết
criteria cho phần đổi, không chép lại phần base-on giữ nguyên.

Xem bảng pattern EARS và gợi ý edge case tại `references/ears-patterns.md`.
Ví dụ bên dưới dùng từ khóa gốc tiếng Anh; tài liệu ngôn ngữ khác dùng bộ từ khóa
theo `references/ears-patterns.md` § 2.

<component> lấy đúng tên đã định nghĩa ở Section 2 (Glossary).

Mỗi criterion phải kiểm tra được mà không cần đoán: nêu rõ điều kiện, component,
và kết quả quan sát được. Bao gồm cả field-level validation (required, format,
min/max) — viết trực tiếp trong criterion, không tách section riêng.
-->

### Requirement 1: [Tiêu đề requirement]

**User Story:** As a [persona từ product.md], I want to [hành động cụ thể], so that [giá trị mang lại].

**Base-on:** <!-- CHỈ khi có base-on (Section 1). VD: `Bổ sung` · `Khác SRS:FR-03 — SRS: khóa sau 5 lần sai → ở đây: 3 lần (yêu cầu bảo mật app mobile)`. Bỏ hẳn dòng này nếu không có base-on. -->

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
Có base-on: chỉ ghi NFR chưa có hoặc khác base-on; NFR base-on giữ nguyên thì không ghi.
-->

| Loại | Yêu cầu | Cách measure | Refs |
| ---- | -------- | ------------ | ---- |
|      |          |              |      |

---

## 6. External Integrations `[OPTIONAL]`

<!--
Bỏ section này nếu feature không gọi/nhận từ external system.
Có base-on: chỉ ghi integration chưa có hoặc khác base-on.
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
