# Changelog

## [5.5.0]

### Added

- **Góc nhìn và người đọc:** `srs-flow.md` (STEP 0) và `bd-flow.md` (§ Tư duy tạo BD) thêm chỉ dẫn viết ở góc nhìn của ai, người đọc chính (BrSE, khách hàng, leader) và phụ, họ dùng để làm gì, đã biết gì, và quy tắc viết để dễ dịch. `templates/SRS.md`, `templates/BD.md` thêm dòng "Đối tượng đọc: BrSE, khách hàng, leader" dưới tiêu đề.

## [5.4.2]

### Fixed

- **`references/srs-extended-flows/elicit-flow.md`:** đổi tên skill cũ `aidlc-spec` → `aidlc:spec`.

## [5.4.1]

### Changed

- **Đổi tên file dùng chung `shared/config.md` → `shared/conventions.md`** (file chứa cả config, cấu trúc thư mục spec và quy tắc perspective, không chỉ config). Nội dung không đổi.

## [5.4.0] — SRS đặc tả theo màn hình

### Changed

- **`templates/SRS.md` — Mục 3 "UI Specification" → "Screen Specification":** đặc tả theo từng màn hình, mỗi wireframe một sub-section `3.N WF-NN` theo thứ tự Wireframe → UI Components → Functional Requirements của màn hình đó. UI-NN, FR-NN đánh liên tục xuyên suốt các màn hình. Không có wireframe → vẫn tách sub-section theo màn hình; FR không gắn màn hình → sub-section "Xử lý chung".
- **Bỏ bảng Validations (`VAL-NN`):** gộp vào cột `Validation` của UI Components, mỗi rule một dòng `{Trigger}: {Condition} → ERR-xxx`.
- **Error Messages thành Mục 4**, đặt sau toàn bộ FR. Số mục giữ nguyên 7 (NFR, Appendix, Open Questions vẫn là 5, 6, 7).
- `srs-flow.md`, `SKILL.md` (ID Convention), `br-fr-guidelines.md`, `srs-examples.md`, `data-model-flow.md`, `elicit-flow.md`, `wireframe-marking-flow.md` cập nhật theo. Mode Edit: SRS cấu trúc cũ giữ nguyên, chỉ chuyển khi user yêu cầu.
- **Bỏ 1.3 Product Perspective và 1.4 Product Functions** (trùng với 1.2 Scope / Impact, 1.6 Navigation và danh sách FR). 1.2 Scope / Impact nhận thêm: chức năng lớn (không liệt kê case/sub-step) và hệ thống/module liên quan. Đánh số lại: Definitions 1.3, Navigation 1.4, Access Control 1.5, References 1.6. Traceability STEP 2 / GATE 2 / RG-03 rút còn Customer Request → Scope → BR → màn hình (UI → FR); checklist 18d đổi thành "Scope granularity".

### Fixed

- **`scripts/export_doc.py` — kích thước ảnh:** ảnh luôn nhúng rộng cố định 24cm nên tràn ô bảng. Giờ ảnh rộng 100% container (giữ tỉ lệ): trong bảng = độ rộng cột trừ padding ô, ngoài bảng = độ rộng vùng in của trang (26.7cm). Ảnh cao quá trang thì thu nhỏ theo chiều cao (ngoài bảng ≤ 18cm, trong bảng ≤ 16.5cm chừa chỗ hàng header). Cột `Reference / Image` (hoặc `Image`) rộng 12cm để wireframe đọc được.

## [5.3.3]

### Changed

- **Đổi tên tham chiếu skill `aidlc:workflow` → `aidlc:develop`.**

## [5.3.2]

### Fixed

- **`srs-flow.md` — NFR:** Anti-rationalization từng yêu cầu inject `general.md` dù không có yêu cầu NFR, mâu thuẫn STEP 3 Mục 5 ("chỉ viết khi có yêu cầu cụ thể hoặc domain bắt buộc"). Giữ STEP 3; Anti-rationalization và § Domain Knowledge chỉ inject NFR mặc định khi SRS có Mục 5 (`references/domains/INDEX.md` cập nhật theo).
- **`srs-flow.md` — mục không áp dụng:** Anti-rationalization từng yêu cầu ghi N/A, mâu thuẫn STEP 3 (1.4, Mục 6 được bỏ). Giờ: mục bắt buộc phải có, mục optional được bỏ.
- **`srs-flow.md` — điều kiện kích hoạt `data-model-flow.md`:** hai nơi ghi hai điều kiện khác nhau; chỉ giữ ở STEP 1A, bảng Flow Files bổ trợ trỏ về đó.

