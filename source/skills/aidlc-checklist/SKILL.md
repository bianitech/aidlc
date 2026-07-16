---
name: aidlc-checklist
version: 1.0.1
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Tạo file checklist review vào thư mục checklists khi AI agent tạo steering
  files, spec files, hoặc implement code. Checklist giúp developer kiểm tra
  chất lượng output trước khi chấp nhận.
---

# aidlc checklist (tạo checklist review)

## Mục đích

Tạo file checklist tương ứng để developer tự review trước khi chấp nhận output do AI sinh ra (steering, spec, hoặc code).

## Vị trí lưu checklist

```
checklists/
├── steering-{YYMMDD}.md      # Review steering files
├── spec-{name}-{YYMMDD}.md   # Review spec files
└── code-{name}-{YYMMDD}.md   # Review code implementation
```

- Thư mục `checklists/` nằm ở **workspace root**.
- `{YYMMDD}` = ngày hiện tại, format 2 chữ số (ví dụ: `260710` cho ngày 10/07/2026).
- `{name}` = feature slug (chữ thường, nối gạch ngang), khớp với tên thư mục spec.

## Loại checklist và template

| Loại | File output | Template dùng |
|------|-------------|---------------|
| Steering | `checklists/steering-{YYMMDD}.md` | `steering-{YYMMDD}.md` trong thư mục skill này |
| Spec | `checklists/spec-{name}-{YYMMDD}.md` | `spec-{name}-{YYMMDD}.md` trong thư mục skill này |
| Code | `checklists/code-{name}-{YYMMDD}.md` | `code-{name}-{YYMMDD}.md` trong thư mục skill này |

## Quy tắc thực hiện

1. **Tạo checklist sau khi hoàn thành output chính.** Checklist là bước cuối cùng trước khi trình kết quả cho người dùng review.

2. **Một file checklist cho mỗi lần thực hiện trong ngày.** Nếu cùng ngày chạy lại cho cùng feature, ghi đè file cũ (cùng tên).

3. **Copy nguyên văn từ template — không chỉnh sửa nội dung.** Đọc file template tương ứng trong cùng thư mục với file SKILL.md này (đường dẫn tương đối từ SKILL.md):
   - `./steering-{YYMMDD}.md`
   - `./spec-{name}-{YYMMDD}.md`
   - `./code-{name}-{YYMMDD}.md`

   Copy toàn bộ nội dung template vào file output. Không thêm, bớt, hoặc sửa bất kỳ mục nào.

   **Ngoại lệ duy nhất:** Thay thế metadata header bằng giá trị thực:
   - `{YYYY-MM-DD}` trong `> Generated:` → ngày hiện tại (format `YYYY-MM-DD`)
   - `{username}` trong `> Author:` → tên user từ user prompt
   - `> Reviewed:` và `> Reviewer:` → giữ nguyên trống (reviewer sẽ tự điền)

4. **Giữ nguyên tất cả checkbox ở trạng thái unchecked `- [ ]`.** Developer sẽ tự tick khi review.

5. **Thay thế placeholder trong tên file:**
   - `{YYMMDD}` → ngày hiện tại (ví dụ: `260710`)
   - `{name}` → feature slug (ví dụ: `user-auth`, `payment-flow`)

6. **Tạo thư mục `checklists/` nếu chưa tồn tại.**

7. **Không block workflow chính.** Nếu tạo checklist gặp lỗi, ghi nhận và tiếp tục.
