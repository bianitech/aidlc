---
name: tasks-aidlc-workflow-optimization
version: 1.0.0
description: Implementation plan tối ưu source/skills/aidlc-workflow/ theo Optimization_Design_Doc — tạo 7 file references/ mới, trim SKILL.md/spec-flow.md, cập nhật steering-flow.md/templates, bump version, và verify self-containment/traceability.
based-on: .kiro/specs/aidlc-workflow-optimization/design.md
author: TuyenNV
created-at: 2026-08-14
reviewer:
reviewed-at:
---

# Implementation Plan: Tối ưu Aidlc_Workflow_Skill (aidlc-workflow-optimization)

> **Cách dùng file này:**
>
> - **Input:** `requirements.md` (đã approved) + `design.md` (đã approved) của spec `aidlc-workflow-optimization`.
> - **Lưu ý phạm vi:** "Triển khai" ở đây nghĩa là chỉnh sửa/tạo file markdown trong `source/skills/aidlc-workflow/` (`SKILL.md`, `spec-flow.md`, `steering-flow.md`, `references/*.md`, `templates/*.md`, `CHANGELOG.md`) đúng như đặc tả trong `design.md`. Đây không phải phần mềm runtime — không có build/test infra (xem NFR "Không yêu cầu hạ tầng" của `requirements.md`).
> - **AI executing tasks:** Làm từng subtask theo thứ tự. Sau mỗi subtask, tự verify theo tiêu chí đã ghi. Không skip. Không tự sáng tạo nội dung ngoài design.md — nếu design.md thiếu chi tiết, dừng lại hỏi.
> - **AI executing tasks:** Không đề xuất hoặc chỉnh sửa bất kỳ file nào trong `dict/` (Out of Scope). Không chỉnh `templates/product.md`, `templates/tech.md`, `templates/structure.md`, `references/code-checklist.md` (design.md xác nhận không đổi).
> - **Dev reviewing:** Dùng checkboxes để track tiến độ thực tế. Verify checkpoint trước khi chuyển sang task tiếp theo.

---

## Meta

```
Feature name:   aidlc-workflow-optimization
Requirements:   .kiro/specs/aidlc-workflow-optimization/requirements.md
Design:         .kiro/specs/aidlc-workflow-optimization/design.md
Created:        2026-08-14
Status:         [ ] Draft  [ ] In Progress  [ ] Done
Estimated:      7 tasks / 28 subtasks
```

---

## Overview

**Thứ tự thực hiện:** Tạo 7 file `references/*.md` mới trước (chứa nội dung di chuyển) → trim `SKILL.md` → trim/bổ sung `spec-flow.md` → cập nhật con trỏ `steering-flow.md` → cập nhật 3 `templates/*.md` (requirements/design/tasks) → bump version + `CHANGELOG.md` → verify self-containment và traceability (Property 1, Property 2 của design.md).

**Dependencies:** Task 2–5 phụ thuộc vào các file `references/*.md` tương ứng đã tạo ở Task 1 (mỗi vị trí bị cắt nội dung phải có file đích tồn tại trước). Task 6 (version bump) phụ thuộc nội dung của Task 2–5 đã ổn định. Task 7 (verification) phụ thuộc toàn bộ Task 1–6 đã hoàn thành.

**Rủi ro / chú ý:** Di chuyển nội dung dễ làm rơi rớt bullet nếu không đối chiếu kỹ với bản gốc — mỗi subtask Task 1 phải copy nguyên vẹn (không diễn giải lại) nội dung [GIỮ]/[BỎ] theo đúng bảng trong design.md § 3. Không đổi bất kỳ hành vi/field nào của Aidlc_Frontmatter_Format hay Boundary_Contract. Task 7 là bắt buộc, không được bỏ qua — đây là cách duy nhất verify Requirement 8 (self-contained) và Requirement 9.3/9.5 (traceability) sau khi triển khai.

---

## Tasks

- [x] 1. Tạo các file `references/` mới

<!--
Refs: Requirement 1.6, 1.9, 1.11, 3.1, 3.2, 3.5, 4.3(d), 4.4, 5.1, 5.2, 5.3, 6.2, 6.4, 7.3, 7.4
Phải làm TRƯỚC Task 2, 3, 5 (trim nội dung nguồn) để tránh mất nội dung giữa chừng.
Không có dependency với các tasks khác — 7 subtask độc lập, có thể làm song song.
-->

- [x] 1.1 — Tạo `references/output-conventions.md`

  - **File:** `source/skills/aidlc-workflow/references/output-conventions.md` [New]
  - **What:** Tạo file theo cấu trúc design.md § 3.4 (2 mục): `## 1. YAML Frontmatter bắt buộc` — di chuyển nguyên vẹn block mẫu YAML + giải thích 8 field (`name`, `version`, `description`, `based-on`, `author`, `created-at`, `status`, `reviewer`, `reviewed-at`) từ `SKILL.md § Quy ước tài liệu`; `## 2. Output Versioning (semver)` — di chuyển nguyên vẹn bảng patch/minor/major + ví dụ từ `SKILL.md § Output Versioning`. Không thêm nội dung mới ngoài 2 mục này. Viết bằng tiếng Việt. Không thêm YAML frontmatter riêng cho file này (tài liệu tham chiếu nội bộ, nhất quán với `references/code-checklist.md` hiện có — theo design.md § Versioning "Lưu ý").
  - **Refs:** Requirement 1.9, 3.1, 3.5, 6.2, NFR Versioning
  - **Verify:** File tồn tại đúng path; nội dung 2 mục khớp 1-1 với bản gốc trong `SKILL.md` (không rơi rớt field/dòng); không còn placeholder; không có YAML frontmatter ở đầu file.

