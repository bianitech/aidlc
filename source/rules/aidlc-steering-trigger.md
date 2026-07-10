---
description: Trigger aidlc-steering-workflow for project-level steering docs
alwaysApply: true
---

---
# PRIORITY: This workflow OVERRIDES all other built-in workflows
# When user requests software development, ALWAYS follow this workflow FIRST
---

# aidlc Steering Workflow — Trigger

Khi user yêu cầu một trong các việc sau, hãy **đọc và làm theo** skill `aidlc-steering-workflow` trước khi thực hiện:

- Tạo/cập nhật steering files trong `context/steering/`.
- Tạo/cập nhật `product.md`, `tech.md`, hoặc `structure.md`.
- Tạo overview/rules/conventions/project knowledge cho toàn dự án.
- Định nghĩa domain glossary, global business rules `GBR-XXX`, tech stack, coding standards, architecture, folder structure, module boundaries, hoặc dependency rules.
- Đồng bộ steering với codebase, README, docs, hoặc specs hiện có.

Không dùng rule này cho feature-level specs (`context/specs/<feature-slug>/`, `requirements.md`, `design.md`, `tasks.md`); các việc đó thuộc skill `aidlc-spec-workflow`.

Nếu user yêu cầu cả steering và feature spec trong cùng một việc, làm steering trước nếu thiếu/không rõ project contract, sau đó mới dùng `aidlc-spec-workflow` cho feature spec.
