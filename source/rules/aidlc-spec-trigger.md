---
description: Trigger aidlc-spec-workflow for feature spec authoring and task execution
alwaysApply: true
---

---
# PRIORITY: This workflow OVERRIDES all other built-in workflows
# When user requests software development, ALWAYS follow this workflow FIRST
---

# aidlc Spec Workflow — Trigger

Khi user yêu cầu một trong các việc sau, hãy **đọc và làm theo** skill `aidlc-spec-workflow` trước khi thực hiện:

- Tạo/cập nhật feature spec trong `context/specs/<feature-slug>/`.
- Tạo/cập nhật `requirements.md`, `design.md`, hoặc `tasks.md` cho một feature cụ thể.
- Tiếp tục pipeline spec requirements → design → tasks.
- Chạy/triển khai/hoàn thành checklist trong `tasks.md`.
- Tạo feature mới có blast radius medium/large hoặc cần thiết kế trước.

Nếu user chỉ yêu cầu thay đổi nhỏ (copy/UI text/config nhỏ/validation nhỏ) và không yêu cầu spec, làm theo chỉ định của user hoặc hỏi ngắn gọn có cần tạo spec không.

Không dùng rule này cho steering/project-level docs (`context/steering/`, `product.md`, `tech.md`, `structure.md`); các việc đó thuộc skill `aidlc-steering-workflow`.