- [x] 1.2 — Tạo `references/cross-model-review.md`

  - **File:** `source/skills/aidlc-workflow/references/cross-model-review.md` [New]
  - **What:** Tạo file theo cấu trúc design.md § 3.5 (3 mục): `## 1. Quy trình gate (4 bước)` — di chuyển nguyên vẹn 4 bước (Self-Review, Cross-Model Review + prompt template, Giải quyết, Công bố) từ `SKILL.md § Cổng chất lượng cross-model § Quy trình gate`; `## 2. Gợi ý ghép cặp model` — di chuyển bảng ghép cặp; `## 3. Phương án nhẹ (single-model)` — di chuyển đoạn. Bước 1 (Self-Review) trong file này phải trỏ tới `references/spec-quality-checklist.md` (artifact spec) hoặc `references/steering-quality-checklist.md` (artifact steering) thay cho liệt kê lại 5 bullet self-review.
  - **Refs:** Requirement 1.6, 3.1, 3.2, 3.5, 6.2
  - **Verify:** File có đủ 3 mục; 4 bước + bảng ghép cặp + phương án nhẹ khớp nội dung gốc; bước Self-Review trỏ đúng 2 file checklist, không liệt kê lại 5 bullet.

- [x] 1.3 — Tạo `references/spec-quality-checklist.md`

  - **File:** `source/skills/aidlc-workflow/references/spec-quality-checklist.md` [New]
  - **What:** Tạo file theo cấu trúc design.md § 3.6 (6 mục): `## 1. Self-review chung (mọi phase)` — di chuyển 5 bullet từ `SKILL.md § Cổng chất lượng cross-model § Quy trình gate § 1. Self-Review`; `## 2. Exit criteria — requirements.md` — 5 bullet mới theo design (EARS pattern, glossary, không mâu thuẫn, Rules upstream, không chứa schema/endpoint); `## 3. Exit criteria — design.md` — 4 bullet mới (truy vết, không vượt scope, Error Handling là nguồn duy nhất, decision-doc format); `## 4. Exit criteria — tasks.md` — 4 bullet mới (Checkpoint/Verify không lặp, Final Verification Checklist copy đủ AC, sắp theo dependency, không có task ngoài scope); `## 5. Soạn thảo Spec — checklist thao tác` — di chuyển 7 bullet từ `SKILL.md § Checklist nhanh § Soạn thảo Spec`; `## 6. Triển khai Spec — checklist thao tác` — di chuyển 4 bullet từ `SKILL.md § Checklist nhanh § Triển khai Spec`.
  - **Refs:** Requirement 3.1, 3.2, 3.5, 7.2, 7.4
  - **Verify:** Đủ 6 mục theo đúng cấu trúc design § 3.6; nội dung di chuyển (mục 1, 5, 6) khớp 1-1 với bản gốc; 3 khối exit-criteria mới (mục 2–4) không lặp nội dung với mục 1.

- [x] 1.4 — Tạo `references/steering-quality-checklist.md`

  - **File:** `source/skills/aidlc-workflow/references/steering-quality-checklist.md` [New]
  - **What:** Tạo file theo cấu trúc design.md § 3.7 (5 mục): `## 1. Soạn thảo Steering (thao tác chung)` — di chuyển 8 bullet từ `SKILL.md § Checklist nhanh § Soạn thảo Steering`; `## 2. Bảo trì Steering (thao tác chung)` — di chuyển 5 bullet từ `§ Bảo trì Steering`; `## 3. Checklist riêng — product.md`, `## 4. Checklist riêng — tech.md`, `## 5. Checklist riêng — structure.md` — mỗi mục 3 bullet mới, gom lại từ "Tiêu chuẩn chất lượng" đã có sẵn trong `steering-flow.md § Phase A` (không tạo tiêu chuẩn mới).
  - **Refs:** Requirement 4.3(d), 4.4, 5.1, 5.2, 5.3
  - **Verify:** Đủ 5 mục; nội dung mục 1–2 khớp 1-1 với bản gốc; 3 checklist riêng theo file (mục 3–5) chỉ diễn đạt lại tiêu chuẩn đã có trong `steering-flow.md`, không thêm tiêu chuẩn mới.

- [x] 1.5 — Tạo `references/ears-patterns.md`

  - **File:** `source/skills/aidlc-workflow/references/ears-patterns.md` [New]
  - **What:** Tạo file theo cấu trúc design.md § 3.8 (2 mục): `## 1. Bảng pattern EARS` — di chuyển nguyên vẹn bảng 5 pattern (Ubiquitous/Event-driven/State-driven/Unwanted event/Optional feature) từ `spec-flow.md § requirements.md`; `## 2. Gợi ý edge case khi viết Acceptance Criteria` — liệt kê 6 gợi ý edge case theo design (input rỗng/thiếu field, giá trị biên, thao tác thất bại giữa chừng, actor không có quyền truy cập, nhiều actor tác động đồng thời, collection/danh sách trống), diễn đạt bằng thuật ngữ Aidlc, không copy nguyên văn tiếng Anh từ skill tham khảo.
  - **Refs:** Requirement 1.3, 1.11, 3.1, 3.2, 3.3
  - **Verify:** Bảng 5 pattern khớp 1-1 với bản gốc trong `spec-flow.md`; đủ 6 gợi ý edge case; không có chuỗi tiếng Anh copy nguyên văn từ Reference_Skill_Set.

