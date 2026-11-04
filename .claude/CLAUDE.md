# AI Skills — Project Context for Claude

## Tổng quan sản phẩm

**ai-skills** là monorepo lưu trữ các skill, rule và steering tái sử dụng cho AI assistant. Các artifact này hướng dẫn AI coding assistant (Claude, Cursor, Codex, Kiro) tuân theo quy trình phát triển, tiêu chuẩn testing và convention dự án một cách nhất quán.

**Mục đích:**
- Định nghĩa hành vi AI assistant (skill) và quy tắc dự án (rule) tại một nguồn sự thật duy nhất (`source/`)
- Phân phối các artifact đến nhiều nền tảng AI agent qua thư mục riêng từng platform (`dict/`)
- Cung cấp phương pháp AIDLC (AI Development Lifecycle) có cấu trúc: steering, spec, checklist, sinh test case, và điều phối workflow

**Khái niệm cốt lõi:**
- **Skill**: Bộ chỉ thị độc lập dạy AI assistant một khả năng cụ thể
- **Rule / Steering**: Chỉ thị luôn bật, định hình hành vi AI trong mọi tương tác của dự án
- **AIDLC**: AI Development Lifecycle — pipeline có cấu trúc: steering → requirements → design → tasks → triển khai
- **Sync**: Quy trình đồng bộ nội dung từ `source/` đến tất cả thư mục platform trong `dict/`

---

## Cấu trúc dự án

```
ai-skills/
├── source/                    # Nguồn sự thật duy nhất (canonical)
│   ├── rules/                 # Nội dung rule/steering dùng chung
│   │   └── *.md              # Mỗi file là một rule
│   └── skills/               # Định nghĩa skill dùng chung
│       └── <skill-name>/     # Mỗi skill là một thư mục
│           ├── SKILL.md      # File chỉ thị chính
│           ├── README.md     # Tùy chọn
│           ├── references/   # Tùy chọn: tài liệu tham chiếu
│           ├── templates/    # Tùy chọn: template đầu ra
│           └── scripts/      # Tùy chọn: script tiện ích
│   └── plugins/              # Plugin Claude Code (gom nhiều skill)
│       └── <plugin-name>/    # .claude-plugin/plugin.json + skills/<skill-name>/
│
├── dict/                      # Bản phân phối theo platform
│   ├── claude/               # Claude Code / Claude Projects
│   │   ├── rules/           # File .md với YAML front-matter
│   │   └── skills/          # Thư mục skill mirror
│   ├── cursor/              # Cursor IDE
│   │   ├── rules/           # File .mdc với YAML front-matter
│   │   └── skills/          # Thư mục skill mirror
│   ├── codex/               # OpenAI Codex
│   │   ├── AGENTS.md        # Tất cả rule gộp vào một file
│   │   └── skills/          # Thư mục skill mirror
│   └── kiro/                # Kiro IDE
│       ├── steering/        # File .md với YAML front-matter
│       └── skills/          # Thư mục skill mirror
└── tmp/                       # File tạm (gitignored)
```

**Nguyên tắc chính:**
- `source/` là nguồn sự thật duy nhất — chỉnh sửa ở đây trước, sau đó sync sang `dict/`
- Các thư mục `dict/` là đầu ra dẫn xuất — không chỉnh sửa trực tiếp trừ khi sync ngược lên upstream
- Mỗi thư mục platform mirror cùng bộ skill nhưng ở định dạng native của platform đó

---

## Tech Stack & Convention

**Định dạng nội dung:** Markdown (`.md`) với YAML front-matter cho rule/steering

**Định dạng theo platform:**
- Claude: `.md` với YAML front-matter (`description`, `alwaysApply`)
- Cursor: `.mdc` với YAML front-matter (`description`, `alwaysApply`)
- Codex: File `AGENTS.md` duy nhất, dùng markdown heading (không front-matter)
- Kiro: `.md` với YAML front-matter (`description`, `alwaysApply`)

**Convention:**
- Tên file và thư mục dùng **kebab-case**
- Thư mục skill chứa `SKILL.md` (file chỉ thị chính)
- Rule dùng YAML front-matter với `description` và `alwaysApply: true`
- Không có build system — đây là repo chỉ chứa nội dung

**Quy trình Sync (`source/` → `dict/`):**
1. Phát hiện file source đã thay đổi
2. Map đến đúng file target của từng platform
3. Giữ nguyên ngôn ngữ hiện tại của file target (tiếng Việt → tiếng Anh khi vào `dict/`)
4. Chuyển đổi sang đúng định dạng file của platform
5. Chỉ ghi file thực sự có thay đổi

---

## Quy tắc giao tiếp & ngôn ngữ

- Luôn trao đổi với người dùng bằng **tiếng Việt**, giọng văn tự nhiên, rõ ràng
- **Thư mục `source/`**: Nội dung skill, rule, steering viết bằng **tiếng Việt**
- **Thư mục `dict/`**: Các bản dẫn xuất (distribution) sử dụng **tiếng Anh**
- Tên file, tên thư mục, và các identifier kỹ thuật luôn dùng tiếng Anh (kebab-case)
