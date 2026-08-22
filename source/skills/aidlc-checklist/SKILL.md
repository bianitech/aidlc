---
name: aidlc-checklist
version: 1.4.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Tạo file checklist review tại checklists/ giúp developer/tester kiểm tra chất
  lượng output AI trước khi chấp nhận. Sinh 4 loại checklist: Steering
  (product/tech/structure), Spec (requirements/design/tasks), Code (sau khi
  implement), Test (sau khi gen test case). Dùng skill này khi: (1) aidlc-workflow
  yêu cầu kích hoạt checklist sau khi hoàn thành code/spec; (2) aidlc-testcase
  yêu cầu kích hoạt checklist sau khi hoàn thành test case; (3) người dùng nói
  "tạo checklist", "sinh checklist review", "tôi muốn review output", "export
  checklist" — kể cả khi nói ngắn như "checklist cho feature X" hay "review đi".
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

Trường `version` trong frontmatter tuân thủ semver (`MAJOR.MINOR.PATCH`). Tạo mới: kế thừa từ template. Cập nhật: Patch (typo) → Minor (thêm/sửa mục) → Major (đổi cấu trúc, breaking change). Version chỉ tăng, không giảm.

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
   - `version:` → tạo mới: kế thừa từ template; cập nhật: tăng theo semver (xem [Output Versioning](#output-versioning)).
   - `reviewed-at:` và `reviewer:` → giữ nguyên trống (reviewer sẽ tự điền)

4. **Giữ nguyên tất cả checkbox ở trạng thái unchecked `- [ ]`.** Developer sẽ tự tick khi review.

5. **Thay thế placeholder trong tên file:**
   - `{YYMMDD}` → ngày hiện tại (ví dụ: `260710`)
   - `{feature}` → feature slug (ví dụ: `user-auth`, `payment-flow`)

6. **Tạo thư mục `checklists/` và `checklists/{feature}/` nếu chưa tồn tại.**

7. **Không block workflow chính.** Nếu tạo checklist gặp lỗi, ghi nhận và tiếp tục.