- [x] 1.6 — Tạo `references/task-sequencing.md`

  - **File:** `source/skills/aidlc-workflow/references/task-sequencing.md` [New]
  - **What:** Tạo file theo cấu trúc design.md § 3.9 (2 mục): `## 1. Bốn chiến lược tổng quát` — Ưu tiên nền tảng trước / Lát cắt theo feature / Ưu tiên rủi ro / Kết hợp (khuyến nghị mặc định); `## 2. Gợi ý thứ tự Task group theo loại dự án` — di chuyển nguyên vẹn các khối gợi ý (Backend API / Frontend SPA / SSR / Mobile Flutter / Mobile Native) hiện đang nằm trong comment HTML của `templates/tasks.md`, chuyển từ dạng comment ẩn sang nội dung hiển thị.
  - **Refs:** Requirement 1.11, 3.1, 3.2, 3.3
  - **Verify:** Đủ 4 chiến lược; các khối gợi ý theo loại dự án khớp 1-1 nội dung gốc trong `templates/tasks.md` (không đổi nội dung, chỉ đổi từ comment sang nội dung hiển thị).

- [x] 1.7 — Tạo `references/troubleshooting.md`

  - **File:** `source/skills/aidlc-workflow/references/troubleshooting.md` [New]
  - **What:** Tạo file theo cấu trúc design.md § 3.10 (2 mục): `## 1. Khi phát hiện spec lệch với thực tế lúc triển khai` — 3 mức độ (Lệch nhỏ / Lệch lớn / Requirements không khả thi), mỗi mức ghi rõ hành động và yêu cầu ghi vào bảng Notes/Deviations; `## 2. Khi task bị block bởi dependency` — 3 tình huống (thiếu task tiên quyết do sắp thứ tự sai / task quá lớn một phần bị block / phụ thuộc phần chưa quyết định). Nội dung hoàn toàn mới, dùng đúng khái niệm đã có của Aidlc (DEVIATION/ISSUE/QUESTION).
  - **Refs:** Requirement 7.3, 7.4
  - **Verify:** Đủ 2 mục, mỗi mục đủ số tình huống theo design; dùng đúng thuật ngữ DEVIATION/ISSUE/QUESTION đã có trong `templates/tasks.md`.

**✓ Checkpoint 1** (điều kiện DONE trước khi qua Task 2):

- 7 file mới tồn tại tại `source/skills/aidlc-workflow/references/`: `output-conventions.md`, `cross-model-review.md`, `spec-quality-checklist.md`, `steering-quality-checklist.md`, `ears-patterns.md`, `task-sequencing.md`, `troubleshooting.md`.
- Mỗi file đúng cấu trúc heading theo design.md § 3.4–3.10.
- Không file nào trong số 7 file chứa chuỗi `DLC skills` hoặc `kiro-spec-workflow-skills`.

---

- [x] 2. Trim `SKILL.md`

<!--
Refs: Requirement 1.6, 1.9, 3.3, 3.5, 6.1, 6.2, 6.3, 6.4
Depends on: Task 1 (1.1, 1.2, 1.3, 1.4) — file references/ đích phải tồn tại trước khi trỏ tới.
4 subtask cùng sửa SKILL.md — phải chạy ở các wave khác nhau (xem Task Dependency Graph).
-->

- [x] 2.1 — Trim block frontmatter mẫu khỏi `### Quy ước tài liệu`

  - **File:** `source/skills/aidlc-workflow/SKILL.md` [Modified]
  - **What:** Trong `### Quy ước tài liệu`, xóa block YAML frontmatter mẫu đầy đủ + giải thích 8 field (đã di chuyển sang `references/output-conventions.md` ở Task 1.1). Giữ nguyên các bullet còn lại (ngôn ngữ chính/ID ổn định/upstream document/Open Questions/blockquote/"chỉ steering"/truy vết spec). Thêm 1 dòng ngay tại vị trí đã xóa: "Xem chi tiết frontmatter tại `references/output-conventions.md`."
  - **Refs:** Requirement 1.9, 3.5, 6.2
  - **Verify:** Section không còn block YAML mẫu/giải thích field; có đúng 1 dòng con trỏ tới `references/output-conventions.md`; các bullet khác không đổi nội dung.

- [x] 2.2 — Trim chi tiết quy trình gate khỏi `## Cổng chất lượng cross-model`

  - **File:** `source/skills/aidlc-workflow/SKILL.md` [Modified]
  - **What:** Trong `## Cổng chất lượng cross-model`, giữ nguyên bảng "Khi nào kích hoạt"; xóa "Quy trình gate" (4 bước), "Gợi ý ghép cặp model", "Phương án nhẹ" (đã di chuyển sang `references/cross-model-review.md` ở Task 1.2). Thêm 1 câu ngay dưới bảng: "Xem chi tiết quy trình gate tại `references/cross-model-review.md`."
  - **Refs:** Requirement 1.6, 3.5, 6.2
  - **Verify:** Section chỉ còn heading + bảng "Khi nào kích hoạt" + 1 câu con trỏ; không còn prompt template hay bảng ghép cặp model.

