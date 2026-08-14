---
version: 1.0.0
description: Trigger aidlc-checklist to create review checklist files after steering, spec, code generation, or test case generation
alwaysApply: true
---

# aidlc Checklist — Trigger

Sau khi hoàn thành một trong các hành động sau, hãy **đọc skill `aidlc-checklist`** và tạo file checklist tương ứng:

## Khi nào tạo checklist

1. **Steering** — **Ngay khi file steering đầu tiên** trong `context/steering/` được tạo
   → Tạo `checklists/steering-{YYMMDD}.md`

2. **Spec** — **Ngay khi file spec đầu tiên** trong `context/specs/<slug>/` được tạo
   → Tạo `checklists/{slug}/spec-{YYMMDD}.md`

3. **Code** — Sau khi hoàn thành implement code theo `context/specs/<slug>/tasks.md`
   → Tạo `checklists/{slug}/code-{YYMMDD}.md`

4. **Test** — Sau khi hoàn thành sinh test cases bởi skill `aidlc-testcase` hoặc file test case được tạo ở docs/test/cases/
   → Tạo `checklists/{slug}/test-{YYMMDD}.md`

## Quy tắc thực hiện

- **Steering, Spec:** Tạo checklist **ngay khi file đầu tiên** của loại đó được tạo. Không đợi hoàn thành toàn bộ output.
- **Code, Test:** Tạo checklist là **bước cuối cùng** trước khi trình kết quả cho user review.
- Dùng template từ skill `aidlc-checklist` — không tự sáng tạo thêm mục.
- `{YYMMDD}` = ngày hiện tại (ví dụ: `260710` cho 10/07/2026).
- `{slug}` = feature slug từ tên thư mục spec.
- Tạo thư mục `checklists/` và `checklists/{slug}/` nếu chưa tồn tại.
- Nếu tạo checklist gặp lỗi, ghi nhận và tiếp tục — không block quy trình chính.

## Áp dụng cho mọi IDE/agent

Rule này áp dụng bất kể quy trình steering/spec được thực hiện qua skill riêng hay tích hợp sẵn trong IDE. Trigger dựa trên **hành động tạo/sửa file thực tế**:
- Các IDE dùng skill (Claude, Cursor, Codex): `context/steering/`, `context/specs/`
- Kiro (tích hợp sẵn): `.kiro/steering/`, `.kiro/specs/`
