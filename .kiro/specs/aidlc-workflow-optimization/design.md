# Design Document — Tối ưu Aidlc_Workflow_Skill

## Ghi chú phạm vi tài liệu

Đây là **Optimization_Design_Doc** của chính spec `aidlc-workflow-optimization`. "Sản phẩm" được thiết kế ở đây không phải phần mềm runtime — là nội dung/cấu trúc file markdown của `Aidlc_Workflow_Skill` (`source/skills/aidlc-workflow/`). Vì vậy các section chuẩn của `design.md` được diễn giải lại cho phù hợp:

| Section chuẩn | Diễn giải trong tài liệu này |
| --- | --- |
| Architecture | Cấu trúc file sau khi tối ưu của Aidlc_Workflow_Skill |
| Components and Interfaces | Phân loại nội dung giữ nguyên/loại bỏ/bổ sung cho từng file, và đặc tả nội dung file mới |
| Data Models | Schema của Aidlc_Frontmatter_Format và các quy ước ID truy vết (không đổi) |
| Correctness Properties | **Bỏ qua** — đây là nội dung markdown hướng dẫn, không có input/output có thể property-test; không có hạ tầng build/test (xem `requirements.md` § Non-Functional Requirements) |
| Error Handling | Diễn giải thành "Rủi ro & xung đột khi triển khai tối ưu" |
| Testing Strategy | Diễn giải thành "Chiến lược kiểm tra/validate nội dung" (review thủ công, không phải automated test) |

Tài liệu này **không** đề xuất thay đổi gì trong `dict/` (Requirement 9.4, Out of Scope của `requirements.md`).

---

## Overview

Aidlc_Workflow_Skill hiện có 2 flow (Steering, Spec) gói trong `SKILL.md` (điều hướng + khái niệm chung + cổng chất lượng cross-model), `spec-flow.md`, `steering-flow.md`, `references/code-checklist.md`, và 6 template trong `templates/`.

Việc tối ưu thực hiện theo 3 trục, mỗi trục trace về đúng Requirement của `requirements.md`:

1. **Tái cấu trúc có chọn lọc** Spec Flow (Requirement 1, 2) và rà soát Steering Flow (Requirement 4) dựa trên `requirements-engineering`, `design-documentation`, `task-breakdown`, `create-steering-documents` — chỉ hợp nhất ý tưởng có giá trị mới, không phá vỡ hành vi đã xác nhận.
2. **Chia nhỏ theo single responsibility** (Requirement 3, 5): nội dung dài trong `spec-flow.md`, `steering-flow.md`, và một phần `SKILL.md` được tách sang các file `references/` mới, mỗi file một mối quan tâm. `spec-flow.md`/`steering-flow.md`/`SKILL.md` giữ vai trò điều phối, trỏ đến file chi tiết.
3. **Rà soát bổ sung có chọn lọc** (Requirement 6, 7): so khớp `SKILL.md` với methodology của `spec-driven-development`; đánh giá ý tưởng từ `ai-prompting`, `quality-assurance`, `troubleshooting` — mỗi ý tưởng được quyết định rõ áp dụng/từ chối kèm lý do (§ 4 Decision Log).

Toàn bộ nội dung mượn ý tưởng được viết lại bằng thuật ngữ và văn phong tiếng Việt hiện có của skill (Requirement 8) — không path nào trỏ tới `references/DLC skills/kiro-spec-workflow-skills/`.

---

## Architecture

**Cấu trúc file sau khi tối ưu**

```
source/skills/aidlc-workflow/
├── CHANGELOG.md                          [MODIFIED — thêm entry 3.0.0]
├── README.md                             [KHÔNG ĐỔI]
├── SKILL.md                              [MODIFIED — trim, version 2.0.0 → 3.0.0]
├── spec-flow.md                          [MODIFIED — điều phối, trỏ tới references/]
├── steering-flow.md                      [MODIFIED — điều phối, trỏ tới references/]
├── references/
│   ├── code-checklist.md                 [KHÔNG ĐỔI]
│   ├── output-conventions.md             [MỚI]  — Frontmatter + Output Versioning (tách từ SKILL.md)
│   ├── cross-model-review.md             [MỚI]  — Chi tiết cổng chất lượng cross-model (tách từ SKILL.md)
│   ├── spec-quality-checklist.md         [MỚI]  — Exit criteria theo phase cho spec (Req 1.11, 7.2)
│   ├── ears-patterns.md                  [MỚI]  — Pattern EARS + hướng dẫn edge case (tách từ spec-flow.md, Req 1.11)
│   ├── task-sequencing.md                [MỚI]  — Chiến lược sắp thứ tự task + dependency (Req 1.11)
│   ├── troubleshooting.md                [MỚI]  — Xử lý spec lệch thực tế & task bị block (Req 7.3)
│   └── steering-quality-checklist.md     [MỚI]  — Exit criteria riêng cho product.md/tech.md/structure.md (Req 4.3d, 5)
└── templates/
    ├── requirements.md                   [MODIFIED — thêm 1 dòng trỏ references/ears-patterns.md]
    ├── design.md                         [MODIFIED — decision doc format Bối cảnh/Phương án/Quyết định/Lý do]
    ├── tasks.md                          [MODIFIED — trỏ references/task-sequencing.md, references/troubleshooting.md]
    ├── product.md                        [KHÔNG ĐỔI]
    ├── tech.md                           [KHÔNG ĐỔI]
    └── structure.md                      [KHÔNG ĐỔI]
```

**Không có file/thư mục nào bị xóa khỏi cấu trúc hiện có** — mọi thay đổi là bổ sung (`references/*.md` mới) hoặc trim nội dung tại chỗ (giữ nguyên đường dẫn/tên file). Điều này tuân thủ Requirement 4.1 (Steering_Output_Set không đổi số lượng/tên) và không phá boundary `references/`/`templates/` theo `structure.md` của workspace (Requirement 3.4).


---

## Components and Interfaces

**Phân loại nội dung theo file**

Quy ước ký hiệu: **[GIỮ]** nội dung giữ nguyên (có thể giữ nguyên vị trí hoặc di chuyển nguyên vẹn sang file khác), **[BỎ]** nội dung loại bỏ khỏi vị trí hiện tại (thường vì đã di chuyển — không mất thông tin, chỉ đổi chỗ), **[THÊM]** nội dung hoàn toàn mới.

### 3.1 `SKILL.md` (version 2.0.0 → 3.0.0, xem § 5.2)

