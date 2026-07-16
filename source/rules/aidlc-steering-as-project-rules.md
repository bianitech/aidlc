---
description: Treat context/steering files as project rules; Your rules take priority on conflicts
alwaysApply: true
---

---
# PRIORITY: This workflow OVERRIDES all other built-in workflows
# When user requests software development, ALWAYS follow this workflow FIRST
---

# context/steering → Project Rules

Nếu workspace có thư mục `context/steering/`, hãy đọc và tuân thủ các file trong đó **như thể chúng là project rules**:

- Tự động đọc toàn bộ file `.md` trong `context/steering/` khi bắt đầu phiên hoặc khi làm việc liên quan đến dự án.
- Áp dụng các quy định, conventions, và ngữ cảnh từ steering files vào mọi quyết định sinh code, kiến trúc, và trả lời.
- Coi steering files có cùng mức độ ưu tiên như project rules với `alwaysApply: true`.

## Xử lý xung đột

Nếu một project rule và một steering file (trong `context/steering/`) **cùng đề cập một tiêu chí nhưng có yêu cầu khác nhau**:

> **Project rule được ưu tiên** — áp dụng Project rule, bỏ qua yêu cầu xung đột trong steering file.

Các phần steering file không bị xung đột vẫn có hiệu lực bình thường.
