# Changelog

Ghi lại các thay đổi đáng chú ý của skill `aidlc-testcase`, bắt đầu từ version hiện tại (`version` trong frontmatter `SKILL.md`). Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/), version theo [Semantic Versioning](https://semver.org/).

## [6.0.0]

### Changed

- **BREAKING — Đọc file plan Quick Flow theo tên mới** (`SKILL.md`, `README.md`): `plan.md` → `plan_{plan}.md` (skill `develop` 9.0.0). File `plan.md` cũ không còn được đọc.

### Added

- **Tài liệu xuyên project** (`SKILL.md` bước 1, `shared/conventions.md` § Tài liệu xuyên project): detail chỉ có file trỏ `ref_*.md` → đọc `requirements.md` ở detail của tài liệu chính (theo field `ref`).

## [5.3.0]

### Added

- **`references/writing-principles.md` § 0:** bổ sung góc nhìn viết (QA designer, thao tác như người dùng cuối), tester dùng test case để làm gì, và người đọc phụ.

## [5.2.1]

### Changed

- **Đổi tên file dùng chung `shared/config.md` → `shared/conventions.md`** (file chứa cả config, cấu trúc thư mục spec và quy tắc perspective, không chỉ config). Nội dung không đổi.

## [5.2.0]

### Changed

- **Bước 1.1 — `requirements.md` dạng delta:** requirement đánh dấu `Khác {ID}` thắng tài liệu base-on cho detail đó (không coi là mâu thuẫn); base-on không phải SRS/BD → đọc thêm phần base-on trong scope slice. Theo skill `develop` 5.0.0.
- **Đổi tên tham chiếu skill `workflow` → `develop`.**

## [5.1.1]

### Fixed

- **Bước 1.1 — đọc requirement:** làm rõ "theo thứ tự ưu tiên" là đọc mọi nguồn có sẵn, nguồn đứng trước thắng khi mâu thuẫn và ghi vào Open Questions. Trước đây đọc được thành "chỉ đọc nguồn đầu tiên tìm thấy".

## [5.1.0]

### Added

- **§ Workflow — khối Quy trình** ở đầu Workflow, cùng khuôn với skill `review`: bước 0 → 8 và bước U, ghi rõ điểm dừng.
- **Bước 0 — Xác định mode:** bảng chọn Tạo mới / Cập nhật / Chỉ xuất Excel (trước đây rải ở § Phạm vi, Chuẩn bị bước 1 và Excel Export). Chỉ xuất Excel → không đọc lại requirement, không sinh lại test case.
- **Bước 1.2 — Test cho bug vừa fix / CR / plan:** đọc `{detail_dir}/fixbug_*.md`, `cr_*.md`, `plan.md`; lấy hành vi mong đợi (không lấy từ code); sinh TC regression + TC phạm vi ảnh hưởng. Trước đây description kích hoạt cho trường hợp này nhưng Workflow không có nguồn input tương ứng.
- **Bước 8 — Thông báo kết quả:** gộp thông báo của mode Tạo mới và Cập nhật.

### Changed

- **Đánh số:** Chuẩn bị → bước 1; Phase 1–4 → bước 2–5; nhóm 1–8 → 2.1–2.8; "Bước" trong Logic → a/b/c/d; Output → bước 6; Excel Export → bước 7; Cập nhật → bước U (U.5 trỏ về bước 5–8 thay vì tự báo cáo).
- **Thứ tự section:** § Workflow đặt ngay sau Nguyên tắc cốt lõi / 4 phương pháp; Test Case Contract, Traceability, Metadata Header, Output Structure gom vào § Quy tắc tham chiếu.
- **references/*.md, README:** sửa tham chiếu "Phase 4.x" cũ (không còn khớp) sang số bước mới.

## [5.0.0]

### Added

- **§ Cập nhật test case đã có** (trong Workflow) — luồng cập nhật file test case đã tồn tại: đọc bản hiện tại → so sánh requirement → chỉ sinh/sửa/đánh dấu bỏ TC bị ảnh hưởng → giữ TC ID cũ, đánh số tiếp cho TC mới → tăng version theo `references/output-conventions.md`. Giữ execution fields của TC không đổi; reset TC đã sửa về `Not Run`; TC bị bỏ đánh dấu `[REMOVED]` + `Status: Skipped` thay vì xoá; ghi `Added/Updated/Removed in v{version}` vào Notes. File không nằm trong git → hỏi user trước khi ghi đè.

### Changed

- **BREAKING — Output path:** `{spec_dir}/testcases/{name}-{version}.md` → `{spec_dir}/testcases/{name}.md`, sửa trực tiếp khi cập nhật (version chỉ ghi trong frontmatter). Tránh AI/người đọc mở nhầm bản lạc hậu. File Excel giữ tên `{name}-{version}.xlsx` vì là bản chụp gửi tester.
- **File kiểu cũ `{name}-{version}.md`:** chọn bản mới nhất theo semver (so từng phần số, không so chuỗi), đổi tên thành `{name}.md`; bản cũ còn lại chỉ xoá khi user xác nhận.
- **README, `docs/excel-template-guide.md`, docstring 2 script export, `README.md` plugin, rule `aidlc-testcase-trigger`:** cập nhật đường dẫn file markdown.
- **Chuẩn bị bước 1:** file test case đã tồn tại → chuyển sang luồng cập nhật, trừ khi user yêu cầu "tạo lại từ đầu".
- **Output bước 3:** bổ sung test case sau khi user trả lời Open Questions đi theo luồng cập nhật.

## [4.0.0]

### Changed

- **BREAKING — Chuyển vào plugin `aidlc`:** skill đổi tên `aidlc-testcase` → `testcase`, nằm tại `source/plugins/aidlc/skills/testcase/`, gọi bằng `/aidlc:testcase`.
- **BREAKING — Output path:** `docs/test/cases/{spec}/{spec}-{version}.md` → `{spec_dir}/testcases/{name}-{version}.md` (mặc định `docs/specs/{spec}/testcases/`). Test case luôn gắn với một spec; không có spec phù hợp thì tạo mới.
- **Tên file:** `{name}` do tester/agent tự quyết theo yêu cầu — cả spec (mặc định `{spec}`), theo detail, hoặc theo nhóm nghiệp vụ.
- **BREAKING — Perspective:** `{test_dir}/perspective.md` → `{perspective_dir}/testcase.md` (mặc định `docs/perspectives/testcase.md`); đọc ngay trước Phase 1, áp dụng theo `shared/config.md` § Perspective.
- **Thứ tự đọc requirement:** `{spec_dir}/SRS.md` → `{spec_dir}/BD.md` → `{spec_dir}/details/{detail}/requirements.md` → input trực tiếp từ user.
- **Đọc config:** dùng file chung `../../shared/config.md`. Key config phẳng: `specs_dir`, `template_dir`, `perspective_dir`.
- **BREAKING — Template:** `{test_dir}/template.xlsx` → `{template_dir}/testcase.xlsx` (mặc định `docs/templates/`). Thêm `{template_dir}/testcase.md` (tuỳ chọn) để override cấu trúc file test case.
- **`README.md`, `docs/excel-template-guide.md`, docstring 2 script export:** cập nhật đường dẫn ví dụ theo cấu trúc mới; sửa đường dẫn perspective sai trong README.

### Removed

- **Key `cases_dir`, `workflow.specs_dir`, `spec.specs_dir`** — thay bằng `specs_dir` dùng chung.

## [3.1.0]

### Removed

- **Bước kích hoạt `aidlc-checklist`** — xóa bước 4 tự động sinh `checklists/{spec}/test-{YYMMDD}.md` sau khi hoàn thành test case (skill `aidlc-checklist` đã được loại bỏ khỏi bộ công cụ).

## [3.0.0]

### Added

- **Trường `Platform`** (tùy chọn) — xuất hiện trước `Category` trong contract test case; bỏ qua nếu spec không có yêu cầu multi-platform.
- **Group header row trong Excel** — mỗi nhóm test (Navigation, Permission, UI, State/Flow, Logic, Performance, Security, Impact) được chèn một dòng tiêu đề riêng biệt vào bảng test case, nền `#95B3D7`, chữ đen, tên viết HOA.
- **Blank row giữa các sub-section** trong `{conventions}` khi export Excel qua template (Priority, Status, Design Method không còn dính sát nhau).
- **Section `## Open Questions`** — chỉ sinh khi có gap chưa xác nhận; không sinh test case cho requirement còn trong Open Questions.
- **`### Chuẩn bị`** — bước đọc requirement có cấu trúc trước khi sinh test case: xác định spec, đọc requirement theo thứ tự ưu tiên, đọc `perspective.md`, xem mockup, áp dụng Gap Policy.
- **Gap Policy 2 tầng** — gap nhỏ/cô lập → tiếp tục + ghi Open Questions; gap lớn/lan rộng → dừng + hỏi user.

### Changed

- **SKILL.md** viết lại hoàn toàn (3.0.0): workflow 4 phase, 8 nhóm có đánh số rõ ràng (Navigation=1 … Impact=8), section `## Conventions & Terminology` đặt trước `## Test Coverage Strategy`.
- **Output path** đổi sang `docs/test/cases/{spec}/{spec}-{version}.md`; version theo semver; file cũ không tự xóa.
- **`coverage_areas`** trong cả 2 script cập nhật đúng 8 nhóm mới: `Navigation`, `Permission`, `UI`, `State / Flow`, `Logic`, `Performance`, `Security`, `Impact`.
- **`SECTION_SHORTCODES`** rút gọn còn 4 section thực sự được sinh ra: `{requirement_summary}`, `{open_questions}`, `{coverage_strategy}`, `{conventions}`.
- **Priority styling** trong Excel: bỏ tô màu nền cell, chuyển sang tô màu text — P0 đỏ đậm, P1 cam, P2 xanh dương, P3 xám.
- **Ẩn cột thừa** trong `export_xls.py`: sheet Testcases chỉ hiển thị đúng 17 cột field, ẩn các cột trống còn lại.

### Renamed

- `scripts/generate_excel.py` → `scripts/export_xls.py`
- `scripts/generate_excel_from_template.py` → `scripts/export_xls_with_template.py`

## [1.5.0]

### Added

- **Phase 6 bước 5** — Sau khi xuất file test case markdown, tự động kích hoạt skill
  `aidlc-checklist` để sinh `checklists/{spec_name}/test-{YYMMDD}.md` cho developer/tester review.

## [1.4.0]

### Changed

- **Description** — Mở rộng trigger keyword (viết test case, tạo test, sinh test scenario,
  kiểm thử tính năng, QA, test plan, export Excel) và tăng độ "pushy" để giảm undertriggering.
  Thêm ví dụ câu ngắn người dùng hay nói.
- **Deduplication section** (inline SKILL.md) — Rút gọn thành tóm tắt 5 dòng, loại bỏ nội dung
  trùng với `references/deduplication-rules.md`. Nội dung chi tiết và ví dụ vẫn giữ nguyên
  trong reference file.
- **Output Versioning section** — Rút gọn thành 2 dòng, bỏ bảng lặp; quy tắc semver vẫn đầy đủ.

## [1.3.0]

### Added

- Requirement ID format mới cho trường hợp user cung cấp high-level requirement (không có tài liệu, không có mã cố định): AI tự phân rã thành sub-requirement, dùng format `[High-level] > "Feature" > "Sub-requirement"`, ghi rõ trong `Assumptions` đây là sub-requirement do AI phân rã.
- Nguyên tắc granularity cho Category: category phải nhóm được ≥2 test case; không lặp lại nội dung title; mặc định 2 cấp, chỉ dùng cấp 3 khi nhóm cấp 2 có >10 case.

### Changed

- Hướng dẫn gán Category khi test case liên quan nhiều component (cross-category): gán theo **mục đích chính (action under test)** thay vì theo từng input riêng lẻ.
- Thứ tự sắp xếp Category trong output: category con (child) đặt ngay sau category cha (parent).

## [1.2.0]

### Added

- Trường `Category` (phân loại test case đa cấp, phân cách bằng `>`) cho mỗi test case, kèm quy tắc gán, sắp xếp và hiển thị theo nhóm trong output.
- Hỗ trợ sinh Excel theo template tuỳ chỉnh qua `scripts/export_xls_with_template.py`, cùng hướng dẫn tạo template tại `docs/excel-template-guide.md`.
- Tô màu nền tự động cho cột Priority (P0–P3) trong file Excel xuất ra.

### Changed

- Đổi tên section bắt buộc `Quy ước & Thuật ngữ` → `Conventions & Terminology`.
- Đổi tên field frontmatter trong template và file output: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
