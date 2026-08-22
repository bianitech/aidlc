# Changelog

Ghi lại các thay đổi đáng chú ý của skill `aidlc-checklist`, bắt đầu từ version hiện tại (`version` trong frontmatter `SKILL.md`). Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/), version theo [Semantic Versioning](https://semver.org/).

## [1.4.0]

### Changed

- **Description** — Thêm trigger (2): aidlc-testcase kích hoạt tự động sau khi hoàn thành gen test case.

## [1.3.0]

### Changed

- **Description** — Mở rộng trigger keyword và tăng độ "pushy": bổ sung các trường hợp trigger trực tiếp
  từ người dùng ("tạo checklist", "sinh checklist review", "review output"), đồng thời làm rõ rằng
  skill được kích hoạt tự động bởi aidlc-workflow sau khi hoàn thành code/spec.
- **Output Versioning section** (SKILL.md) — Rút gọn thành tóm tắt 2 dòng; bỏ bảng lặp. Nội dung
  đầy đủ đã có trong phần Quy tắc thực hiện Rule 3.
- **Rule 3 (Quy tắc thực hiện)** — Xóa đoạn lặp lại quy tắc version; chỉ giữ hướng dẫn xử lý khi
  tạo mới vs cập nhật (đủ ngắn để không nhầm với Output Versioning section).
- **templates/steering-{YYMMDD}.md** — Sửa sai lệch với aidlc-workflow Boundary Contract:
  - `product.md` section: Xóa mục "tech stack chính" (thuộc `tech.md`) và "cấu trúc thư mục"
    (thuộc `structure.md`); thêm mục kiểm tra glossary, entity map, GBR-XXX đúng với definition
    của aidlc-workflow.
  - `tech.md` section: Bổ sung kiểm tra forbidden patterns và approved libraries.
  - `structure.md` section: Bổ sung kiểm tra placement pattern (không phải implementation plan)
    và no circular dependency.

## [1.2.0]

### Changed

- Mở rộng Rule 3 (Quy tắc thực hiện): thêm danh sách đầy đủ các placeholder cần thay thế trong
  frontmatter (tên, description, based-on, author, created-at, version, reviewer, reviewed-at),
  kèm quy tắc version tạo mới vs cập nhật.
- Bổ sung Rule 5: giải thích rõ format `{YYMMDD}` (2 chữ số mỗi thành phần).
- Bổ sung Rule 7: không block workflow chính nếu tạo checklist gặp lỗi — ghi nhận và tiếp tục.

## [1.1.0]

### Added

- Semantic Versioning cho template (`version: MAJOR.MINOR.PATCH` trong frontmatter), kèm quy tắc tăng version (patch/minor/major) khi cập nhật nội dung template.

### Changed

- Di chuyển toàn bộ file template vào thư mục `templates/` (thay vì đặt cùng cấp với `SKILL.md`).
- Đổi tên field frontmatter trong template và file output: `artifact` → `based-on`, `created at` → `created-at`, `reviewed at` → `reviewed-at`.