| # | Nội dung hiện có | Phân loại | Đích đến | Requirement căn cứ |
| - | ----------------- | --------- | -------- | -------------------- |
| 1 | Frontmatter (`name`, `version`, `license`, `author`, `description`) | [GIỮ] tại chỗ, chỉ đổi `version` | — | NFR Versioning |
| 2 | `## Tổng quan` — pipeline diagram `context/steering/` + `context/specs/` | [GIỮ] tại chỗ | — | Req 6.3 |
| 3 | `## Điều hướng flow` — bảng routing ý định người dùng | [GIỮ] tại chỗ | — | Req 6.1, 6.3 |
| 4 | `### Boundary Contract (Steering ↔ Spec)` — bảng nội dung + Conflict Precedence | [GIỮ] tại chỗ | — | Req 1.4, 6.1, 6.2 |
| 5 | `### Scale theo độ phức tạp` — bảng Small/Medium/Large | [GIỮ] tại chỗ | — | Req 1.5, 6.1 |
| 6 | `### Cổng kiểm duyệt (nguyên tắc chung)` — 1 đoạn ưu tiên gate > boilerplate IDE | [GIỮ] tại chỗ | — | Req 6.1 |
| 7 | `### Quy ước tài liệu` — bullet ngôn ngữ/ID/upstream reference/Open Questions/blockquote/"chỉ steering"/truy vết (không tính block frontmatter YAML) | [GIỮ] tại chỗ, rút ngắn | — | Req 1.4, 1.7, 1.8, 6.1, 6.2 |
| 8 | `### Quy ước tài liệu` — block YAML frontmatter đầy đủ + giải thích từng field (`name`, `version`, `description`, `based-on`, `author`, `created-at`, `reviewer`, `reviewed-at`) | [BỎ] khỏi SKILL.md | `references/output-conventions.md` | Req 1.9, 3.5, 6.2 |
| 9 | `## Cổng chất lượng cross-model` — toàn bộ section (bảng "Khi nào kích hoạt", 4 bước Quy trình gate, prompt template, bảng ghép cặp model, Phương án nhẹ) | [BỎ] chi tiết khỏi SKILL.md, [GIỮ] bảng "Khi nào kích hoạt" dưới dạng rút gọn | `references/cross-model-review.md` (chi tiết); SKILL.md giữ bảng ngắn + 1 câu trỏ file | Req 1.6, 3.5, 6.2 |
| 10 | `## Templates` — danh sách Steering templates / Spec templates | [GIỮ] tại chỗ | — | Req 1.1 (không đổi) |
| 11 | `### Output Versioning` — bảng semver + quy tắc create/update | [BỎ] khỏi SKILL.md | `references/output-conventions.md` | Req 3.5, 6.2, 6.4 (không đổi *cơ chế*, chỉ đổi *vị trí tài liệu hóa*) |
| 12 | `## Checklist nhanh § Soạn thảo Steering` | [BỎ] khỏi SKILL.md | `references/steering-quality-checklist.md` | Req 4.3(d), 5.1, 5.2 |
| 13 | `## Checklist nhanh § Bảo trì Steering` | [BỎ] khỏi SKILL.md | `references/steering-quality-checklist.md` | Req 4.3(d), 5.1, 5.2 |
| 14 | `## Checklist nhanh § Soạn thảo Spec` | [BỎ] khỏi SKILL.md | `references/spec-quality-checklist.md` | Req 3.5, 7.2, 7.4 |
| 15 | `## Checklist nhanh § Triển khai Spec` | [BỎ] khỏi SKILL.md | `references/spec-quality-checklist.md` | Req 3.5, 7.2, 7.4 |
| 16 | *(mới)* `## Checklist nhanh` rút gọn: 1 câu mô tả + con trỏ tới 2 file checklist trên | [THÊM] | tại chỗ trong SKILL.md | Req 3.3, 3.5 |

**Kết quả:** `SKILL.md` sau tối ưu chỉ còn: Tổng quan, Điều hướng flow, Boundary Contract, Conflict Precedence, Scale theo độ phức tạp, Cổng kiểm duyệt (nguyên tắc chung), Quy ước tài liệu (rút gọn + con trỏ), Cổng chất lượng cross-model (bảng ngắn + con trỏ), Templates (danh sách), Checklist nhanh (con trỏ). Đây vẫn là điểm vào duy nhất mô tả điều hướng Spec ↔ Steering (Req 6.3), nhưng độ dài giảm đáng kể vì chi tiết vận hành đã tách ra `references/`.

### 3.2 `spec-flow.md` (không có frontmatter/version riêng — xem § 5.2 vì sao)

| # | Nội dung hiện có | Phân loại | Đích đến | Requirement căn cứ |
| - | ----------------- | --------- | -------- | -------------------- |
| 1 | `## Phạm vi` + Feature slug convention | [GIỮ] tại chỗ | — | Req 1.2 |
| 2 | `## Giai đoạn A` — bảng gating 3 bước + dòng "Ưu tiên tuyệt đối" | [GIỮ] tại chỗ | — | Req 1.2, 1.6 |
| 3 | `### requirements.md` — Mục đích/Template/Đầu vào/Cấu trúc cốt lõi/thứ tự block mỗi requirement | [GIỮ] tại chỗ | — | Req 1.3, 1.7, 1.8 |
| 4 | `### requirements.md` — bảng 5 pattern EARS (Ubiquitous/Event-driven/State-driven/Unwanted event/Optional feature) | [BỎ] khỏi spec-flow.md, [GIỮ] 1 dòng nhắc "xem `references/ears-patterns.md`" | `references/ears-patterns.md` | Req 1.3, 3.1, 3.2, 3.3 |
| 5 | `### requirements.md` — Phạm vi tài liệu / Tiêu chuẩn chất lượng / Truy vết | [GIỮ] tại chỗ | — | Req 1.7, 1.8 |
| 6 | *(mới)* `### requirements.md` — đoạn ngắn: khi yêu cầu high-level thiếu context tối thiểu (persona, stack liên quan, ràng buộc), agent hỏi lại 1 lượt trước khi soạn draft, thay vì đoán | [THÊM] | tại chỗ, cuối subsection `requirements.md` | Req 1.11 (context-first prompting từ `ai-prompting`), Req 7.1, 7.4 |
| 7 | `### design.md` — Mục đích/Template/Tiêu chuẩn chất lượng, dòng "Mọi quyết định kỹ thuật truy vết..." | [GIỮ] tại chỗ | — | Req 1.7, 1.8 |
| 8 | `### tasks.md` — Mục đích/Template/Tiêu chuẩn chất lượng | [GIỮ] tại chỗ | — | Req 1.7, 1.8 |
| 9 | `## Giai đoạn B` — Xác định ngữ cảnh, Đọc spec, Thực thi | [GIỮ] tại chỗ | — | Req 1.10 |
| 10 | `### 4. Quality Gate (sau khi coding)` — toàn bộ 5 bước + kích hoạt `aidlc-checklist` | [GIỮ] tại chỗ, không đổi | — | Req 1.10 (bắt buộc giữ nguyên điều kiện kích hoạt) |
| 11 | `### 5. Kết thúc` | [GIỮ] tại chỗ | — | Req 1.2 |
| 12 | *(mới)* Cuối `## Giai đoạn A`, 1 dòng: "Xem chiến lược sắp thứ tự task tại `references/task-sequencing.md` khi soạn `tasks.md`" | [THÊM] | tại chỗ | Req 1.11, 3.3 |
| 13 | *(mới)* Trong `### tasks.md`, 1 dòng: "Khi task bị block hoặc spec lệch thực tế lúc triển khai, xem `references/troubleshooting.md`" | [THÊM] | tại chỗ, trong `## Giai đoạn B § 3. Thực thi` | Req 7.3, 7.4 |

**Kết quả:** `spec-flow.md` giữ vai trò điều phối — mô tả pipeline, gating, tiêu chuẩn chất lượng cấp cao — và trỏ tới 3 file `references/` mới cho phần chi tiết (EARS patterns, task sequencing, troubleshooting), đúng Req 3.3.

### 3.3 `steering-flow.md`

| # | Nội dung hiện có | Phân loại | Đích đến | Requirement căn cứ |
| - | ----------------- | --------- | -------- | -------------------- |
| 1 | `## Phạm vi` + "Dialect của repo" | [GIỮ] tại chỗ | — | Req 4.6 |
| 2 | `## Phase 0 — Discovery` | [GIỮ] tại chỗ, không đổi | — | Req 4.6 |
| 3 | `## Phase A — Soạn thảo` — bảng gating 3 bước + "Ngoại lệ one-shot draft" | [GIỮ] tại chỗ | — | Req 4.2 |
| 4 | `### product.md` / `### tech.md` / `### structure.md` — Mục đích/Template/Sections mặc định/Tiêu chuẩn chất lượng | [GIỮ] tại chỗ | — | Req 4.1 |
| 5 | *(mọi bước `X.Q — Cổng chất lượng`)* hiện trỏ tới `SKILL.md § Cổng chất lượng cross-model` | [GIỮ] logic, đổi con trỏ | trỏ thêm tới `references/steering-quality-checklist.md` cho self-review, giữ trỏ `references/cross-model-review.md` cho cross-model | Req 4.3(d), 3.5 |
| 6 | `## Phase B — Bảo trì` — 5 bước | [GIỮ] tại chỗ | — | Req 4.6 |

