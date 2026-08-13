# Changelog

Ghi lại các thay đổi đáng chú ý của skill `aidlc-checklist`, bắt đầu từ version hiện tại (`version` trong frontmatter `SKILL.md`). Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/), version theo [Semantic Versioning](https://semver.org/).

## [1.1.0]

### Added

- Semantic Versioning cho template (`version: MAJOR.MINOR.PATCH` trong frontmatter), kèm quy tắc tăng version (patch/minor/major) khi cập nhật nội dung template.

### Changed

- Di chuyển toàn bộ file template vào thư mục `templates/` (thay vì đặt cùng cấp với `SKILL.md`).
- Đổi tên field frontmatter trong template và file output: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
