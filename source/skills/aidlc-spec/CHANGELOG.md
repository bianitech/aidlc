# Changelog

## [3.0.0] — Viết lại hoàn toàn BD flow theo hướng câu chuyện giải pháp

### Changed

- **Tư duy tạo BD:** Từ "10 technical block độc lập" → "câu chuyện giải pháp": yêu cầu → vấn đề → giải pháp tổng quan → luồng xử lý → thiết kế kỹ thuật → rủi ro.
- **Cấu trúc BD.md:** Từ 10 section kỹ thuật (Architecture, Process Flow, Data Design, Transaction, Error Handling...) → 4 phần theo narrative: I. Tổng quan / II. Giải pháp / III. Design / V. Rủi ro.
- **Transaction, Error Handling, Concurrency:** Chuyển từ chapter độc lập (Section 6, 7) → nằm trong từng flow (4.x.6 Transaction Design, 4.x.7 Error Case). Thông tin liên quan đến flow giờ được đặt gần flow phục vụ nó.
- **Mỗi luồng xử lý (4.x):** Cấu trúc thống nhất: Mục đích → Happy Case → Dữ liệu → API → Batch → Transaction Design → Error Case.
- **Phần I — Tổng quan:** Mới. Tách biệt "công việc cần làm" (theo nghiệp vụ) và "vấn đề/khó khăn" (không có giải pháp). Phần vấn đề là điều kiện — bỏ qua nếu CRUD đơn giản.
- **Phần II.1 — Giải pháp tổng quan:** Nâng tầm thành phần quan trọng nhất đối với khách hàng và BrSE. Gồm Solution Overview diagram, mô tả giải pháp và bảng tổng quan các luồng.
- **Phần II.2 — Nền tảng triển khai:** Thay thế Section 1 (System Architecture) cũ. Trả lời "để giải pháp này chạy được, cần gì?" thay vì chỉ liệt kê technology.
- **Phần III — Design:** Tất cả subsection đều có điều kiện — chỉ tạo khi có nội dung. Không có heading trống.
- **Red Flags:** Cập nhật — thêm vi phạm cấu trúc (trình bày III trước II, tách transaction thành chapter riêng) và vi phạm nội dung (giải pháp lẫn vào phần vấn đề).
- **Quality Gates:** Tái cấu trúc theo 5 nhóm: Structure, Understandability, Solution, Data, Error/Transaction, Clarity, Diagram. Tổng 30 tiêu chí.
- **template/BD.md:** Viết lại hoàn toàn theo cấu trúc I/II/III/V với placeholder rõ ràng và hướng dẫn điều kiện từng section.

---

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