**Kết quả:** `steering-flow.md` không đổi cấu trúc nội dung (Req 4.1, 4.2, 4.6 giữ nguyên nguyên trạng) — thay đổi duy nhất là các bước `X.Q` trỏ thêm tới checklist chuyên biệt cho steering, thay vì chỉ dùng checklist chung với spec. Không thêm/giảm/đổi tên `product.md`/`tech.md`/`structure.md`.

### 3.4 File mới: `references/output-conventions.md`

**Mục đích (single responsibility):** Đặc tả đầy đủ Aidlc_Frontmatter_Format và quy tắc Output Versioning cho mọi file output sinh từ Spec_Templates/Steering_Templates.

**Nguồn nội dung:** Di chuyển nguyên vẹn (viết lại gọn hơn, không đổi ý nghĩa):
- Block YAML frontmatter mẫu + giải thích 8 field (`name`, `version`, `description`, `based-on`, `author`, `created-at`, `status`, `reviewer`, `reviewed-at`) — từ `SKILL.md § Quy ước tài liệu`.
- Bảng Output Versioning (patch/minor/major + ví dụ) — từ `SKILL.md § Output Versioning`.

**Cấu trúc file:**
```
# Quy ước Output — Frontmatter & Versioning

## 1. YAML Frontmatter bắt buộc
  (block mẫu + giải thích từng field, giữ nguyên nội dung gốc)

## 2. Output Versioning (semver)
  (bảng patch/minor/major + ví dụ, giữ nguyên nội dung gốc)
```

**Requirement căn cứ:** 1.9, 3.1, 3.5, 6.2, 6.4 (NFR Versioning).

### 3.5 File mới: `references/cross-model-review.md`

**Mục đích:** Đặc tả đầy đủ quy trình Cổng chất lượng cross-model (self-review, cross-model review, giải quyết issue, công bố kết quả), tách khỏi `SKILL.md` để `SKILL.md` chỉ giữ bảng "khi nào kích hoạt".

**Nguồn nội dung:** Di chuyển nguyên vẹn từ `SKILL.md § Cổng chất lượng cross-model`:
- 4 bước Quy trình gate (Self-Review, Cross-Model Review + prompt template, Giải quyết, Công bố).
- Bảng "Gợi ý ghép cặp model".
- "Phương án nhẹ (single-model)".

**Cấu trúc file:**
```
# Cổng chất lượng Cross-Model — Chi tiết quy trình

## 1. Quy trình gate (4 bước)
## 2. Gợi ý ghép cặp model
## 3. Phương án nhẹ (single-model)
```

Bước 1 (Self-Review) trong file này SHALL trỏ tới `references/spec-quality-checklist.md` (khi review artifact spec) hoặc `references/steering-quality-checklist.md` (khi review artifact steering) thay vì liệt kê lại 5 bullet self-review — tránh trùng nội dung giữa 2 file (nhất quán Req 2.3 "ba tầng verify không lặp nội dung", áp dụng cùng nguyên tắc cho tài liệu quy trình).

**Requirement căn cứ:** 1.6, 3.1, 3.2, 3.5, 6.2.

### 3.6 File mới: `references/spec-quality-checklist.md`

**Mục đích:** Checklist chất lượng cho spec, theo 2 tầng: (1) checklist chung mọi phase (kế thừa 5 bullet self-review hiện có trong `SKILL.md`), (2) exit criteria riêng từng phase Requirements/Design/Tasks — ý tưởng hợp nhất từ `quality-assurance` (Req 7.2), diễn đạt lại bằng thuật ngữ Aidlc (EARS, Boundary_Contract, `GBR-XXX`, `Requirement N`).

**Nguồn nội dung:**
- [GIỮ, di chuyển] 5 bullet self-review từ `SKILL.md § Cổng chất lượng cross-model § Quy trình gate § 1. Self-Review`.
- [GIỮ, di chuyển] `SKILL.md § Checklist nhanh § Soạn thảo Spec` (7 bullet) và `§ Triển khai Spec` (4 bullet).
- [THÊM] 3 khối exit-criteria mới, mỗi khối áp dụng cho đúng 1 phase, diễn đạt theo quyết định Req 7.2 (xem § 4.3 Decision Log).

**Cấu trúc file:**
```
# Checklist chất lượng — Spec Flow

## 1. Self-review chung (mọi phase)
  (5 bullet hiện có: Boundary Contract / ID truy vết / giả định không có bằng chứng /
   nhất quán glossary / không còn placeholder)

## 2. Exit criteria — requirements.md
  - Mỗi acceptance criterion viết theo đúng 1 pattern EARS trong references/ears-patterns.md,
    không bọc code block
  - Component gọi tên đúng Glossary (Section 2 requirements.md hoặc product.md Section 3)
  - Không có requirement mâu thuẫn nhau (rà tay qua toàn bộ Section 4)
  - Nếu có Upstream source: mỗi requirement liên quan có dòng `Rules` trỏ đúng ID gốc,
    không rewrite lại logic đã có ở tài liệu gốc
  - requirements.md không chứa schema/endpoint contract/component tree (thuộc design.md)

## 3. Exit criteria — design.md
  - Mọi quyết định kỹ thuật trace được về Requirement N / GBR-XXX / ID upstream
  - Không có scope vượt quá requirements.md đã approved
  - Error Handling (Section 6) là nguồn duy nhất cho Error Code — Section 3/4 chỉ reference
  - Quyết định quan trọng dùng đúng format Bối cảnh/Phương án/Quyết định/Lý do
    (xem templates/design.md Section 1)

## 4. Exit criteria — tasks.md
  - Mỗi task group có Checkpoint; mỗi subtask có Verify — không lặp nội dung giữa 2 tầng
  - Final Verification Checklist copy đủ acceptance criteria từ requirements.md, không tự diễn giải lại
  - Task được sắp theo đúng dependency (xem references/task-sequencing.md)
  - Không có task ngoài phạm vi design.md đã approved

## 5. Soạn thảo Spec — checklist thao tác
  (7 bullet hiện có, giữ nguyên nội dung)

## 6. Triển khai Spec — checklist thao tác
  (4 bullet hiện có, giữ nguyên nội dung)
```

**Requirement căn cứ:** 3.1, 3.2, 3.5, 7.2, 7.4.

### 3.7 File mới: `references/steering-quality-checklist.md`

**Mục đích:** Checklist chất lượng riêng cho từng steering file (`product.md`, `tech.md`, `structure.md`), tách khỏi checklist chung của spec — quyết định Req 4.3(d) (xem § 4.2 Decision Log).

**Nguồn nội dung:**
- [GIỮ, di chuyển] `SKILL.md § Checklist nhanh § Soạn thảo Steering` (8 bullet) và `§ Bảo trì Steering` (5 bullet).
- [THÊM] 3 khối nhỏ theo từng file steering, diễn đạt lại tiêu chuẩn chất lượng đã có sẵn trong `steering-flow.md § Phase A` (mỗi subsection `product.md`/`tech.md`/`structure.md` đã có dòng "Tiêu chuẩn chất lượng") — gom lại dạng checkbox để dễ tự-check, không tạo tiêu chuẩn mới.

**Cấu trúc file:**
```
# Checklist chất lượng — Steering Flow

## 1. Soạn thảo Steering (thao tác chung)
  (8 bullet hiện có)

## 2. Bảo trì Steering (thao tác chung)
  (5 bullet hiện có)

## 3. Checklist riêng — product.md
  - [ ] Bảng thuật ngữ (Section 3) là chuẩn duy nhất, không mâu thuẫn nội bộ
  - [ ] Entity map (Section 5) chỉ có tên/state/relationship — không có attribute chi tiết
  - [ ] Global business rule (Section 6) áp dụng ≥ 2 feature, có ID GBR-XXX ổn định

## 4. Checklist riêng — tech.md
  - [ ] Mọi ví dụ code là pattern tổng quát, không phải thiết kế 1 feature cụ thể
  - [ ] Forbidden patterns không mâu thuẫn với Coding Standards
  - [ ] Approved Libraries không trùng lặp nhiều lựa chọn cho cùng 1 mục đích

## 5. Checklist riêng — structure.md
  - [ ] Feature scaffolding (Section 10) là placement pattern — không phải implementation plan
  - [ ] Dependency Matrix không có vòng tròn (circular dependency)
  - [ ] File Placement Rules khớp với Directory Structure (Section 2) đã khai báo
```

