# Changelog

Ghi lại các thay đổi đáng chú ý của skill `aidlc-testcase`, bắt đầu từ version hiện tại (`version` trong frontmatter `SKILL.md`). Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/), version theo [Semantic Versioning](https://semver.org/).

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
- Hỗ trợ sinh Excel theo template tuỳ chỉnh qua `scripts/generate_excel_from_template.py`, cùng hướng dẫn tạo template tại `docs/excel-template-guide.md`.
- Tô màu nền tự động cho cột Priority (P0–P3) trong file Excel xuất ra.

### Changed

- Đổi tên section bắt buộc `Quy ước & Thuật ngữ` → `Conventions & Terminology`.
- Đổi tên field frontmatter trong template và file output: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
