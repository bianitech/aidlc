# Changelog

Ghi lại các thay đổi đáng chú ý của skill `aidlc-spec`, bắt đầu từ version hiện tại (`version` trong frontmatter `SKILL.md`). Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/), version theo [Semantic Versioning](https://semver.org/).

## [2.1.0] — Uppercase output filenames + fix generate_doc unknown tables

### Changed

- **Output filenames đổi sang uppercase:** `srs.md` → `SRS.md`, `bd.md` → `BD.md`, `srs.docx` → `SRS.docx`, `bd.docx` → `BD.docx`. Cập nhật xuyên suốt SKILL.md, srs-flow.md, bd-flow.md, templates và README.

### Fixed

- **`generate_doc.py` — convert markdown table không xác định trước:**
  - Tách `ITEM_ID_PATTERN` thành hằng số module-level để dùng chung.
  - Thêm hàm `extract_non_item_lines()` — lọc ra nội dung ngoài item có cấu trúc (markdown table tự do, đoạn văn...).
  - Strategy 1 (`render_section_with_items`): sau khi render item table, cũng render nội dung sau items (post_text) qua `render_plain_lines`.
  - Strategy 2: sau khi render item table cho subsection, cũng render non-item lines trong cùng subsection.
  - `render_plain_lines`: thêm xử lý code block (` ``` `), bỏ qua mermaid diagram, render code block khác dạng Consolas.

---

## [2.0.0] — Rename aidlc-srs → aidlc-spec, thêm BD workflow

### Added

- **BD workflow (`bd-flow.md`):** Quy trình tạo Basic Design 3-bước với quality gates. BD map 1:1 với SRS, output tại `docs/specs/{spec-name}/bd.md`.
- **BD template (`templates/bd.md`):** Template chuẩn hóa 10 sections: System Architecture, Module Decomposition (optional), Process Flow, Data Design, Interface Design (optional), Transaction Design, Error Handling, Security Solution (optional), Non-functional Solution (optional), Risk & Open Issues.
- **BD ID convention:** `BD-IF-NN`, `BD-RISK-NN`, `BD-OI-NN` — tách biệt với SRS IDs.
- **Routing logic trong SKILL.md:** Tự động detect SRS mode vs BD mode từ yêu cầu user.

### Changed

- **Rename skill:** `aidlc-srs` → `aidlc-spec` (phản ánh scope mở rộng sang cả BD).
- **SKILL.md tái cấu trúc thành orchestrator:** Giữ shared conventions (ID convention, Requirement Language, output location, DOCX export). Logic SRS chuyển sang `srs-flow.md`.
- **SRS workflow chuyển sang `srs-flow.md`:** Tách khỏi SKILL.md để giữ orchestrator gọn. Nội dung giữ nguyên, chỉ cập nhật paths.
- **Output location đổi sang `docs/specs/`:** Từ `docs/srs/{spec-name}/` → `docs/specs/{spec-name}/` để chứa cả SRS và BD trong cùng thư mục.
- **Extended flows chuyển vào `references/srs-extended-flows/`:** `elicit-flow.md`, `data-model-flow.md`, `nfr-flow.md` từ root thư mục → `references/srs-extended-flows/`.
- **Rename `references/examples.md` → `references/srs-examples.md`:** Phân biệt với BD examples (tương lai).

---

## [1.6.0]

### Changed

- **Tách examples ra file riêng:** Chuyển toàn bộ phần "Ví dụ — Good vs Bad" (~130 dòng) sang `references/examples.md`. SKILL.md chỉ giữ link tham chiếu ngắn gọn.

## [1.5.0]

### Changed

- **Description mở rộng:** Bổ sung trigger cases — update SRS đã có, sửa FR/BR/UI, cung cấp wireframe/mockup để đặc tả.
- **Nén STEP 0 và STEP 1:** Loại bỏ phần lặp lại với `elicit-flow.md`.
- **Nhóm Red Flags theo category:** Chia 3 nhóm A/B/C (Quy trình / Nội dung / File & ID).
- **Renumber Quality Gates:** Đánh số liên tục 1–25.
- **Forward reference cho Mode Edit.**

## [1.4.0]

### Fixed

- **Wireframe HTML — chỉ copy `_marked.html`:** Sửa quy trình inject để AI ghi đè lên file gốc.
- **UI Component ID tuần tự:** Thêm rule bắt buộc gán theo document order, 1 lượt duy nhất.

## [1.3.0]

### Changed

- **UI Component — Granularity rule:** Sub-element của card/list item phải là UI-NN riêng biệt.
- **UI Component — Format field:** Làm rõ Format chỉ mô tả format dữ liệu, không chứa CSS style.

## [1.2.0]

### Added

- Tính năng đánh dấu UI Component ID vào wireframe.
- Script `scripts/mark_component_ids.py`.
- Wireframe auto-copy vào output dir.

## [1.0.0]

### Added

- Skill sinh tài liệu SRS theo template chuẩn hoá.
- Flow con hỗ trợ: `elicit-flow.md`, `data-model-flow.md`, `nfr-flow.md`.
- Script `scripts/generate_doc.py`.