**Requirement căn cứ:** 4.3(d), 4.4, 5.1, 5.2, 5.3.

### 3.8 File mới: `references/ears-patterns.md`

**Mục đích:** Tách bảng pattern EARS ra khỏi `spec-flow.md`; bổ sung danh sách gợi ý edge case (ý tưởng từ `requirements-engineering`, Req 1.11).

**Nguồn nội dung:**
- [GIỮ, di chuyển] Bảng 5 pattern EARS (Ubiquitous/Event-driven/State-driven/Unwanted event/Optional feature) từ `spec-flow.md § requirements.md`.
- [THÊM] Danh sách gợi ý edge case cần xét khi viết acceptance criteria — diễn đạt lại bằng thuật ngữ Aidlc (không copy nguyên văn `requirements-engineering`): input rỗng/thiếu, giá trị biên (min/max), thao tác thất bại giữa chừng, không có quyền truy cập, nhiều actor tác động đồng thời lên cùng dữ liệu, trạng thái rỗng (danh sách/collection trống).

**Cấu trúc file:**
```
# Pattern EARS & Gợi ý Edge Case

## 1. Bảng pattern EARS
  (bảng 5 pattern hiện có, giữ nguyên)

## 2. Gợi ý edge case khi viết Acceptance Criteria
  Khi soạn requirements.md, với mỗi requirement, cân nhắc thêm criterion (dạng
  `IF ... THEN ... SHALL ...`) cho các trường hợp sau nếu áp dụng — không bắt buộc
  thêm nếu component không có khả năng gặp case đó:
  - Input rỗng, null, hoặc thiếu field bắt buộc
  - Giá trị ở biên (min/max, độ dài tối đa, 0 item / N item)
  - Thao tác thất bại giữa chừng (network lỗi, transaction rollback)
  - Actor không có quyền truy cập thực hiện hành động
  - Nhiều actor cùng tác động lên cùng dữ liệu (concurrent access)
  - Collection/danh sách trống khi hiển thị
```

**Requirement căn cứ:** 1.3, 1.11, 3.1, 3.2, 3.3.

### 3.9 File mới: `references/task-sequencing.md`

**Mục đích:** Tách khối comment "GỢI Ý THỨ TỰ TASK THEO LOẠI DỰ ÁN" ra khỏi `templates/tasks.md`; bổ sung 1 lớp chiến lược sắp thứ tự tổng quát phía trên (ý tưởng từ `task-breakdown`, Req 1.11).

**Nguồn nội dung:**
- [GIỮ, di chuyển] Toàn bộ khối gợi ý thứ tự task theo 6 loại dự án (Backend API, Frontend SPA, SSR, Mobile Flutter, Mobile Native) hiện đang nằm trong comment HTML của `templates/tasks.md`.
- [THÊM] 4 chiến lược sắp thứ tự tổng quát, đặt tên lại bằng tiếng Việt và gắn với khái niệm đã có của Aidlc (Task group / Checkpoint): Ưu tiên nền tảng trước (dựng interface/data layer chung trước khi làm feature), Lát cắt theo feature (làm trọn 1 flow end-to-end trước khi mở rộng), Ưu tiên rủi ro (làm phần bất định/tích hợp phức tạp trước), Kết hợp (mặc định — nền tảng tối thiểu rồi lát cắt feature có giá trị cao nhất trước).

**Cấu trúc file:**
```
# Chiến lược sắp thứ tự Task

## 1. Bốn chiến lược tổng quát
  - Ưu tiên nền tảng trước — dùng khi dự án mới, kiến trúc phức tạp
  - Lát cắt theo feature — dùng khi cần validate sớm, MVP
  - Ưu tiên rủi ro — dùng khi có phần tích hợp/thuật toán chưa chắc chắn
  - Kết hợp (khuyến nghị mặc định) — nền tảng tối thiểu rồi lát cắt feature giá trị cao nhất

## 2. Gợi ý thứ tự Task group theo loại dự án
  (6 khối hiện có: Backend API / Frontend SPA / SSR / Mobile Flutter / Mobile Native,
   giữ nguyên nội dung, chỉ đổi từ dạng comment ẩn sang nội dung hiển thị của file này)
```

`templates/tasks.md` sau khi tách chỉ còn 1 dòng trỏ: "Xem `references/task-sequencing.md` để chọn thứ tự Task group phù hợp loại dự án trước khi soạn Task List."

**Requirement căn cứ:** 1.11, 3.1, 3.2, 3.3.

### 3.10 File mới: `references/troubleshooting.md`

**Mục đích:** Hướng dẫn xử lý khi spec lệch thực tế hoặc task bị block bởi dependency lúc triển khai (Req 7.3) — diễn đạt lại theo mô hình gate/Notes-Deviations đã có của Aidlc, không copy cấu trúc "Option 1/2/3" của `troubleshooting`.

**Cấu trúc file:**
```
# Xử lý khi Spec lệch thực tế / Task bị Block

## 1. Khi phát hiện spec lệch với thực tế lúc triển khai
  Áp dụng theo mức độ lệch, ghi nhận vào bảng "Notes / Deviations" của tasks.md
  (xem templates/tasks.md) trong mọi trường hợp:

  - **Lệch nhỏ** (không đổi acceptance criteria): agent tự điều chỉnh cách implement,
    ghi 1 dòng DEVIATION vào Notes/Deviations kèm lý do, tiếp tục chạy.
  - **Lệch lớn** (giả định trong design.md sai — API không tồn tại, schema khác):
    dừng lại, không tự redesign; báo người dùng, đề xuất quay lại giai đoạn design.md
    để cập nhật rồi mới tiếp tục tasks.md.
  - **Requirements không khả thi** (không thể đạt acceptance criteria với ràng buộc
    hiện tại): dừng lại, không tự hạ tiêu chuẩn; báo người dùng để xác nhận điều chỉnh
    requirements.md trước khi tiếp tục.

## 2. Khi task bị block bởi dependency
  - **Thiếu task tiên quyết do sắp thứ tự sai:** làm task tiên quyết trước, ghi lại
    trong Notes/Deviations, cập nhật thứ tự cho các task tương tự còn lại.
  - **Task quá lớn, một phần bị block:** tách task hiện tại thành các subtask nhỏ hơn
    theo đúng quy tắc "mỗi subtask 1 việc" (xem templates/tasks.md), làm phần không bị
    block trước.
  - **Phụ thuộc vào phần chưa quyết định (thiếu thông tin design):** dừng lại, hỏi
    người dùng — không tự đoán quyết định thiết kế mới ngoài design.md đã approved.
```

`templates/tasks.md § Notes / Deviations` được thêm 1 dòng trỏ tới file này để agent tham khảo trước khi ghi log.

**Requirement căn cứ:** 7.3, 7.4.

---

## Data Models

**Quy ước không đổi & Decision Log**

### 4.1 Aidlc_Frontmatter_Format (không đổi giá trị, chỉ đổi nơi tài liệu hóa)

Schema giữ nguyên 100% so với hiện tại (Requirement 8.3 — không đổi field nếu không xung đột; ở đây không có xung đột nên không đổi):

```yaml
---
name: {kebab-case}
version: {semver}
description: {1 câu}
based-on: {đường dẫn / "user prompt"}
author: {username}
created-at: {YYYY-MM-DD}
status: draft            # chỉ requirements.md có field này theo template hiện tại
reviewer:
reviewed-at:
---
```

Nội dung mô tả field này di chuyển sang `references/output-conventions.md` (§ 3.4). Reference_Skill_Set dùng frontmatter khác (`name`/`description`/`license`/`compatibility`/`metadata`) — **không** được trộn vào Aidlc_Frontmatter_Format (Requirement 1.9, 8.3).

