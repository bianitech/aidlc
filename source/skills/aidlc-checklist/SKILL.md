---
name: aidlc-checklist
version: 1.2.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Tạo file checklist review vào thư mục checklists khi AI agent tạo steering
  files, spec files, implement code, hoặc tạo test cases.
  Checklist giúp developer kiểm tra chất lượng output trước khi chấp nhận.
---

# aidlc checklist (tạo checklist review)

## Mục đích

Tạo file checklist tương ứng để developer tự review trước khi chấp nhận output do AI sinh ra (steering, spec, code, hoặc test cases).

## Vị trí lưu checklist

```
checklists/
├── steering-{YYMMDD}.md              # Review steering files (ở root)
└── {feature}/
    ├── spec-{YYMMDD}.md             # Review spec files
    ├── code-{YYMMDD}.md             # Review code implementation
    └── test-{YYMMDD}.md             # Review test cases (từ aidlc-testcase)
```

- Thư mục `checklists/` nằm ở **workspace root**.
- Checklist cho **Spec, Code, Test case** lưu theo feature: `checklists/{feature}/`.
- Checklist cho **Steering** lưu trực tiếp ở `checklists/` (không theo feature).
- `{YYMMDD}` = ngày hiện tại, format 2 chữ số (ví dụ: `260710` cho ngày 10/07/2026).
- `{feature}` = feature slug (chữ thường, nối gạch ngang), khớp với tên thư mục spec.

## Loại checklist và template

| Loại | File output | Template dùng |
|------|-------------|---------------|
| Steering | `checklists/steering-{YYMMDD}.md` | `templates/steering-{YYMMDD}.md` trong thư mục skill này |
| Spec | `checklists/{feature}/spec-{YYMMDD}.md` | `templates/spec-{YYMMDD}.md` trong thư mục skill này |
| Code | `checklists/{feature}/code-{YYMMDD}.md` | `templates/code-{YYMMDD}.md` trong thư mục skill này |
| Test | `checklists/{feature}/test-{YYMMDD}.md` | `templates/test-{YYMMDD}.md` trong thư mục skill này |

## Output Versioning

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
| Thêm/sửa mục checklist, thay đổi logic kiểm tra, thêm section mới | **Minor** (`x.Y.0`) | `1.0.1` → `1.1.0` |
| Thay đổi cấu trúc lớn, đổi format output, breaking change khiến checklist cũ không tương thích | **Major** (`X.0.0`) | `1.1.0` → `2.0.0` |

- Version chỉ tăng, không giảm.

## Quy tắc thực hiện

1. **Thời điểm tạo checklist:**
   - **Steering, Spec:** Tạo checklist **ngay khi file đầu tiên** của loại đó được tạo. Không đợi hoàn thành toàn bộ output.
   - **Code, Test:** Tạo checklist **sau khi hoàn thành** toàn bộ output chính. Checklist là bước cuối cùng trước khi trình kết quả cho người dùng review.

2. **Một file checklist cho mỗi lần thực hiện trong ngày.** Nếu cùng ngày chạy lại cho cùng feature, ghi đè file cũ (cùng tên).

3. **Copy nguyên văn từ template — không chỉnh sửa nội dung.** Đọc file template tương ứng trong thư mục `templates/` (đường dẫn tương đối từ SKILL.md):
   - `./templates/steering-{YYMMDD}.md`
   - `./templates/spec-{YYMMDD}.md`
   - `./templates/code-{YYMMDD}.md`
   - `./templates/test-{YYMMDD}.md`

   Copy toàn bộ nội dung template vào file output. Không thêm, bớt, hoặc sửa bất kỳ mục nào.

   **Ngoại lệ duy nhất:** Thay thế metadata trong frontmatter bằng giá trị thực:
   - `{tên chức năng}` trong title → tên feature/chức năng đang thực hiện
   - `{tên ..., kebab-case}` trong `name:` → tên output, format kebab-case, theo pattern có sẵn trong template (ví dụ: `checklist-code-user-auth`)
   - `{Tóm tắt 1 câu ...}` trong `description:` → mô tả ngắn 1 câu phạm vi/mục đích output cụ thể này (ví dụ: "Review code implementation cho chức năng đăng ký user")
   - `{Đường dẫn tài liệu / URL}` trong `based-on:` → đường dẫn file output chính hoặc URL liên quan
   - `{YYYY-MM-DD}` trong `created-at:` → ngày hiện tại (format `YYYY-MM-DD`)
   - `{username}` trong `author:` → tên user, xác định theo thứ tự ưu tiên:
     1. `git config user.name` (nếu có trong workspace)
     2. OS username (`whoami` / `$USER`)
     3. Tên user từ context/prompt của AI assistant (fallback cuối)
   - `version:` → xử lý theo case:
     - **Tạo mới (create):** kế thừa nguyên giá trị `version` từ template tại thời điểm sinh. Không tự thay đổi.
     - **Cập nhật (update):** tăng version theo quy tắc semver tại mục [Output Versioning](#output-versioning). Version chỉ tăng, không giảm.
   - `reviewed-at:` và `reviewer:` → giữ nguyên trống (reviewer sẽ tự điền)

4. **Giữ nguyên tất cả checkbox ở trạng thái unchecked `- [ ]`.** Developer sẽ tự tick khi review.

5. **Thay thế placeholder trong tên file:**
   - `{YYMMDD}` → ngày hiện tại (ví dụ: `260710`)
   - `{feature}` → feature slug (ví dụ: `user-auth`, `payment-flow`)

6. **Tạo thư mục `checklists/` và `checklists/{feature}/` nếu chưa tồn tại.**

7. **Không block workflow chính.** Nếu tạo checklist gặp lỗi, ghi nhận và tiếp tục.
