# Tech Stack & Công cụ

## Stack

- **Định dạng nội dung**: Markdown (`.md`) với YAML front-matter cho rule/steering
- **Định dạng theo platform**:
  - Claude: `.md` với YAML front-matter (`description`, `alwaysApply`)
  - Cursor: `.mdc` với YAML front-matter (`description`, `alwaysApply`)
  - Codex: File `AGENTS.md` duy nhất, dùng markdown heading (không front-matter)
  - Kiro: `.md` với YAML front-matter (`description`, `alwaysApply`)
- **Script**: Python (dùng cho tác vụ tiện ích như sinh Excel trong `aidlc-testcase`)
- **Quản lý phiên bản**: Git

## Convention

- Tên file và thư mục dùng kebab-case
- Thư mục skill chứa `SKILL.md` (file chỉ thị chính), tùy chọn `README.md`, và tùy chọn `references/` hoặc `templates/`
- Rule dùng YAML front-matter với `description` và `alwaysApply: true`
- Tên file template có thể dùng placeholder `{YYMMDD}` cho output đánh dấu ngày

## Lệnh thường dùng

```bash
# Không có build system — đây là repo chỉ chứa nội dung
# Sync được thực hiện bởi AI agent theo hướng dẫn tại prompts/sync.md

# Python script (khi cần)
python source/skills/aidlc-testcase/scripts/generate_excel.py
```

## Quy trình Sync

Đồng bộ nội dung từ `source/` → `dict/` do AI thực hiện (không dùng shell script). Sync agent tuân theo `prompts/sync.md`:

1. Phát hiện file source đã thay đổi
2. Map đến đúng file target của từng platform
3. Giữ nguyên ngôn ngữ hiện tại của file target (tiếng Việt hoặc tiếng Anh)
4. Chuyển đổi sang đúng định dạng file của platform
5. Chỉ ghi file thực sự có thay đổi