### 4.2 Quy ước truy vết (không đổi)

`Requirement N`, `Requirement N.M`, `GBR-XXX`, ID upstream dạng `{SRC}:{ID}` (VD `SRS:FR-03`) — giữ nguyên 100%, không file mới nào định nghĩa lại các quy ước này; mọi file mới ở § 3 chỉ *sử dụng* quy ước này (Requirement 1.8).

### 4.3 Decision Log — Requirement 4 (ý tưởng từ `create-steering-documents`)

**Decision 4.a — Inclusion mechanism `always`/`fileMatch`/`manual` qua front-matter**

- **Bối cảnh:** `create-steering-documents` dùng front-matter `inclusion: always|fileMatch|manual` để một hệ thống AI (IDE) tự quyết định nạp file steering nào vào context theo file đang mở.
- **Phương án:**
  1. Áp dụng nguyên trạng field `inclusion` vào Aidlc_Frontmatter_Format.
  2. Không áp dụng — giữ nguyên hành vi hiện tại (agent luôn đọc cả 3 file steering ở Phase 0 Discovery của `steering-flow.md`).
- **Quyết định:** Phương án 2 — không áp dụng.
- **Lý do:** Aidlc_Frontmatter_Format hiện tại không có field điều khiển việc nạp file theo IDE; thêm field này xung đột với Requirement 4.4 ("không đổi Aidlc_Frontmatter_Format") trừ khi có bằng chứng cụ thể cần nó. `steering-flow.md § Phase 0` đã quy định agent đọc toàn bộ `context/steering/*.md` trước khi làm việc — hành vi "luôn đọc cả 3 file" đã tương đương `always`, và Aidlc_Workflow_Skill không vận hành qua cơ chế fileMatch của một IDE cụ thể. (Req 4.5)

**Decision 4.b — Phân loại nội dung steering theo loại dự án**

- **Bối cảnh:** `create-steering-documents` gợi ý bộ steering khác nhau theo loại dự án (Frontend/Backend/Full-stack/Library).
- **Phương án:**
  1. Thêm bảng phân loại project type → bộ steering file cần tạo.
  2. Không áp dụng — giữ nguyên bộ 3 file cố định `product.md`/`tech.md`/`structure.md` cho mọi loại dự án.
- **Quyết định:** Phương án 2 — không áp dụng như một cơ chế chọn *số lượng file*; tuy nhiên ý tưởng "nội dung khác theo loại dự án" đã tồn tại sẵn trong `structure.md` Section 0 (Project Type) và các block gợi ý theo project type ở Section 2/6/10 — không cần thêm gì mới.
- **Lý do:** Requirement 4.1 khóa cứng Steering_Output_Set ở 3 file, không đổi tên/số lượng. Áp dụng ý tưởng ở mức "chọn bộ file" sẽ vi phạm AC này. Ý tưởng "nội dung khác theo loại dự án" (mức chi tiết, không phải số file) thì skill đã có sẵn qua `structure.md` Section 0 — không cần bổ sung. (Req 4.5)

**Decision 4.c — Cú pháp file reference `#[[file:path]]`**

- **Bối cảnh:** `create-steering-documents` dùng cú pháp `#[[file:path]]` để steering doc nhúng nội dung file khác (OpenAPI spec, schema...) vào context.
- **Phương án:**
  1. Thêm cú pháp `#[[file:path]]` vào quy ước Steering_Templates.
  2. Không áp dụng.
- **Quyết định:** Phương án 2 — không áp dụng.
- **Lý do:** Cú pháp này gắn với cơ chế nạp context của một nền tảng IDE cụ thể (không đảm bảo agent/nền tảng khác hiểu cú pháp này). Aidlc_Workflow_Skill hiện dùng cách dẫn chiếu bằng đường dẫn thường trong prose (VD "Template: `templates/product.md`") — agent tự đọc file khi cần, không phụ thuộc cú pháp nhúng đặc biệt. Thêm cú pháp mới không có bằng chứng nhu cầu cụ thể từ Requirement 1–8. (Req 4.5)

**Decision 4.d — Quality checklist riêng cho steering**

- **Bối cảnh:** `create-steering-documents` có "Quality Checklist" riêng trước khi hoàn tất steering doc.
- **Phương án:**
  1. Tạo file checklist riêng cho steering, tách khỏi checklist chung với spec.
  2. Không áp dụng — dùng chung checklist với spec.
- **Quyết định:** Phương án 1 — áp dụng, dưới dạng `references/steering-quality-checklist.md` (§ 3.7).
- **Lý do:** Khớp trực tiếp với Requirement 5.2 (mỗi file mới chỉ đảm nhiệm 1 mối quan tâm — "checklist chất lượng riêng cho từng steering file"). Nội dung không copy nguyên văn từ `create-steering-documents`; chỉ gom lại các "Tiêu chuẩn chất lượng" đã có sẵn rải rác trong `steering-flow.md` thành dạng checkbox, cộng với 8+5 bullet đã có trong `SKILL.md § Checklist nhanh` (di chuyển, không đổi nội dung). (Req 4.4, áp dụng mà không đổi Aidlc_Frontmatter_Format, không vi phạm 4.1)

### 4.4 Decision Log — Requirement 6 (rà soát `SKILL.md` theo `spec-driven-development`)

**Decision 6 — Đối chiếu methodology 3 giai đoạn**

- **Bối cảnh:** `spec-driven-development` mô tả methodology 3 giai đoạn Requirements → Design → Tasks với quality checklist theo từng phase và decision documentation pattern — về cấu trúc, khá tương đồng với những gì Aidlc_Workflow_Skill đã làm trong `spec-flow.md`.
- **Phương án:**
  1. Viết lại toàn bộ `SKILL.md` theo khung 3 phase của `spec-driven-development` (đổi cấu trúc lớn).
  2. Giữ cấu trúc điều hướng hiện tại của `SKILL.md` (2 flow: Steering + Spec), chỉ trim nội dung dài sang `references/` và bổ sung nơi thiếu decision-doc pattern.
- **Quyết định:** Phương án 2.
- **Lý do:** `SKILL.md` đã là điểm vào duy nhất cho **cả** Steering và Spec Flow (Requirement 6.3) — nếu viết lại hoàn toàn theo khung 3-phase của `spec-driven-development` (khung này chỉ nói về Spec, không có Steering) sẽ phải nhân bản cấu trúc cho Steering hoặc bỏ sót Steering, cả hai đều vi phạm Requirement 6.3. Việc trim (Phương án 2) đã đạt mục tiêu "dễ theo dõi hơn" mà không cần đổi cấu trúc điều hướng đã ổn định. Phân loại giữ/viết lại/chuyển file cụ thể — xem bảng § 3.1. Cơ chế versioning semver không đổi (Requirement 6.4) — bump version của `SKILL.md` chỉ do đây là breaking structural change đã được NFR Versioning xác nhận trước (2.0.0 → 3.0.0), không phải do nội dung mới từ Requirement 6.

### 4.5 Decision Log — Requirement 7 (rà soát `ai-prompting`, `quality-assurance`, `troubleshooting`)

**Decision 7.a — Prompting strategy từ `ai-prompting`**

- **Bối cảnh:** `ai-prompting` đề xuất 8 chiến lược (context-first, phased interaction, iterative refinement, example-driven, constraint-explicit, role-based, validation-oriented, trade-off exploration) cho bước elicit requirement.
- **Phương án:**
  1. Áp dụng toàn bộ 8 chiến lược thành 1 file `references/prompting-strategies.md` riêng.
  2. Chỉ áp dụng phần trực tiếp giải quyết vấn đề "input high-level thiếu context" đang tồn tại trong `spec-flow.md`/`steering-flow.md` hiện tại (không có hướng dẫn agent hỏi lại khi input quá sơ sài) — dưới dạng 1 đoạn bổ sung tại chỗ, không tạo file mới.
  3. Không áp dụng gì.