- [x] 2.3 — Trim `### Output Versioning` khỏi `## Templates`

  - **File:** `source/skills/aidlc-workflow/SKILL.md` [Modified]
  - **What:** Trong `## Templates`, xóa toàn bộ subsection `### Output Versioning` (bảng semver + quy tắc create/update, đã di chuyển sang `references/output-conventions.md` ở Task 1.1). Thêm 1 dòng ngay dưới danh sách Spec templates: "Quy tắc Output Versioning: xem `references/output-conventions.md`."
  - **Refs:** Requirement 3.5, 6.2, 6.4
  - **Verify:** Không còn subsection `Output Versioning`; có 1 dòng con trỏ thay thế đúng vị trí.

- [x] 2.4 — Rút gọn `## Checklist nhanh` thành con trỏ

  - **File:** `source/skills/aidlc-workflow/SKILL.md` [Modified]
  - **What:** Thay toàn bộ 4 subsection (`Soạn thảo Steering`, `Bảo trì Steering`, `Soạn thảo Spec`, `Triển khai Spec` — đã di chuyển sang `references/steering-quality-checklist.md` và `references/spec-quality-checklist.md` ở Task 1.3, 1.4) bằng 1 đoạn ngắn: 1 câu mô tả mục đích checklist + con trỏ tới 2 file (`references/spec-quality-checklist.md` cho Spec Flow, `references/steering-quality-checklist.md` cho Steering Flow).
  - **Refs:** Requirement 3.3, 3.5
  - **Verify:** `## Checklist nhanh` chỉ còn 1 đoạn ngắn + 2 con trỏ; không còn 4 subsection chi tiết cũ.

**✓ Checkpoint 2** (điều kiện DONE trước khi qua Task 3):

- `SKILL.md` không còn lỗi cấu trúc markdown (heading/list hợp lệ).
- Mọi vị trí bị cắt nội dung đều có đúng 1 dòng con trỏ thay thế, không để trống.
- Các section giữ nguyên (Tổng quan, Điều hướng flow, Boundary Contract, Conflict Precedence, Scale theo độ phức tạp, Cổng kiểm duyệt, danh sách Templates) không bị đổi nội dung.

---

- [x] 3. Trim và bổ sung `spec-flow.md`

<!--
Refs: Requirement 1.3, 1.11, 3.1, 3.2, 3.3, 7.1, 7.3, 7.4
Depends on: Task 1 (1.5, 1.6, 1.7).
4 subtask cùng sửa spec-flow.md — phải chạy ở các wave khác nhau.
-->

- [x] 3.1 — Thay bảng EARS bằng con trỏ trong `### requirements.md`

  - **File:** `source/skills/aidlc-workflow/spec-flow.md` [Modified]
  - **What:** Trong subsection `### requirements.md`, xóa bảng 5 pattern EARS (đã di chuyển sang `references/ears-patterns.md` ở Task 1.5). Thêm 1 dòng tại đúng vị trí bảng cũ: "Xem bảng pattern EARS và gợi ý edge case tại `references/ears-patterns.md`."
  - **Refs:** Requirement 1.3, 3.1, 3.2, 3.3
  - **Verify:** Không còn bảng EARS trong file; có 1 dòng con trỏ thay thế; phần còn lại của subsection (Mục đích/Template/Đầu vào/Cấu trúc cốt lõi/Phạm vi tài liệu/Tiêu chuẩn chất lượng/Truy vết) không đổi.

- [x] 3.2 — Thêm đoạn context-first prompting vào `### requirements.md`

  - **File:** `source/skills/aidlc-workflow/spec-flow.md` [Modified]
  - **What:** Cuối subsection `### requirements.md`, thêm đoạn mới: khi yêu cầu high-level từ người dùng thiếu context tối thiểu (persona, stack liên quan, ràng buộc), agent hỏi lại người dùng 1 lượt trước khi soạn draft, thay vì tự đoán.
  - **Refs:** Requirement 1.11, 7.1, 7.4
  - **Verify:** Đoạn mới xuất hiện cuối subsection `requirements.md`; không mâu thuẫn với gating 3 bước đã có ở `## Giai đoạn A`.

- [x] 3.3 — Thêm con trỏ `task-sequencing.md` cuối `## Giai đoạn A`

  - **File:** `source/skills/aidlc-workflow/spec-flow.md` [Modified]
  - **What:** Cuối `## Giai đoạn A`, trước dòng phân đoạn `---`, thêm 1 dòng: "Xem chiến lược sắp thứ tự task tại `references/task-sequencing.md` khi soạn `tasks.md`."
  - **Refs:** Requirement 1.11, 3.3
  - **Verify:** Dòng mới xuất hiện đúng vị trí cuối `## Giai đoạn A`.

- [x] 3.4 — Thêm con trỏ `troubleshooting.md` trong `## Giai đoạn B § 3. Thực thi`

  - **File:** `source/skills/aidlc-workflow/spec-flow.md` [Modified]
  - **What:** Trong `## Giai đoạn B § 3. Thực thi`, thêm 1 dòng: "Khi task bị block hoặc spec lệch thực tế lúc triển khai, xem `references/troubleshooting.md`."
  - **Refs:** Requirement 7.3, 7.4
  - **Verify:** Dòng mới xuất hiện trong `§ 3. Thực thi`; các bullet khác của section không đổi; `§ 4. Quality Gate` và `§ 5. Kết thúc` không bị chỉnh sửa.

**✓ Checkpoint 3** (điều kiện DONE trước khi qua Task 4):

- `spec-flow.md` không còn bảng EARS hay nội dung đã di chuyển sang `references/`.
- Đủ 4 điểm bổ sung/con trỏ theo design.md § 3.2.
- `## Giai đoạn B § 4. Quality Gate` (kích hoạt `aidlc-checklist`) giữ nguyên 100% — không bị chỉnh sửa.