## [5.3.1]

### Fixed

- **`srs-flow.md`:** "8 mục" → "7 mục" (sơ đồ Workflow, STEP 3, GATE 3, Red Flags, checklist #19) cho khớp `templates/SRS.md` (7 mục cấp `##`; con số 8 là số tiểu mục của § 1 Overview).

## [5.3.0] — Quy trình tổng ở SKILL.md, luồng SRS → BD, neo wireframe marking

### Added

- **`SKILL.md` — § Quy trình (bước 0–4)**, cùng khuôn với skill `review`: Routing → chạy flow tới GATE duyệt → SRS → BD → xuất DOCX → thông báo.
- **Luồng SRS → BD:** yêu cầu cả SRS và BD, hoặc BD khi chưa có `SRS.md` → viết SRS trước, user duyệt (GATE 4) mới chạy `bd-flow.md`. Trước đây routing đưa thẳng vào BD rồi `bd-flow.md` dừng vì thiếu SRS.
- **Luồng chỉ xuất DOCX:** file `.md` đã có → xuất luôn, không chạy lại flow.
- **Bước 4 — Thông báo kết quả:** path file, OQ/Open Issue còn mở, gợi ý bước tiếp (BD, `aidlc:testcase`, `aidlc:workflow`).

### Changed

- **`SKILL.md` — Routing:** thay danh sách 3 quy tắc (quy tắc 1 và 2 trùng nhau) bằng bảng 4 dòng, dừng ở dòng khớp đầu tiên.
- **`SKILL.md` — Xuất DOCX → bước 3:** chỉ xuất sau khi `.md` đã được duyệt; sửa `.md` sau khi xuất → xuất lại.
- **`srs-flow.md`:** § Workflow đặt ngay sau xác định mode và Phạm vi; các section nguyên tắc chuyển xuống dưới. Bỏ heading `## Quy tắc viết BR và FR` nằm chen giữa STEP 2 và STEP 3 (làm STEP 3–4 rơi ra ngoài § Workflow) — câu trỏ tới `br-fr-guidelines.md` chuyển vào đầu STEP 3.
- **`srs-flow.md` — wireframe marking:** gắn vào STEP 3, Mục 3: chạy `wireframe-marking-flow.md` ngay sau khi gán WF-ID, trước khi lập bảng UI Components. Trước đây chỉ có điều kiện kích hoạt, không gắn vào bước nào.
- **`bd-flow.md`:** § Workflow đặt ngay sau xác định mode (Red Flags chuyển xuống sau). Thiếu `SRS.md` → quay về Routing (luồng SRS → BD) thay vì chỉ dừng.
- **README:** cập nhật Workflow tóm tắt (SRS 5 bước, quy trình tổng).

## [5.2.0] — Mode Edit đầy đủ, gộp checklist trùng lặp, bỏ `srs-perspectives.md`

### Changed

- **`srs-flow.md` — Mode Edit:** viết lại thành 7 bước, mỗi bước một việc: đọc context (SRS + perspective + `br-fr-guidelines.md`) → xác định thay đổi → phân tích impact (thêm requirement mới → chạy STEP 1B + STEP 2 cho phần thêm) → sửa → kiểm tra bằng § Checklist chất lượng → tăng version → trình user + GATE duyệt. Gộp "Quy tắc Edit" vào các bước.
- **`srs-flow.md` — một lượt kiểm tra duy nhất:** GATE 3 chỉ còn là điều kiện "đã sinh đủ 8 mục"; STEP 4 chạy § Checklist chất lượng (Nội dung + Output) thay vì danh sách 11 mục lặp lại Nhóm 4. Xoá Nhóm 1/Nhóm 2 (trùng GATE 0–2 và phần kiểm tra outline ở STEP 2). Nhóm 4 bỏ #25–#28 (trùng #16, #18a/18b, RG-03/RG-06, #10/#14 của Nhóm 3).
- **`srs-flow.md` — điều hướng:** đưa "Tự động xác định mode" lên đầu file. Bỏ "Quy tắc bổ sung #4" (trùng phần xác định mode).
- **`bd-flow.md`:** "Workflow — 3 bước" → "4 bước" (STEP 0–3). GATE 2 chỉ còn là điều kiện "đã sinh đủ section"; checklist STEP 3 là nguồn duy nhất, bổ sung #31–#33 (SRS coverage, BD-ID format, `srs-ref`) từ bảng chi tiết. Xoá "BD Quality Gates — Chi tiết". Mode Edit viết lại 7 bước cùng khuôn với SRS (thêm đọc perspective, kiểm tra theo checklist STEP 3, tăng version, GATE duyệt).
- **`SKILL.md`:** bỏ chỉ dẫn đọc perspective chung (trùng với bước cụ thể trong từng flow), thay bằng ghi chú trỏ về flow file.
- **`references/br-fr-guidelines.md`:** trỏ tham chiếu sang `srs-flow.md` § Quy tắc chuyển đổi khi reverse-engineering; checklist §6 dùng trong STEP 4 và Mode Edit.

### Removed

- **`references/srs-perspectives.md`:** 27 mục gần như đã có trong `srs-flow.md` (Nguyên tắc cốt lõi, bảng chuyển đổi, 8 bước, Red Flags B, STEP 0, STEP 1A) và `br-fr-guidelines.md` §3.4; §25 (đánh số lại ID) mâu thuẫn với Mode Edit (giữ nguyên ID). Phần chưa có được chuyển vào `srs-flow.md`: thêm ví dụ thuật ngữ kỹ thuật và điều kiện giữ thuật ngữ, "(có thể điều chỉnh)" cho giá trị cấu hình, Source chỉ ghi tên đủ để truy vết, phân biệt SRS mô tả behavior hiện tại hay requirement mục tiêu.

---

## [5.1.0] — Tách hướng dẫn BR/FR, BR = ràng buộc nghiệp vụ, single source cho giá trị nghiệp vụ

### Added

- **`references/br-fr-guidelines.md` (mới):** Nguồn duy nhất về BR/FR — định nghĩa BR (chính sách/ràng buộc) vs FR (hành vi hệ thống), overlap hợp lệ ≠ duplication, đơn vị BR/FR, yêu cầu scope/condition/boundary/exception cho BR, cấu trúc FR, quy tắc một nơi định nghĩa cho mỗi giá trị nghiệp vụ, tham chiếu một chiều FR → BR, ngôn ngữ requirement, checklist BR-C/FR-C/CS.

### Changed

- **`srs-flow.md`:** Thay section "Quy tắc Business Rules — Grouping" bằng tham chiếu tới `br-fr-guidelines.md`. STEP 1B tách ràng buộc nghiệp vụ thành BR (group chỉ là capability → không có BR). STEP 2, GATE 2, G2-02, G2-04 bỏ quy tắc "1 group → 1 BR". Mục 2, Mục 4 của STEP 3 rút gọn, trỏ tới guidelines. Gate 10 → BR/FR checklist, gate 11 không còn yêu cầu BR testable từ UI, gate 14 → Consistency, gộp 18g vào checklist (18h → 18g), gộp RG-02/03/09/10 vào checklist (đánh số lại RG-01 → RG-06), gate 28 → BR/FR audit. Ma trận phân vùng và quy tắc tham chiếu: BR giữ giá trị nghiệp vụ, tham chiếu một chiều, không sinh traceability matrix. Thêm red flag BR mô tả hệ thống/UI và FR chép giá trị BR; thêm 3 entry anti-rationalization; Mode Edit rà VAL/ERR khi đổi giá trị nghiệp vụ.
- **`templates/SRS.md`:** Comment hướng dẫn BR/FR theo định nghĩa mới, thay ví dụ BR capability bằng ví dụ ràng buộc có boundary.
- **`references/srs-examples.md`:** Sửa ví dụ BR chứa hành vi UI/hệ thống (BR-001, BR-005 → UI Behavior, BR-010 → FR, BR-011 → chính sách lưu giữ); thêm cặp BR + FR tham chiếu.
- **`SKILL.md`:** Bảng Requirement Language — bỏ "nên/có thể" làm mức requirement hợp lệ; chưa chắc chắn → `[ASSUMPTION]` + OQ.

---

## [5.0.0] — Chuyển vào plugin `aidlc`, cấu trúc thư mục spec dùng chung

### Changed

- **BREAKING — Chuyển vào plugin `aidlc`:** skill đổi tên `aidlc-spec` → `spec`, nằm tại `source/plugins/aidlc/skills/spec/`, gọi bằng `/aidlc:spec`.
- **BREAKING — Key config:** `aidlc-spec.specs_dir` → `specs_dir` (key phẳng, dùng chung cho mọi skill trong plugin). Mặc định giữ nguyên `docs/specs`.
- **Đọc config:** dùng file chung `../../shared/config.md` thay cho phần đọc `aidlc.config.yml` viết riêng trong skill.
- **Biến đường dẫn:** `{specs_dir}/{spec-name}/` → `{spec_dir}/`; `{spec-name}` → `{spec}` trong toàn bộ SKILL.md, flow file, reference và template.
- **Phạm vi ghi:** SRS, BD, `wireframes/` là tài liệu dùng chung cho mọi team ở tầng spec; skill không ghi vào `testcases/` và `details/` (thuộc skill testcase và workflow).
- **`README.md`:** cây output dùng `{specs_dir}/{spec}/`, thêm `wireframes/`; sửa tên template `srs.md`/`bd.md` → `SRS.md`/`BD.md` cho đúng file thật.

### Added

- **Perspective:** đọc `{perspective_dir}/SRS.md` cuối STEP 0 của SRS flow và `{perspective_dir}/BD.md` ở STEP 0 của BD flow (nếu có); không lấy perspective làm nguồn BR/FR.

---

## [4.0.0] — SRS flow Requirement-Centric: Customer Request, Scope/Impact, BR Grouping, Single Source of Truth

### Changed

- **`srs-flow.md` — Nguyên tắc cốt lõi:** Thêm nguyên tắc "SRS có luồng đọc" — SRS không phải tập hợp bảng độc lập mà là đặc tả có mạch từ Customer Request → Scope → Functions → BR → UI → FR. Thêm sơ đồ luồng đọc chuẩn.
- **`srs-flow.md` — Workflow 4 bước → 5 bước (STEP 0–4):**
  - STEP 0: Bổ sung xác định Customer Request và tạo Requirement Candidates list.
  - STEP 1: Mở rộng thành "Brainstorm, Clarify & Requirement Consolidation". Thêm STEP 1B — Requirement Consolidation bắt buộc trước khi viết BR (gom nhóm requirement candidates thành groups, output nội bộ là bảng Requirement Group).
  - STEP 2 (mới): SRS Flow Design — xây dựng outline SRS và traceability map sơ bộ trước khi viết.
  - STEP 3 (cũ là STEP 2): Generate SRS — cập nhật theo cấu trúc 8 mục mới.
  - STEP 4 (cũ là STEP 3): Verify & Review — thêm checks 9-11 (Requirement Grouping, Content Ownership, Flow Coherence).
- **`srs-flow.md` — Mục STEP 3 Generate SRS:** Cập nhật từ 7 mục → 8 mục. Thêm mô tả chi tiết cho 1.1 Customer Request và 1.2 Scope/Impact; đánh số lại 1.1 Product Perspective → 1.3, 1.2 Product Functions → 1.4, 1.3 Definitions → 1.5, 1.4 Navigation → 1.6, 1.5 Access Control → 1.7, 1.6 References → 1.8.
- **`srs-flow.md` — Section mới "Quy tắc Business Rules — Grouping":** Thêm toàn bộ bộ quy tắc BR Grouping: đơn vị của 1 BR, điều kiện tạo BR riêng, bảng phân biệt BR vs FR, ví dụ Good/Bad với setting Public On/Off.
- **`srs-flow.md` — Section mới "Phân vùng nội dung — Single Source of Truth":** Thêm nguyên tắc mỗi thông tin có một vị trí chính trong SRS, ma trận phân vùng 13 loại nội dung, quy tắc tham chiếu ID.
- **`srs-flow.md` — Quality Gates:** Thêm tiêu chí 5a, 5b vào Nhóm 1 (Customer Request xác định, Requirement Consolidation hoàn tất). Thêm RG-01 đến RG-10 vào Nhóm 2 (requirement grouping, BR không bị tách, section ownership, flow coherence, low-tech readable). Thêm tiêu chí 27, 28 vào Nhóm 3.
- **`srs-flow.md` — Red Flags B:** Thêm 5 vi phạm mới liên quan đến BR tách không cần thiết, bỏ qua Requirement Grouping, lặp nội dung giữa section, thông tin hỗ trợ đặt sai section, FR chi tiết đặt vào Product Functions.
- **`srs-flow.md` — Anti-rationalization:** Thêm 5 entry mới: "Có 3 option nên phải có 3 BR", "Mỗi case quan trọng phải có BR riêng", "Không cần Customer Request", "Có thể lặp lại BR ở FR", "Outline STEP 2 mất thời gian".
- **`templates/SRS.md`:** Cập nhật cấu trúc template từ 7 mục → 8 mục. Thêm section 1.1 Customer Request (với hướng dẫn viết) và 1.2 Scope/Impact; đánh số lại các subsection 1.3–1.8; cập nhật comment mô tả trong mục Business Rules.

---

## [3.3.0] — Làm rõ tiêu chí Business Rules: BR tổng quát, không gắn chặt với FR/event cụ thể

### Changed

- **`srs-flow.md` — STEP 2 Mục 2 Business Rules:** Thêm 3 nguyên tắc viết BR: (1) BR phải tổng quát — áp dụng cho nhiều FR/flow; logic chỉ dùng trong 1 FR thì đưa vào FR đó. (2) BR không chứa trigger, event, case chi tiết của FR — những nội dung đó thuộc FR; FR chỉ refer BR để thể hiện tuân thủ nguyên tắc. (3) FR phải đủ rõ để đọc độc lập, không chỉ ghi "xử lý theo BR-xxx".
- **`srs-flow.md` — Red Flags B:** Thêm 4 vi phạm mới: BR gắn chặt với event/UI/FR đơn lẻ; BR liệt kê toàn bộ case FR hoặc chứa trigger cụ thể; tạo BR chỉ để có mã reference; FR chỉ ghi "xử lý theo BR-xxx" mà không mô tả case.
- **`srs-flow.md` — Quality Gates Nhóm 2:** Thêm tiêu chí `18h` — BR generality: mỗi BR áp dụng được cho nhiều FR/flow, không chứa trigger/case FR, FR đủ rõ để đọc độc lập.
- **`srs-flow.md` — Anti-rationalization:** Thêm 3 entry mới về BR scope và FR self-sufficiency.

---

## [3.2.0] — Làm rõ quy tắc Product Functions, Definitions, Screen Flow, Appendix trong SRS flow

### Changed

- **`srs-flow.md` — STEP 2 Mục 1 Overview:**
  - **Product Functions:** Mô tả chi tiết: chỉ liệt kê chức năng lớn, không liệt kê sub-step/case riêng lẻ; cho phép bỏ mục nếu Product Perspective đã đủ và không có nội dung mới.
  - **Definitions:** Mô tả chi tiết: chỉ định nghĩa thuật ngữ/keyword cần giải thích; không đưa business logic/FR/validation vào; giữ nguyên keyword từ input; chỉ tạo khi thực sự cần.
  - **Navigation / Screen Flow:** Làm rõ Screen Flow chỉ mô tả navigation giữa screens/pages, không mô tả UI interaction bên trong màn hình.
- **`srs-flow.md` — STEP 2 Mục 6 Appendix:** Thay thế quy tắc "luôn có mục này" bằng nguyên tắc non-redundancy: chỉ chứa thông tin bổ sung thực sự cần thiết, không lặp lại FR/BR đã đủ trong section chính; không bắt buộc có nội dung.
- **`srs-flow.md` — Red Flags B:** Thêm 4 vi phạm mới: Definitions chứa business logic/FR/validation; Definitions tự ý đổi tên keyword; Screen Flow mô tả UI interaction thay vì navigation; Screen Flow duplicate nội dung UI > Behavior.
- **`srs-flow.md` — Quality Gates Nhóm 2:** Thêm 4 tiêu chí mới (18d–18g): Product Functions scope, Definitions purity, Screen Flow scope, Appendix non-redundancy.

---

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
- Script `scripts/mark_html.py`.
- Wireframe auto-copy vào output dir.

## [1.0.0]

### Added

- Skill sinh tài liệu SRS theo template chuẩn hoá.
- Flow con hỗ trợ: `elicit-flow.md`, `data-model-flow.md`, `nfr-flow.md`.
- Script `scripts/generate_doc.py`.