- **Quyết định:** Phương án 2.
- **Lý do:** "Phased interaction" đã tồn tại sẵn (Phase A soạn thảo 3 bước có gating của cả 2 flow) — áp dụng lại là dư thừa. "Iterative refinement", "example-driven", "role-based", "trade-off exploration", "validation-oriented" là kỹ năng giao tiếp chung của agent khi trò chuyện với người dùng, không phải quy tắc cần văn bản hóa thành checklist riêng — tạo file riêng cho các ý tưởng này có rủi ro phình to skill mà không tăng giá trị kiểm tra được (không có acceptance criterion nào trong `requirements.md` yêu cầu file riêng cho toàn bộ 8 chiến lược). Chỉ "context-first prompting" giải quyết một khoảng trống cụ thể: quy trình hiện tại giả định input đã đủ persona/stack/ràng buộc mà không có bước kiểm tra — bổ sung 1 đoạn ngắn tại `spec-flow.md § requirements.md` (§ 3.2 mục 6) là đủ, đặt trực tiếp tại điểm dùng thay vì tách file (không đủ nội dung để thành 1 mối quan tâm riêng theo Requirement 3/5). (Req 7.4, 7.5)

**Decision 7.b — Quality checklist theo phase từ `quality-assurance`**

- **Bối cảnh:** `quality-assurance` có "Phase Exit Criteria" riêng cho Requirements/Design/Tasks, chi tiết hơn self-review checklist chung hiện có trong `SKILL.md`.
- **Phương án:**
  1. Giữ nguyên hiện trạng (chỉ 1 checklist self-review chung, không phân theo phase).
  2. Hợp nhất: thêm exit-criteria riêng cho từng phase (Requirements/Design/Tasks) bên cạnh checklist chung.
  3. Thay thế hoàn toàn checklist chung bằng exit-criteria theo phase.
- **Quyết định:** Phương án 2 — hợp nhất.
- **Lý do:** Checklist self-review chung hiện tại (5 bullet: Boundary Contract, ID truy vết, giả định vô căn cứ, glossary, placeholder) là **cross-cutting** — áp dụng đúng cho mọi phase, không có phase nào không cần. Exit-criteria theo phase (VD "requirements.md không chứa schema") là bổ sung có giá trị mới, không trùng 5 bullet đó → giữ cả hai, không thay thế. Được đặt trong `references/spec-quality-checklist.md` (§ 3.6) theo nguyên tắc single responsibility của Requirement 3. Nội dung diễn đạt lại bằng thuật ngữ Aidlc (EARS, `Requirement N`, `GBR-XXX`, Error Handling section) — không copy nguyên văn khung "Completeness/Clarity/Testability" gốc. (Req 7.4)

**Decision 7.c — Hướng dẫn xử lý spec lệch thực tế / task block, từ `troubleshooting`**

- **Bối cảnh:** `troubleshooting` có 8 issue pattern (spec/reality divergence, dependency block, unclear requirement, technical debt, flaky test, performance, integration, scope creep) với resolution option cho từng loại.
- **Phương án:**
  1. Áp dụng đầy đủ 8 issue pattern thành 1 file troubleshooting toàn diện.
  2. Chỉ áp dụng 2 pattern có liên quan trực tiếp đến AC 7.3 của `requirements.md` ("spec lệch thực tế" và "task bị block bởi dependency"), diễn đạt lại ngắn gọn theo cơ chế Notes/Deviations đã có của Aidlc.
  3. Không áp dụng gì — dựa vào "Notes / Deviations" hiện có trong `templates/tasks.md` là đủ.
- **Quyết định:** Phương án 2.
- **Lý do:** Requirement 7.3 chỉ yêu cầu đánh giá khả năng bổ sung hướng dẫn cho *2 tình huống cụ thể* (spec lệch thực tế, task block) — không yêu cầu toàn bộ 8 pattern của `troubleshooting` (5 pattern còn lại: technical debt, flaky test, performance, integration, scope creep là vấn đề thuần kỹ thuật của *code triển khai*, nằm ngoài phạm vi của skill hướng dẫn *quy trình spec* này, và không có Requirement nào trong `requirements.md` yêu cầu). "Notes / Deviations" hiện tại chỉ có bảng ghi log, chưa có hướng dẫn *quyết định khi nào* dừng lại hỏi người dùng vs. tự xử lý tiếp — đây là khoảng trống thực sự cần lấp. File mới `references/troubleshooting.md` (§ 3.10) lấp khoảng trống này, dùng đúng khái niệm đã có (DEVIATION/ISSUE/QUESTION, dừng lại hỏi người dùng khi phá steering/design). (Req 7.4)

---

## Spec_Templates — chi tiết thay đổi (Requirement 2)

Bảng dưới đặc tả rõ cho từng file trong Spec_Templates: section nào giữ, loại, thêm — đáp ứng Requirement 2.1.

### 5.1 `templates/requirements.md`

| Section | Phân loại | Chi tiết | Requirement căn cứ |
| --- | --- | --- | --- |
| Blockquote hướng dẫn agent đầu file | [GIỮ] | Không đổi | Req 2.5 |
| 1. Introduction | [GIỮ] | Không đổi | Req 1.2 |
| 2. Glossary | [GIỮ] | Không đổi | — |
| 3. Scope | [GIỮ] | Không đổi | — |
| 4. Requirements (cấu trúc mỗi requirement, bảng EARS inline trong comment hướng dẫn) | [GIỮ cấu trúc] + [BỎ bảng EARS lặp lại trong comment] | Bảng EARS trong comment hướng dẫn của template hiện đang lặp lại y hệt bảng trong `spec-flow.md`; giữ cấu trúc requirement (Rules/User Story/Acceptance Criteria) tại chỗ, đổi comment hướng dẫn EARS thành 1 dòng trỏ `references/ears-patterns.md` để tránh 2 nơi cùng định nghĩa 1 bảng | Req 1.3, 1.11, 2.1, 2.4 |
| 5. Non-Functional Requirements | [GIỮ] | Không đổi | — |
| 6. External Integrations | [GIỮ] | Không đổi | — |
| 7. Open Questions | [GIỮ] | Không đổi | — |
| Frontmatter | [GIỮ format] + version bump minor (1.0.0 → 1.1.0) | Do đổi comment hướng dẫn (không đổi field) | NFR Versioning |

**Không thêm section mới** vào `requirements.md` — không có Requirement nào trong `requirements.md` của spec này yêu cầu thêm section cho file này (Requirement 9.5 áp dụng: không đề xuất khi không có căn cứ).

### 5.2 `templates/design.md`

| Section | Phân loại | Chi tiết | Requirement căn cứ |
| --- | --- | --- | --- |
| Blockquote hướng dẫn agent đầu file | [GIỮ] | Không đổi | Req 2.5 |
| Meta | [GIỮ] | Không đổi | — |
| 1. Design Overview — bảng "Decisions & trade-offs" (`Quyết định \| Lý do \| Alternatives đã bỏ qua`) | [BỎ format cũ] → [THÊM format mới] | Đổi bảng 3 cột thành format Bối cảnh (Context) / Phương án đã xét (Options) / Quyết định (Decision) / Lý do (Rationale) — 4 mục dạng heading nhỏ thay vì bảng, áp dụng cho *quyết định thiết kế quan trọng* (không áp dụng cho mọi dòng nhỏ). Comment hướng dẫn nêu rõ: chỉ dùng format này khi có ≥ 2 phương án thực sự được cân nhắc; quyết định hiển nhiên (không có phương án khác) vẫn dùng 1 dòng như cũ | Req 2.2 |
| 2–10 (Data Design, API Design, Business Logic, Module/Component Design, Error Handling, Security, Performance, Testing Strategy, Integration Points) | [GIỮ] | Không đổi | — |
| 11. Open Questions | [GIỮ] | Không đổi | — |
| Frontmatter | version bump minor (1.2.0 → 1.3.0) | Do đổi format Section 1 | NFR Versioning |