---

- [x] 4. Cập nhật con trỏ `steering-flow.md`

<!--
Refs: Requirement 4.1, 4.2, 4.3(d), 4.6, 3.5
Depends on: Task 1 (1.4).
-->

- [x] 4.1 — Bổ sung con trỏ `steering-quality-checklist.md` vào 3 bước `X.Q`

  - **File:** `source/skills/aidlc-workflow/steering-flow.md` [Modified]
  - **What:** Trong bảng `## Phase A — Soạn thảo`, tại 3 dòng `1.Q`, `2.Q`, `3.Q`, giữ nguyên câu hiện tại (trỏ `SKILL.md § Cổng chất lượng cross-model` cho cross-model review) và bổ sung thêm cụm trỏ tới `references/steering-quality-checklist.md` cho self-review checklist riêng từng file steering.
  - **Refs:** Requirement 4.3(d), 3.5
  - **Verify:** Cả 3 dòng `X.Q` có đủ 2 con trỏ (cross-model review qua `SKILL.md` hiện tại + `references/steering-quality-checklist.md` mới); không đổi cấu trúc bảng.

**✓ Checkpoint 4** (điều kiện DONE trước khi qua Task 5):

- `steering-flow.md` giữ nguyên toàn bộ cấu trúc nội dung (Phase 0 Discovery, "dialect của repo", 3 subsection `product.md`/`tech.md`/`structure.md`, Phase B Bảo trì) — chỉ 3 dòng `X.Q` có thay đổi con trỏ.
- Steering_Output_Set không đổi (không có nội dung nào thêm/giảm/đổi tên `product.md`/`tech.md`/`structure.md`).

---

- [x] 5. Cập nhật `templates/requirements.md`, `templates/design.md`, `templates/tasks.md`

<!--
Refs: Requirement 1.3, 1.11, 2.1, 2.2, 2.3, 2.4, 2.5, 3.1, 3.2, 3.3, 7.3, 7.4
Depends on: Task 1 (1.5 cho 5.1; 1.6, 1.7 cho 5.3). 5.2 không phụ thuộc Task 1.
3 subtask sửa 3 file khác nhau — có thể chạy cùng wave.
-->

- [x] 5.1 — Thay comment hướng dẫn EARS trong `templates/requirements.md`

  - **File:** `source/skills/aidlc-workflow/templates/requirements.md` [Modified]
  - **What:** Trong comment hướng dẫn của Section 4 (Requirements), xóa bảng/đoạn hướng dẫn EARS đầy đủ đang lặp lại nội dung của `spec-flow.md`; thay bằng 1 dòng trỏ: "Xem bảng pattern EARS và gợi ý edge case tại `references/ears-patterns.md`." Giữ nguyên cấu trúc mỗi requirement (Rules/User Story/Acceptance Criteria) và toàn bộ section khác (Introduction, Glossary, Scope, Non-Functional Requirements, External Integrations, Open Questions, blockquote đầu file).
  - **Refs:** Requirement 1.3, 1.11, 2.1, 2.4, 2.5
  - **Verify:** Comment hướng dẫn Section 4 chỉ còn 1 dòng con trỏ thay cho bảng EARS đầy đủ; các section 1–3, 5–7 và blockquote đầu file không đổi.

- [x] 5.2 — Đổi format Section 1 trong `templates/design.md`

  - **File:** `source/skills/aidlc-workflow/templates/design.md` [Modified]
  - **What:** Đổi bảng "Decisions & trade-offs" (`Quyết định | Lý do | Alternatives đã bỏ qua`) trong Section 1 (Design Overview) thành format 4 mục dạng heading nhỏ: Bối cảnh (Context) / Phương án đã xét (Options) / Quyết định (Decision) / Lý do (Rationale). Thêm comment hướng dẫn: chỉ dùng format này cho quyết định thiết kế quan trọng có ≥ 2 phương án thực sự được cân nhắc; quyết định hiển nhiên (không có phương án khác) vẫn dùng 1 dòng như cũ. Giữ nguyên Section 2–11 và blockquote đầu file.
  - **Refs:** Requirement 2.2, 2.5
  - **Verify:** Section 1 dùng đúng 4 heading Bối cảnh/Phương án/Quyết định/Lý do; comment hướng dẫn điều kiện áp dụng có mặt; Section 2–11 và blockquote đầu file không đổi.

- [x] 5.3 — Tách khối "gợi ý thứ tự task" và thêm con trỏ trong `templates/tasks.md`

  - **File:** `source/skills/aidlc-workflow/templates/tasks.md` [Modified]
  - **What:** Xóa toàn bộ comment "GỢI Ý THỨ TỰ TASK THEO LOẠI DỰ ÁN" (đã di chuyển sang `references/task-sequencing.md` ở Task 1.6); thay bằng 1 dòng trỏ: "Xem `references/task-sequencing.md` để chọn thứ tự Task group phù hợp loại dự án trước khi soạn Task List." Thêm 1 dòng trỏ "Xem `references/troubleshooting.md`" ngay trên bảng "Notes / Deviations", không đổi cấu trúc bảng. Giữ nguyên comment "HƯỚNG DẪN PHÂN TASK" (3 tầng verify), Meta, Overview, Task 1–8 mẫu, Checkpoint mẫu, Final Verification Checklist, blockquote đầu file.
  - **Refs:** Requirement 1.11, 3.1, 3.2, 3.3, 7.3, 7.4, 2.5
  - **Verify:** Không còn khối "GỢI Ý THỨ TỰ TASK" trong file; có 1 dòng trỏ `task-sequencing.md` thay thế; có 1 dòng trỏ `troubleshooting.md` trên bảng Notes/Deviations; phần còn lại không đổi.

