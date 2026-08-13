# Changelog

Ghi lại các thay đổi đáng chú ý của skill `aidlc-srs`, bắt đầu từ version hiện tại (`version` trong frontmatter `SKILL.md`). Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/), version theo [Semantic Versioning](https://semver.org/).

## [1.0.0]

### Added

- Skill sinh tài liệu SRS (Software Requirements Specification) theo template chuẩn hoá, áp dụng cho mọi domain.
- Flow con hỗ trợ elicit yêu cầu, mô hình hoá dữ liệu và NFR: `elicit-flow.md`, `data-model-flow.md`, `nfr-flow.md`.
- Script `scripts/generate_doc.py` hỗ trợ sinh tài liệu SRS từ template.

### Fixed

- Sửa lỗi nhỏ trong `scripts/generate_doc.py` và cập nhật `templates/srs.md`.
