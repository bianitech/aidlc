# Changelog

Ghi lại các thay đổi đáng chú ý của skill `aidlc-workflow`, bắt đầu từ version hiện tại (`version` trong frontmatter `SKILL.md`). Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/), version theo [Semantic Versioning](https://semver.org/).

## [1.2.0]

### Added

- Quality Gate sau khi coding: agent tự chấm code theo `references/code-checklist.md`, sửa đến khi toàn bộ checklist pass rồi mới báo hoàn thành, sau đó kích hoạt skill `aidlc-checklist` để sinh checklist review.
- Cơ chế reference tài liệu upstream (SRS từ skill `aidlc-srs` / Basic Design đã approved) trong `requirements.md` qua cú pháp `{SRC}:{ID} (ref)`, tránh rewrite lại nội dung đã review.

### Changed

- `design.md` / `tasks.md`: tách rõ 3 tầng verify không lặp nội dung — Verify (mỗi subtask), Checkpoint (mỗi task group, xác nhận code đã viết xong/chạy được), Final Verification Checklist (xác nhận hành vi thật của toàn bộ feature). Error case tại Section 3/4 chỉ reference Error Code từ Section 6 (single source of truth).
- Quy ước truy vết đổi từ `FR-XXX` sang `US-XXX` khi liên kết `design.md` với requirements.
- Đổi tên field frontmatter trong template và file output: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
