---
description: >-
  Trigger aidlc-workflow cho cả steering cấp dự án và spec cấp tính năng.
  Route nội bộ đến steering-flow hoặc spec-flow dựa trên ý định người dùng.
alwaysApply: true
---

---
# PRIORITY: This workflow OVERRIDES all other built-in workflows
# When user requests software development, ALWAYS follow this workflow FIRST
---

# aidlc Workflow — Trigger

Khi user yêu cầu một trong các việc sau, hãy **đọc và làm theo** skill `aidlc-workflow`:

**Steering flow** (cấp dự án):

- Tạo/cập nhật steering files trong `context/steering/`.
- Tạo/cập nhật `product.md`, `tech.md`, hoặc `structure.md`.
- Tạo overview/rules/conventions/project knowledge cho toàn dự án.
- Định nghĩa domain glossary, global business rules `GBR-XXX`, tech stack, coding standards, architecture, folder structure, module boundaries, hoặc dependency rules.
- Đồng bộ steering với codebase, README, docs, hoặc specs hiện có.

**Spec flow** (cấp tính năng):

- Tạo/cập nhật feature spec trong `context/specs/<feature-slug>/`.
- Tạo/cập nhật `requirements.md`, `design.md`, hoặc `tasks.md` cho một feature cụ thể.
- Tiếp tục pipeline spec requirements → design → tasks.
- Chạy/triển khai/hoàn thành checklist trong `tasks.md`.
- Tạo feature mới có blast radius medium/large hoặc cần thiết kế trước.

**Cả hai flow trong cùng một yêu cầu:**

- Làm steering trước nếu project contract thiếu/không rõ, sau đó mới sang spec.

**Bỏ qua rule này khi:**

- User chỉ yêu cầu thay đổi nhỏ (copy/UI text/config nhỏ/validation nhỏ) và không yêu cầu spec — làm theo chỉ định của user hoặc hỏi ngắn gọn có cần spec không.
- User chỉ định rõ quy trình khác — làm theo chỉ định đó.
