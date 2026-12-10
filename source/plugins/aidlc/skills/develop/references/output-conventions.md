# Quy ước Output — Frontmatter & Versioning

## 1. YAML Frontmatter bắt buộc

Mỗi file phải có **YAML frontmatter** ở đầu file (trước title):

```markdown
---
name: {tên output, kebab-case}
version: {version từ template}
description: {Tóm tắt 1 câu}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# {Tên file}
```

- **name**: tên output, format kebab-case, theo pattern có sẵn trong template (ví dụ: `requirements-user-auth`, `design-payment-flow`)
- **version**: xử lý theo case:
  - **Tạo mới (create):** kế thừa nguyên giá trị `version` từ template tại thời điểm sinh (giúp truy vết template version nào đã được dùng). Không tự thay đổi.
  - **Cập nhật (update):** tăng version theo quy tắc semver tại mục [Output Versioning](#2-output-versioning-semver). Version chỉ tăng, không giảm.
- **description**: mô tả ngắn 1 câu phạm vi/mục đích output cụ thể này — không lặp lại nội dung section đầu tiên trong file (ví dụ: "Requirements cho chức năng đăng ký tài khoản")
- **based-on**: đường dẫn đến tài liệu nguồn hoặc URL liên quan. Nếu user viết yêu cầu trực tiếp trong prompt → dùng giá trị `user prompt`
- **author**: tên user, xác định theo thứ tự ưu tiên:
  1. `git config user.name` (nếu có trong workspace)
  2. OS username (`whoami` / `$USER`)
  3. Tên user từ context/prompt của AI assistant (fallback cuối)
- **created-at**: ngày tạo file, AI tự điền theo ngày hiện tại (format `YYYY-MM-DD`)
- **reviewer**: để trống, reviewer sẽ tự điền tên
- **reviewed-at**: để trống, reviewer sẽ tự điền ngày review
- **status**: vòng đời của artifact:
  - `draft` — mặc định khi tạo mới
  - `reviewed` — sau khi user self-review hoàn thành
  - `approved` — sau khi user peer-review xác nhận artifact
- **pointers** (chỉ khi tài liệu xuyên project): danh sách file trỏ, đặt sau `status` — xem `shared/conventions.md` § Tài liệu xuyên project. Tài liệu một project không có field này.

**Ngoại lệ — file trỏ (`ref_*.md`):** frontmatter chỉ có `name` và `ref` (luôn là list) theo `templates/ref.md`; không có version, status.

## 2. Output Versioning (semver)

Mỗi file output có trường `version` trong YAML frontmatter, tuân thủ Semantic Versioning (semver):

```
version: MAJOR.MINOR.PATCH
```

**Xử lý `version` theo case:**

- **Tạo mới (create):** kế thừa nguyên giá trị `version` từ template tại thời điểm sinh (giúp truy vết template version nào đã được dùng). Không tự thay đổi.
- **Cập nhật (update) file output đã tồn tại:** tăng `version` trong frontmatter theo mức độ thay đổi nội dung:

| Loại thay đổi | Tăng | Ví dụ |
| --- | --- | --- |
| Sửa lỗi chính tả, typo, formatting nhỏ | **Patch** (`x.y.Z`) | `1.0.0` → `1.0.1` |
| Thêm/sửa section, thay đổi logic hướng dẫn, thêm tính năng mới | **Minor** (`x.Y.0`) | `1.0.1` → `1.1.0` |
| Thay đổi cấu trúc lớn, đổi format output, breaking change khiến file cũ không tương thích | **Major** (`X.0.0`) | `1.1.0` → `2.0.0` |

- Version chỉ tăng, không giảm.
