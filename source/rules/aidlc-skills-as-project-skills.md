---
description: Treat context/skills/ as project-level agent skills, same as your available_skills
alwaysApply: true
---

# context/skills → Project Skills

Nếu workspace có thư mục `context/skills/`, hãy xử lý các skill trong đó **giống hệt như `available_skills` của project**:

- Mỗi thư mục con trong `context/skills/<slug>/SKILL.md` là một skill.
- Khi bắt đầu phiên, dùng Glob tool liệt kê toàn bộ `context/skills/*/SKILL.md` để biết các skill hiện có.
- Khi task của người dùng liên quan đến một skill, **đọc file `SKILL.md` tương ứng ngay lập tức** trước khi thực hiện — không bao giờ chỉ nhắc đến skill mà không đọc.
- Áp dụng toàn bộ hướng dẫn trong `SKILL.md` vào cách sinh code, kiến trúc, và trả lời.

## Quy tắc ưu tiên

Nếu aidlc skill và project skill có hướng dẫn xung đột, **skill của bạn được ưu tiên**.
