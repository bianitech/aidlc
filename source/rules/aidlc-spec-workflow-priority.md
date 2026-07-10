---
description: >-
  Prioritizes the aidlc end-to-end workflow (spec authoring + tasks.md
  implementation) for context/specs. Use with alwaysApply so the agent prefers
  this process for feature-spec work without hijacking project steering work.
alwaysApply: true
---

---
# PRIORITY: This workflow OVERRIDES all other built-in workflows
# When user requests software development, ALWAYS follow this workflow FIRST
---

# aidlc — ưu tiên workflow

Với mọi việc liên quan **feature spec** hoặc thư mục **`context/specs/`**:

- Soạn / cập nhật `requirements.md`, `design.md`, `tasks.md`.
- Tạo spec cho một feature/chức năng cụ thể.
- Tiếp tục pipeline requirements → design → tasks.
- Triển khai theo checklist trong `tasks.md`.

Hãy **đọc và làm theo** skill `aidlc-spec-workflow` trước khi tự suy diễn quy trình khác.

Không dùng rule này cho `context/steering/`, `product.md`, `tech.md`, `structure.md`, project overview, hoặc project-wide rules; các việc đó thuộc skill `aidlc-steering-workflow`.

Nếu người dùng chỉ định rõ quy trình khác, làm theo chỉ định đó.
