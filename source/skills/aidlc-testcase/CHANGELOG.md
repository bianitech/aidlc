# Changelog

Ghi lại các thay đổi đáng chú ý của skill `aidlc-testcase`, bắt đầu từ version hiện tại (`version` trong frontmatter `SKILL.md`). Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/), version theo [Semantic Versioning](https://semver.org/).

## [1.2.0]

### Added

- Trường `Category` (phân loại test case đa cấp, phân cách bằng `>`) cho mỗi test case, kèm quy tắc gán, sắp xếp và hiển thị theo nhóm trong output.
- Hỗ trợ sinh Excel theo template tuỳ chỉnh qua `scripts/generate_excel_from_template.py`, cùng hướng dẫn tạo template tại `docs/excel-template-guide.md`.
- Tô màu nền tự động cho cột Priority (P0–P3) trong file Excel xuất ra.

### Changed

- Đổi tên section bắt buộc `Quy ước & Thuật ngữ` → `Conventions & Terminology`.
- Đổi tên field frontmatter trong template và file output: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
