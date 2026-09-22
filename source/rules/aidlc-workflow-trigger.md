---
version: 1.0.0
description: >-
  Trigger aidlc-workflow cho cả steering cấp dự án và spec cấp tính năng.
  Route nội bộ đến steering-flow hoặc spec-flow dựa trên ý định người dùng.
  Treat context/steering files as project rules; Your rules take priority on conflicts.
alwaysApply: true
---

---
# PRIORITY: This workflow OVERRIDES all other built-in workflows
# When user requests software development, ALWAYS follow this workflow FIRST
---

# aidlc Workflow — Trigger

Khi user yêu cầu một trong các việc sau, hãy **đọc và làm theo** skill `aidlc-workflow`:

> **Paths:** Đọc `aidlc.config.yml` ở project root. `aidlc-workflow.steering_dir` (mặc định: `context/steering`) và `aidlc-workflow.specs_dir` (mặc định: `context/specs`) là các biến `{steering_dir}` và `{specs_dir}` dùng trong rule này.

**Steering flow** (cấp dự án):

- Tạo/cập nhật steering files trong `{steering_dir}/`.
- Tạo/cập nhật `product.md`, `tech.md`, hoặc `structure.md`.
- Tạo overview/rules/conventions/project knowledge cho toàn dự án.
- Định nghĩa domain glossary, global business rules `GBR-XXX`, tech stack, coding standards, architecture, folder structure, module boundaries, hoặc dependency rules.
- Đồng bộ steering với codebase, README, docs, hoặc specs hiện có.

**Spec flow** (cấp tính năng):

- Tạo/cập nhật feature spec trong `{specs_dir}/<feature-slug>/`.
- Tạo/cập nhật `requirements.md`, `design.md`, hoặc `tasks.md` cho một feature cụ thể.
- Tiếp tục pipeline spec requirements → design → tasks.
- Chạy/triển khai/hoàn thành checklist trong `tasks.md`.
- Tạo feature mới có blast radius medium/large hoặc cần thiết kế trước.

**Cả hai flow trong cùng một yêu cầu:**

- Làm steering trước nếu project contract thiếu/không rõ, sau đó mới sang spec.

**Bỏ qua rule này khi:**

- User chỉ yêu cầu thay đổi nhỏ (copy/UI text/config nhỏ/validation nhỏ) và không yêu cầu spec — làm theo chỉ định của user hoặc hỏi ngắn gọn có cần spec không.
- User chỉ định rõ quy trình khác — làm theo chỉ định đó.

---

## {steering_dir} → Project Rules

Nếu workspace có thư mục `{steering_dir}/`, hãy đọc và tuân thủ các file trong đó **như thể chúng là project rules**:

- Tự động đọc toàn bộ file `.md` trong `{steering_dir}/` khi bắt đầu phiên hoặc khi làm việc liên quan đến dự án.
- Áp dụng các quy định, conventions, và ngữ cảnh từ steering files vào mọi quyết định sinh code, kiến trúc, và trả lời.
- Coi steering files có cùng mức độ ưu tiên như project rules với `alwaysApply: true`.

### Xử lý xung đột

Nếu một project rule và một steering file (trong `{steering_dir}/`) **cùng đề cập một tiêu chí nhưng có yêu cầu khác nhau**:

> **Project rule được ưu tiên** — áp dụng Project rule, bỏ qua yêu cầu xung đột trong steering file.

Các phần steering file không bị xung đột vẫn có hiệu lực bình thường.
