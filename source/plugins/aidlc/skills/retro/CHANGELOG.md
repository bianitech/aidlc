# Changelog

Ghi lại các thay đổi đáng chú ý của skill `aidlc-retro`. Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/), version theo [Semantic Versioning](https://semver.org/).

## [1.1.0]

### Added

- **Retro log vi phạm steering** (`references/log.md`): Stop hook báo sửa code khi phiên chưa đọc steering → ghi issue `skill: steering-rule`, `root_cause: not-followed`, không cần user sửa, để thống kê mức độ vi phạm.

## [1.0.0]

### Added

- **Ghi retro log** (`references/log.md`): Stop hook tự gọi khi user sửa output của skill aidlc. Ghi im lặng vào `{retro_dir}/{date}-{session}.yml`, mỗi issue có `root_cause` (`project-pref` / `skill-gap` / `not-followed` / `one-off`), `target` và `status`.
- **Phản ánh** (`/aidlc:retro`): đọc issue `status: new`, cập nhật `{perspective_dir}`, ghi feedback cho plugin owner vào `{retro_dir}/feedback.md` (đã ẩn dữ liệu dự án), đánh dấu `applied` / `skipped` để không quét lại.