**✓ Checkpoint 5** (điều kiện DONE trước khi qua Task 6):

- 3 file template cập nhật đúng theo design.md § 5.1–5.3.
- `templates/product.md`, `templates/tech.md`, `templates/structure.md` không bị chỉnh sửa (diff rỗng).

---

- [x] 6. Versioning và `CHANGELOG.md`

<!--
Refs: NFR Versioning, Requirement 6.4
Depends on: Task 2 (2.1–2.4) cho 6.1; Task 5.1 cho 6.2; Task 5.2 cho 6.3; Task 5.3 cho 6.4.
6.5 nên làm sau 6.1–6.4 để tóm tắt chính xác, nhưng không có file conflict.
-->

- [x] 6.1 — Bump version `SKILL.md`

  - **File:** `source/skills/aidlc-workflow/SKILL.md` [Modified]
  - **What:** Trong frontmatter YAML đầu file, đổi `version: 2.0.0` thành `version: 3.0.0` (major bump — breaking structural change đã xác nhận trong `requirements.md` NFR Versioning).
  - **Refs:** NFR Versioning, Requirement 6.4
  - **Verify:** Frontmatter `SKILL.md` có `version: 3.0.0`.

- [x] 6.2 — Bump version `templates/requirements.md`

  - **File:** `source/skills/aidlc-workflow/templates/requirements.md` [Modified]
  - **What:** Đổi `version: 1.0.0` thành `version: 1.1.0` trong frontmatter (minor bump — đổi comment hướng dẫn nội bộ, không đổi field/section output).
  - **Refs:** NFR Versioning
  - **Verify:** Frontmatter có `version: 1.1.0`.

- [x] 6.3 — Bump version `templates/design.md`

  - **File:** `source/skills/aidlc-workflow/templates/design.md` [Modified]
  - **What:** Đổi `version: 1.2.0` thành `version: 1.3.0` trong frontmatter (minor bump — đổi format Section 1).
  - **Refs:** NFR Versioning
  - **Verify:** Frontmatter có `version: 1.3.0`.

- [x] 6.4 — Bump version `templates/tasks.md`

  - **File:** `source/skills/aidlc-workflow/templates/tasks.md` [Modified]
  - **What:** Đổi `version: 1.2.0` thành `version: 1.3.0` trong frontmatter (minor bump — bỏ khối comment lớn + thêm dòng trỏ reference).
  - **Refs:** NFR Versioning
  - **Verify:** Frontmatter có `version: 1.3.0`.

- [x] 6.5 — Thêm entry `CHANGELOG.md` § `[3.0.0]`

  - **File:** `source/skills/aidlc-workflow/CHANGELOG.md` [Modified]
  - **What:** Thêm entry `## [3.0.0]` ngay trên entry `## [2.0.0]` hiện có, nội dung theo design.md § 6.1: mục **Changed** (SKILL.md tách chi tiết sang `references/*.md`, `spec-flow.md` tách bảng EARS và gợi ý thứ tự task, `templates/design.md` Section 1 đổi sang decision documentation pattern, `templates/tasks.md` tách khối gợi ý thứ tự task), mục **Added** (7 file `references/*.md` mới, hướng dẫn xử lý spec lệch thực tế/task block, gợi ý edge case khi viết acceptance criteria), mục **Removed** (không loại bỏ hành vi nào — nội dung "bỏ" đều di chuyển nguyên vẹn sang `references/` mới).
  - **Refs:** NFR Versioning
  - **Verify:** `CHANGELOG.md` có entry `## [3.0.0]` đúng vị trí (trên `## [2.0.0]`), đủ 3 mục Changed/Added/Removed.

**✓ Checkpoint 6** (điều kiện DONE trước khi qua Task 7):

- `SKILL.md` = `3.0.0`; `templates/requirements.md` = `1.1.0`; `templates/design.md` = `1.3.0`; `templates/tasks.md` = `1.3.0`.
- `templates/product.md`/`tech.md`/`structure.md` vẫn `1.0.0` (không đổi).
- `CHANGELOG.md` có entry mới nhất là `[3.0.0]`.

---

- [x] 7. Verify self-containment và traceability (Property 1, Property 2)

<!--
Refs: Requirement 8.1, 8.2, 8.3, 9.1, 9.2, 9.3, 9.4, 9.5
Depends on: Task 1–6 đã hoàn thành toàn bộ.
Đây là task bắt buộc — không skip, không đánh dấu optional — vì là cách duy nhất verify
2 correctness property của design.md (xem Notes/Deviations về việc không dùng dấu "*").
-->

- [x] 7.1 — Verify Property 2: Self-containment

  - **File:** `source/skills/aidlc-workflow/` [Verification]
  - **What:** Chạy `grep -r "DLC skills" source/skills/aidlc-workflow/` và `grep -r "kiro-spec-workflow-skills" source/skills/aidlc-workflow/`. Nếu có match, sửa file liên quan để loại bỏ path/reference đó, rồi chạy lại đến khi cả hai lệnh trả về rỗng.
  - **Property 2: Self-containment**
  - **Validates:** Requirement 8.1
  - **Verify:** Cả hai lệnh `grep` đều trả về rỗng (không có match nào trong `source/skills/aidlc-workflow/`).

