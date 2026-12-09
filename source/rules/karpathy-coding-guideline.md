---
version: 1.0.0
description: Gọi skill andrej-karpathy-skills:karpathy-guidelines trước khi viết, sửa, refactor, review code hoặc thiết kế cách build code
alwaysApply: true
---

# Karpathy coding guidelines

Trước khi viết, sửa, refactor hoặc review code, hoặc thiết kế cách code sẽ được build (implementation plan, technical design, thiết kế architecture/module/API), gọi skill `andrej-karpathy-skills:karpathy-guidelines` bằng Skill tool và làm theo.

- Chỉ gọi một lần mỗi hội thoại, ở task đầu tiên thuộc loại trên; skill giữ hiệu lực cho các task sau trong cùng hội thoại.
- Bỏ qua với câu hỏi thuần túy, giải thích, tài liệu, hoặc chỉnh sửa chỉ liên quan config, không đụng đến code.
- Nếu skill không có trong project hiện tại (plugin chưa bật), tiếp tục làm mà không dùng skill và báo một dòng.