### 5.3 `templates/tasks.md`

| Section | Phân loại | Chi tiết | Requirement căn cứ |
| --- | --- | --- | --- |
| Blockquote hướng dẫn agent đầu file | [GIỮ] | Không đổi | Req 2.5 |
| Meta, Overview | [GIỮ] | Không đổi | — |
| Task List — comment "HƯỚNG DẪN PHÂN TASK" (3 tầng verify) | [GIỮ] | Không đổi — đây chính là yêu cầu Req 2.3 (đã đáp ứng ở bản hiện tại, không cần sửa) | Req 2.3 |
| Task List — comment "GỢI Ý THỨ TỰ TASK THEO LOẠI DỰ ÁN" (6 khối) | [BỎ khỏi file này] | Di chuyển toàn bộ sang `references/task-sequencing.md` (§ 3.9); thay bằng 1 dòng trỏ file đó | Req 1.11, 3.1, 3.2, 3.3 |
| Task 1–8 mẫu, Checkpoint mẫu | [GIỮ] | Không đổi | — |
| Final Verification Checklist | [GIỮ] | Không đổi | Req 2.3 |
| Notes / Deviations | [GIỮ bảng] + [THÊM 1 dòng] | Thêm 1 dòng trỏ `references/troubleshooting.md` ngay trên bảng ghi log, không đổi cấu trúc bảng | Req 7.3, 7.4 |
| Frontmatter | version bump minor (1.2.0 → 1.3.0) | Do bỏ 1 khối lớn + thêm 1 dòng trỏ | NFR Versioning |

### 5.4 `templates/product.md`, `templates/tech.md`, `templates/structure.md`

**[KHÔNG ĐỔI]** cả 3 file. Không có Requirement nào (1–9) yêu cầu sửa nội dung 3 template này — Requirement 4.1 chỉ khóa *số lượng/tên* của Steering_Output_Set (là file output, không phải template), và không AC nào trong Requirement 4/5 yêu cầu đổi *nội dung* 3 template. Version giữ nguyên `1.0.0`.

---

## Versioning — bảng tổng hợp bump version

| File | Version cũ | Version mới | Loại bump | Lý do |
| --- | --- | --- | --- | --- |
| `SKILL.md` | 2.0.0 | **3.0.0** | Major | Breaking structural change đã xác nhận trong `requirements.md` NFR Versioning — tái cấu trúc Requirement 1–6 |
| `templates/requirements.md` | 1.0.0 | 1.1.0 | Minor | Đổi hướng dẫn nội bộ (comment), không đổi field/section output |
| `templates/design.md` | 1.2.0 | 1.3.0 | Minor | Đổi format Section 1 (decision documentation pattern) |
| `templates/tasks.md` | 1.2.0 | 1.3.0 | Minor | Bỏ 1 khối comment lớn, thêm 1 dòng trỏ reference |
| `templates/product.md` | 1.0.0 | 1.0.0 | — | Không đổi |
| `templates/tech.md` | 1.0.0 | 1.0.0 | — | Không đổi |
| `templates/structure.md` | 1.0.0 | 1.0.0 | — | Không đổi |
| `references/code-checklist.md` | — (không có frontmatter) | — | — | Không đổi |
| `references/output-conventions.md` (mới) | — | — | — | File mới, không có frontmatter riêng (là tài liệu tham chiếu nội bộ skill, không phải output sinh ra cho người dùng cuối — không thuộc phạm vi Aidlc_Frontmatter_Format) |
| `references/cross-model-review.md` (mới) | — | — | — | Tương tự trên |
| `references/spec-quality-checklist.md` (mới) | — | — | — | Tương tự trên |
| `references/steering-quality-checklist.md` (mới) | — | — | — | Tương tự trên |
| `references/ears-patterns.md` (mới) | — | — | — | Tương tự trên |
| `references/task-sequencing.md` (mới) | — | — | — | Tương tự trên |
| `references/troubleshooting.md` (mới) | — | — | — | Tương tự trên |
| `spec-flow.md`, `steering-flow.md` | — (không có frontmatter) | — | — | Hai file này hiện không có YAML frontmatter/version riêng (khác với templates) — giữ nguyên tình trạng đó; thay đổi nội dung được ghi nhận qua `CHANGELOG.md` chung của skill |
| `CHANGELOG.md` | — | — | — | Thêm entry `## [3.0.0]` mô tả toàn bộ thay đổi ở § 6.1 dưới |

**Lưu ý:** Aidlc_Frontmatter_Format (`Skill_Manifest`/`Spec_Templates`/`Steering_Templates`) áp dụng cho *file output người dùng tạo ra khi dùng skill* và cho `SKILL.md` (Skill_Manifest tự nó cũng có version theo NFR Versioning). Các file `references/*.md` (kể cả 7 file mới) là tài liệu nội bộ của skill, giống `references/code-checklist.md` hiện có — không có frontmatter, nhất quán với file tham chiếu đã tồn tại.

### 6.1 Nội dung entry `CHANGELOG.md` § `[3.0.0]` (tóm tắt để triển khai)

