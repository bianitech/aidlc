---
description: Trigger aidlc-checklist to create review checklist files after steering, spec, or code generation
alwaysApply: true
---

# aidlc Checklist — Trigger

Sau khi hoàn thành một trong các hành động sau, hãy **đọc skill `aidlc-checklist`** và tạo file checklist tương ứng:

## Khi nào tạo checklist

1. **Steering** — Sau khi tạo hoặc cập nhật bất kỳ file nào trong `context/steering/` hoặc `.kiro/steering/` (product.md, tech.md, structure.md):
   → Tạo `checklists/steering-{YYMMDD}.md`

2. **Spec** — Sau khi tạo hoặc cập nhật bất kỳ file nào trong `context/specs/<slug>/` hoặc `.kiro/specs/<slug>/` (requirements.md, design.md, tasks.md):
   → Tạo `checklists/spec-{slug}-{YYMMDD}.md`

3. **Code** — Sau khi implement code theo `context/specs/<slug>/tasks.md` hoặc `.kiro/specs/<slug>/tasks.md` (thực thi task, đánh dấu checkbox):
   → Tạo `checklists/code-{slug}-{YYMMDD}.md`

## Quy tắc thực hiện

- Tạo checklist là **bước cuối cùng** trước khi trình kết quả cho user review.
- Dùng template từ skill `aidlc-checklist` — không tự sáng tạo thêm mục.
- `{YYMMDD}` = ngày hiện tại (ví dụ: `260710` cho 10/07/2026).
- `{slug}` = feature slug từ tên thư mục spec.
- Tạo thư mục `checklists/` nếu chưa tồn tại.
- Nếu tạo checklist gặp lỗi, ghi nhận và tiếp tục — không block quy trình chính.

## Áp dụng cho mọi IDE/agent

Rule này áp dụng bất kể quy trình steering/spec được thực hiện qua skill riêng hay tích hợp sẵn trong IDE. Trigger dựa trên **hành động tạo/sửa file thực tế**:
- Các IDE dùng skill (Claude, Cursor, Codex): `context/steering/`, `context/specs/`
- Kiro (tích hợp sẵn): `.kiro/steering/`, `.kiro/specs/`