- [x] 7.2 — Verify Property 1: Traceability closure

  - **File:** `source/skills/aidlc-workflow/`, đối chiếu với `.kiro/specs/aidlc-workflow-optimization/design.md` [Verification]
  - **What:** Rà soát toàn bộ thay đổi đã triển khai ở Task 1–6, đối chiếu với cột "Requirement căn cứ" trong design.md § Components and Interfaces / § Spec_Templates / § Data Models — xác nhận mỗi thay đổi thực tế trace được về đúng `Requirement N`/`N.M` đã nêu, và các Requirement đó tồn tại trong `requirements.md`. Nếu phát hiện thay đổi không có căn cứ ("mồ côi"), loại bỏ thay đổi đó khỏi file liên quan.
  - **Property 1: Traceability closure**
  - **Validates:** Requirements 9.3, 9.5
  - **Verify:** Không có thay đổi "mồ côi" nào trong 7 file `references/*.md` mới, `SKILL.md`, `spec-flow.md`, `steering-flow.md`, và 3 template — mỗi thay đổi khớp với 1 dòng có "Requirement căn cứ" hợp lệ trong design.md.

- [x] 7.3 — Kiểm tra cấu trúc file (smoke check)

  - **File:** `source/skills/aidlc-workflow/` [Verification]
  - **What:** Xác nhận 7 file mới trong `references/` tồn tại đúng đường dẫn; không có file/thư mục nào bị xóa khỏi cấu trúc hiện có (đối chiếu design.md § Architecture); xác nhận `templates/product.md`, `templates/tech.md`, `templates/structure.md`, `references/code-checklist.md`, `README.md` không bị sửa (diff rỗng so với trước khi triển khai).
  - **Refs:** Requirement 9.1, 9.2, 4.1
  - **Verify:** `references/` có đủ 8 file (7 mới + `code-checklist.md` cũ); `git diff` rỗng cho 3 template steering, `code-checklist.md`, và `README.md`.

- [x] 7.4 — Kiểm tra nhất quán nội dung di chuyển

  - **File:** `source/skills/aidlc-workflow/` [Verification]
  - **What:** Đối chiếu nội dung đã di chuyển ở Task 1 (`references/*.md`) với nội dung gốc trong `SKILL.md`/`spec-flow.md`/`templates/tasks.md` (lấy từ git history trước khi sửa) — xác nhận không rơi rớt bullet/dòng nào; xác nhận không có file `references/` mới nào chứa nội dung trùng lặp với `references/code-checklist.md` hiện có; xác nhận mỗi vị trí bị cắt trong `SKILL.md`/`spec-flow.md`/`templates/tasks.md` có đúng 1 dòng con trỏ thay thế, không để trống.
  - **Refs:** Requirement 3.3, 3.5
  - **Verify:** Nội dung di chuyển khớp 1-1 với bản gốc (theo git diff/git show); không tìm thấy đoạn trùng lặp với `code-checklist.md`; mỗi điểm cắt có đúng 1 dòng con trỏ.

**✓ Checkpoint 7 (Final)** (điều kiện DONE toàn bộ spec):

- Property 1 (Traceability closure) và Property 2 (Self-containment) đều pass.
- Toàn bộ mục trong Final Verification Checklist dưới đây đã tick.

---

## Final Verification Checklist

<!--
Copy/operationalize Property 1, Property 2, và acceptance criteria từ requirements.md.
Agent tự check toàn bộ list này sau khi hoàn thành Task 1-7. Dev verify lần cuối.
-->

### Self-Containment (Property 2 — Validates Requirement 8.1)

- [x] `grep -r "DLC skills" source/skills/aidlc-workflow/` trả về rỗng
- [x] `grep -r "kiro-spec-workflow-skills" source/skills/aidlc-workflow/` trả về rỗng
- [x] Không có dòng attribution kiểu "theo skill X" (Reference_Skill_Set) trong bất kỳ file nào của `source/skills/aidlc-workflow/`

### Traceability (Property 1 — Validates Requirements 9.3, 9.5)

- [x] Mỗi nội dung mới/thay đổi trong 7 file `references/*.md`, `SKILL.md`, `spec-flow.md`, `steering-flow.md`, `templates/requirements.md`, `templates/design.md`, `templates/tasks.md` trace được về ít nhất 1 `Requirement N`/`Requirement N.M` tồn tại trong `requirements.md`
- [x] Không có đề xuất "mồ côi" nào được triển khai ngoài những gì design.md đã đặc tả

### Functional (từ requirements.md § Requirements)