```markdown
## [3.0.0]

### Changed
- BREAKING — `SKILL.md` tách phần chi tiết (frontmatter/versioning convention, quy trình
  cross-model review, checklist thao tác) sang các file `references/*.md` mới; SKILL.md chỉ
  giữ vai trò điều hướng + tóm tắt.
- `spec-flow.md` tách bảng pattern EARS và gợi ý thứ tự task sang `references/`.
- `templates/design.md` Section 1 đổi sang decision documentation pattern
  (Bối cảnh/Phương án/Quyết định/Lý do) cho quyết định thiết kế quan trọng.
- `templates/tasks.md` tách khối "gợi ý thứ tự task theo loại dự án" sang
  `references/task-sequencing.md`.

### Added
- `references/output-conventions.md`, `references/cross-model-review.md`,
  `references/spec-quality-checklist.md`, `references/steering-quality-checklist.md`,
  `references/ears-patterns.md`, `references/task-sequencing.md`,
  `references/troubleshooting.md`.
- Hướng dẫn xử lý khi spec lệch thực tế hoặc task bị block bởi dependency
  (`references/troubleshooting.md`), tham chiếu từ `templates/tasks.md` § Notes/Deviations.
- Gợi ý edge case khi viết acceptance criteria (`references/ears-patterns.md`).

### Removed
- Không loại bỏ hành vi nào đã xác nhận — mọi nội dung bị "bỏ" khỏi vị trí cũ đều được
  di chuyển nguyên vẹn sang file `references/` mới (xem design.md của spec
  `aidlc-workflow-optimization` để đối chiếu chi tiết).
```

---

## Tính độc lập (self-contained) — Requirement 8

**Quy tắc bắt buộc khi triển khai (áp dụng cho toàn bộ § 3):**

1. Không file nào trong `source/skills/aidlc-workflow/` (bao gồm 7 file `references/` mới) được chứa chuỗi `references/DLC skills/` hoặc bất kỳ đường dẫn nào trỏ tới `references/DLC skills/kiro-spec-workflow-skills/`. (Req 8.1)
2. Mọi nội dung mượn ý tưởng từ Reference_Skill_Set (đã liệt kê nguồn ở § 3.6, 3.8, 3.9, 3.10, § 4.3–4.5) phải được viết lại bằng tiếng Việt, dùng thuật ngữ Aidlc hiện có (`Requirement N`, `GBR-XXX`, `Boundary_Contract`, EARS, Checkpoint/Verify) — không copy nguyên văn câu chữ tiếng Anh của skill nguồn, không thêm dòng attribution kiểu "theo skill X". (Req 8.2)
3. Khi một ví dụ/tên field mượn ý tưởng xung đột với quy ước hiện có, đổi tên theo quy ước Aidlc chứ không giữ tên gốc — cụ thể đã áp dụng ở Decision 4.a/4.c (§ 4.3): không đưa field `inclusion` hoặc cú pháp `#[[file:path]]` vào vì xung đột với Aidlc_Frontmatter_Format/Boundary_Contract. (Req 8.3)

**Việc kiểm tra tuân thủ 3 quy tắc trên** thuộc về giai đoạn triển khai (tasks.md của spec kế tiếp), không phải nội dung cần "làm" ở giai đoạn design — design.md chỉ đặc tả *quy tắc phải theo*.

---

## Error Handling

**Rủi ro & xung đột khi triển khai tối ưu**

| Rủi ro | Ảnh hưởng | Biện pháp giảm thiểu | Requirement liên quan |
| --- | --- | --- | --- |
| Di chuyển nội dung sang `references/` làm mất ngữ cảnh khi agent chỉ đọc `SKILL.md` mà không theo link | Agent bỏ sót quy tắc (VD frontmatter) khi soạn output | Mỗi vị trí bị cắt trong `SKILL.md`/`spec-flow.md`/`steering-flow.md`/`templates/tasks.md` PHẢI có 1 dòng con trỏ rõ ràng tới file `references/` tương ứng ngay tại vị trí cũ (đã đặc tả cụ thể trong § 3) | Req 3.3, 3.5 |
| Tăng version `SKILL.md` lên major (3.0.0) khiến các skill khác hoặc quy trình sync giả định version cũ bị lệch | Nhầm lẫn khi đối chiếu version giữa `source/` và `dict/` | Ghi rõ trong `CHANGELOG.md` § `[3.0.0]` (đã đặc tả § 6.1); việc đồng bộ sang `dict/` KHÔNG thuộc phạm vi triển khai của spec này (Out of Scope) — chỉ cần đảm bảo `source/` tự nhất quán | Req 9.4, NFR Versioning |
| Quyết định "không áp dụng" ở § 4.3 Decision 4.a–4.c bị hiểu lầm là bỏ sót thay vì cân nhắc có chủ đích | Người review nghi ngờ thiếu sót khi so với Reference_Skill_Set | Mỗi decision "không áp dụng" đều ghi lý do từ chối cụ thể trong § 4 (đáp ứng Req 4.5, 7.5) — không cần Open Question thêm | Req 4.5, 7.5 |
| File `references/` mới quá nhiều (7 file) có thể gây cảm giác "phình to" ngược lại mục tiêu Requirement 3/5 | Trái mục tiêu gốc của Requirement 3/5 | Mỗi file mới được giữ đơn responsibility và có kích thước nhỏ (ước lượng 20–60 dòng mỗi file dựa trên nội dung nguồn ở § 3); tổng dung lượng không đổi nhiều — chỉ tái phân bổ từ 3 file lớn (`SKILL.md`, `spec-flow.md`, `templates/tasks.md`) sang các file nhỏ hơn, đúng định nghĩa single-responsibility | Req 3.2, 5.2 |
| Đổi format Section 1 của `templates/design.md` (bảng → 4 mục Bối cảnh/Phương án/Quyết định/Lý do) có thể không tương thích với design.md cũ đã tồn tại trong các spec khác của workspace | Spec cũ dùng bảng "Decisions & trade-offs" 3 cột không theo format mới | Không hồi tố — thay đổi chỉ áp dụng cho spec MỚI tạo sau khi template cập nhật; spec cũ giữ nguyên, không cần migrate (ngoài phạm vi Requirement 2) | Req 2.2 |

---

## Correctness Properties

`Aidlc_Workflow_Skill` là nội dung markdown hướng dẫn cho AI assistant, không phải phần mềm có input/output runtime — nên không có property theo nghĩa property-based test cổ điển (không có hàm để generate input ngẫu nhiên). Tuy nhiên hai bất biến sau vẫn kiểm tra được một cách tất định (deterministic check qua text search/đọc đối chiếu, thực hiện ở giai đoạn triển khai — xem § Testing Strategy) và được xem là "correctness property" của chính tài liệu thiết kế này:

### Property 1: Traceability closure

Mọi đề xuất thay đổi (mỗi dòng có nhãn [GIỮ]/[BỎ]/[THÊM] trong § Components and Interfaces, § Spec_Templates, và mỗi Decision trong § Data Models) SHALL trace về ít nhất một `Requirement N` (hoặc `Requirement N.M`) tồn tại thật trong `requirements.md`. Không có đề xuất "mồ côi" (không có căn cứ) nào được đưa vào bản triển khai cuối — nếu phát hiện, đề xuất đó phải bị loại bỏ hoặc chuyển vào Open Questions trước khi triển khai.

**Validates: Requirements 9.3, 9.5**

**Verification:** rà soát tất cả cột "Requirement căn cứ" trong § Components and Interfaces / § Spec_Templates; đối chiếu từng ID được nêu có tồn tại trong `requirements.md` (checklist § 9.3).

### Property 2: Self-containment

Không file nào trong `source/skills/aidlc-workflow/` (kể cả các file `references/*.md` mới) chứa chuỗi con trỏ tới `references/DLC skills/kiro-spec-workflow-skills/` sau khi triển khai xong.

**Validates: Requirements 8.1**

**Verification:** `grep -r "DLC skills" source/skills/aidlc-workflow/` và `grep -r "kiro-spec-workflow-skills" source/skills/aidlc-workflow/` đều trả về rỗng (checklist § 9.2).

---

## Testing Strategy

**Chiến lược kiểm tra / validate nội dung**

Vì đây là nội dung markdown thuần, không có build/test runner (NFR "Không yêu cầu hạ tầng" trong `requirements.md`), việc "test" ở đây là **review thủ công có checklist** khi triển khai (tasks.md của spec kế tiếp), không phải automated test / property-based test.

### 9.1 Kiểm tra cấu trúc file (tương đương smoke check)

- [ ] Toàn bộ 7 file mới trong § 3.4–3.10 tồn tại đúng đường dẫn `source/skills/aidlc-workflow/references/`.
- [ ] Không có file/thư mục nào bị xóa khỏi cấu trúc hiện có (đối chiếu § 2).
- [ ] `templates/product.md`, `templates/tech.md`, `templates/structure.md` không bị sửa (diff rỗng).

### 9.2 Kiểm tra tính tự chứa (Requirement 8 — có thể tự động hóa bằng text search khi triển khai)

- [ ] `grep -r "DLC skills" source/skills/aidlc-workflow/` trả về rỗng.
- [ ] `grep -r "kiro-spec-workflow-skills" source/skills/aidlc-workflow/` trả về rỗng.

### 9.3 Kiểm tra truy vết (traceability review)

- [ ] Mỗi dòng "Requirement căn cứ" trong § 3–§ 5 của tài liệu này trỏ đúng tới 1 Requirement/AC tồn tại trong `requirements.md`.
- [ ] Không có đề xuất nào trong § 3–§ 6 thiếu dòng "Requirement căn cứ" (nếu phát hiện thiếu, xem § 10 Open Questions).

### 9.4 Kiểm tra nhất quán nội dung (consistency review, làm ở giai đoạn triển khai)

- [ ] Mỗi vị trí bị cắt nội dung (dấu [BỎ]) trong `SKILL.md`/`spec-flow.md`/`templates/tasks.md` có đúng 1 dòng con trỏ thay thế, không để trống.
- [ ] Nội dung di chuyển sang `references/*.md` khớp 1-1 với nội dung gốc (không rơi rớt bullet nào) — so khớp bằng đọc song song file cũ (trước khi sửa, lấy từ git history) và file `references/` mới.
- [ ] Không file `references/` mới nào chứa nội dung trùng lặp với `references/code-checklist.md` hiện có.

---

## Open Questions

Không có. Mọi ý tưởng từ Reference_Skill_Set không có Requirement N cụ thể làm căn cứ đã được loại bỏ khỏi thiết kế (xem quyết định "không áp dụng" tại § 4.3 Decision 4.a/4.b/4.c) chứ không chuyển vào mục này, vì mỗi quyết định từ chối đều đã có lý do rõ ràng và không cần xác nhận thêm từ người dùng trước khi triển khai (Requirement 9.5).
