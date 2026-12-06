---
description: Nâng version và viết CHANGELOG khi sửa plugin aidlc
paths:
  - source/plugins/aidlc/**
  - dict/plugins/aidlc/**
---

# Version và CHANGELOG của plugin aidlc

Sửa nội dung trong `source/plugins/aidlc/` thì làm đủ 3 việc trong cùng lần sửa:

1. Nâng `version` trong frontmatter `skills/<skill>/SKILL.md` của skill bị sửa.
2. Thêm mục vào `skills/<skill>/CHANGELOG.md` của skill đó.
3. Nâng `version` trong `.claude-plugin/plugin.json`.

## Mức nâng (semver)

| Mức | Khi nào |
|---|---|
| MAJOR | Thay đổi phá vỡ tương thích: đổi format output, bỏ hoặc đổi tên file, section, tiêu chí; hành vi cũ không còn |
| MINOR | Thêm tính năng, tiêu chí, file mới mà vẫn tương thích |
| PATCH | Sửa lỗi, chỉnh câu chữ, ví dụ, chỉnh nhỏ một tiêu chí có sẵn |

- Plugin (`0.x`): skill nâng MAJOR hoặc MINOR thì plugin nâng MINOR; skill nâng PATCH thì plugin nâng PATCH. Nhiều skill cùng đổi thì lấy mức cao nhất.
- Sửa `hooks/`, `shared/`: nâng plugin theo bảng trên; ghi CHANGELOG vào skill chịu ảnh hưởng.
- Version hiện tại chưa push lên `origin` thì gộp thay đổi vào mục CHANGELOG đó, không nâng thêm.

## Viết CHANGELOG

- Theo [Keep a Changelog](https://keepachangelog.com/): mục mới đặt trên cùng, heading `## [x.y.z]`, nhóm theo `### Added` / `### Changed` / `### Removed` / `### Fixed`.
- Mỗi dòng: `**tóm tắt in đậm** (file liên quan): mô tả ngắn`. Thay đổi phá vỡ tương thích bắt đầu bằng `**BREAKING — ...**`.
- Không sửa các mục của version cũ.

## Sync sang `dict/`

Sau khi sửa `source/`, sync sang `dict/plugins/aidlc/` bằng skill `content-sync` (CHANGELOG, `SKILL.md`, `plugin.json` dịch sang tiếng Anh). Không sửa `dict/` trực tiếp.