- [x] [Requirement 1] Spec_Flow_Doc và Spec_Templates vẫn giữ 3 giai đoạn requirements → design → tasks, format EARS, Boundary_Contract, bảng scale Small/Medium/Large, Cổng chất lượng cross-model, cơ chế `Rules` upstream, quy ước truy vết `Requirement N`/`GBR-XXX`, Aidlc_Frontmatter_Format, và Quality_Gate sau `tasks.md` — không đổi hành vi, chỉ đổi vị trí tài liệu hóa
- [x] [Requirement 2] `templates/requirements.md`/`design.md`/`tasks.md` nhất quán với `spec-flow.md` mới; `design.md` Section 1 dùng decision documentation pattern (Bối cảnh/Phương án/Quyết định/Lý do); `tasks.md` vẫn giữ 3 tầng verify (Verify/Checkpoint/Final Verification Checklist) không lặp nội dung; mỗi template vẫn có blockquote hướng dẫn agent đầu file
- [x] [Requirement 3] 7 file mới trong `references/`, mỗi file chỉ đảm nhiệm 1 mối quan tâm; `spec-flow.md` chỉ còn vai trò điều phối + con trỏ, không lặp nội dung dài đã tách; mọi file mới nằm đúng trong `references/`
- [x] [Requirement 4] `steering-flow.md` tiếp tục sinh đúng Steering_Output_Set (`product.md`/`tech.md`/`structure.md`, không thêm/giảm/đổi tên); pipeline product→tech→structure với gate xác nhận từng bước không đổi; Phase 0 Discovery, "dialect của repo", Phase B Bảo trì giữ nguyên
- [x] [Requirement 5] `references/steering-quality-checklist.md` là file mới chia nhỏ nội dung Steering Flow, chỉ đảm nhiệm 1 mối quan tâm; `steering-flow.md` giữ vai trò điều phối, trỏ tới file chi tiết
- [x] [Requirement 6] `SKILL.md` vẫn là điểm vào duy nhất mô tả điều hướng Spec ↔ Steering; nội dung dài đã chuyển sang `references/`; cơ chế versioning semver không đổi (chỉ version của `SKILL.md` tự nó bump major)
- [x] [Requirement 7] `references/spec-quality-checklist.md` có exit-criteria riêng theo phase bên cạnh self-review chung; `spec-flow.md` có đoạn context-first prompting mới; `references/troubleshooting.md` có hướng dẫn xử lý spec lệch thực tế + task block, được trỏ từ `templates/tasks.md § Notes/Deviations`
- [x] [Requirement 8] Không file nào chứa path trỏ `references/DLC skills/kiro-spec-workflow-skills/`; nội dung mượn ý tưởng viết lại bằng tiếng Việt/thuật ngữ Aidlc; field `inclusion` và cú pháp `#[[file:path]]` không xuất hiện trong Aidlc_Frontmatter_Format
- [x] [Requirement 9] Cấu trúc file cuối cùng khớp § Architecture của design.md; mỗi file thay đổi phân loại rõ giữ/loại bỏ/bổ sung đúng như đặc tả; không có thay đổi thiếu Requirement N làm căn cứ; không có thay đổi nào chạm vào `dict/`

### Technical / Structural (từ design.md § Architecture, § Versioning)

- [x] 7 file mới tồn tại: `references/output-conventions.md`, `references/cross-model-review.md`, `references/spec-quality-checklist.md`, `references/steering-quality-checklist.md`, `references/ears-patterns.md`, `references/task-sequencing.md`, `references/troubleshooting.md`
- [x] `references/code-checklist.md`, `templates/product.md`, `templates/tech.md`, `templates/structure.md`, `README.md` không bị sửa (diff rỗng)
- [x] Version frontmatter: `SKILL.md` = `3.0.0`; `templates/requirements.md` = `1.1.0`; `templates/design.md` = `1.3.0`; `templates/tasks.md` = `1.3.0`; `templates/product.md`/`tech.md`/`structure.md` vẫn `1.0.0`
- [x] `CHANGELOG.md` có entry `## [3.0.0]` mới nhất, đủ 3 mục Changed/Added/Removed theo design.md § 6.1
- [x] Không có thay đổi nào trong `dict/`

### Non-Functional (từ requirements.md § Non-Functional Requirements)

- [x] Toàn bộ nội dung mới/sửa trong `source/skills/aidlc-workflow/` viết bằng tiếng Việt
- [x] Tên file/thư mục mới dùng kebab-case
- [x] Mọi file trong Spec_Templates/Steering_Templates/Skill_Manifest bị đổi nội dung đã tăng version đúng quy tắc semver

---

## Notes

<!-- Notes / Deviations log -->


<!--
Agent ghi vào đây nếu:
- Gặp vấn đề khi triển khai — nội dung design.md không feasible, conflict với file hiện có
- Phải làm khác so với design.md — ghi rõ lý do
- Phát hiện scope creep (đụng tới dict/ hoặc skill khác) — ghi lại và KHÔNG thực hiện, chờ confirm
- Câu hỏi cần clarify với dev trước khi tiếp tục

Format:
[YYYY-MM-DD] [TASK-X.Y] [DEVIATION / ISSUE / QUESTION]: [Mô tả]
-->

| Ngày       | Task     | Loại      | Mô tả                                                                                                                                                                                                                    |
| ---------- | -------- | --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2026-08-14 | Task 7   | DEVIATION | Subtask 7.1/7.2 (Property 2/Property 1) không đánh dấu optional `*` dù là "property test" — khác với convention PBT thông thường, vì đây là verification bắt buộc duy nhất cho Requirement 8/9 (không có test infra khác, xem NFR "Không yêu cầu hạ tầng" của requirements.md), không phải test có thể skip cho MVP. |

---

## Task Dependency Graph

```json
{
  "waves": [
    { "id": 0, "tasks": ["1.1", "1.2", "1.3", "1.4", "1.5", "1.6", "1.7"] },
    { "id": 1, "tasks": ["2.1", "3.2", "4.1", "5.2"] },
    { "id": 2, "tasks": ["2.2", "3.1", "5.1"] },
    { "id": 3, "tasks": ["2.3", "3.3", "5.3"] },
    { "id": 4, "tasks": ["2.4", "3.4"] },
    { "id": 5, "tasks": ["6.1", "6.2", "6.3", "6.4", "6.5"] },
    { "id": 6, "tasks": ["7.1", "7.2", "7.3", "7.4"] }
  ]
}
```
