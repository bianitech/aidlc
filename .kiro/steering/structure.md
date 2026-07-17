# Cấu trúc dự án

```
ai-skills/
├── source/                    # Nguồn sự thật duy nhất (canonical)
│   ├── rules/                 # Nội dung rule/steering dùng chung
│   │   └── *.md              # Mỗi file là một rule
│   └── skills/               # Định nghĩa skill dùng chung
│       └── <skill-name>/     # Mỗi skill là một thư mục
│           ├── SKILL.md      # File chỉ thị chính
│           ├── README.md     # Tùy chọn: mô tả/hướng dẫn
│           ├── references/   # Tùy chọn: tài liệu tham chiếu
│           ├── templates/    # Tùy chọn: template đầu ra
│           └── scripts/      # Tùy chọn: script tiện ích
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
│
├── prompts/                   # Prompt cho AI agent (vd: hướng dẫn sync)
├── .kiro/                     # Cấu hình workspace Kiro
│   ├── skills/              # Skill Kiro đang hoạt động cho workspace này
│   └── steering/            # Steering Kiro đang hoạt động cho workspace này
└── tmp/                       # File tạm (gitignored)
```

## Nguyên tắc chính

- `source/` là nguồn sự thật duy nhất — chỉnh sửa ở đây trước, sau đó sync sang `dict/`
- Các thư mục `dict/` là đầu ra dẫn xuất — không chỉnh sửa trực tiếp trừ khi sync ngược lên upstream
- Mỗi thư mục platform mirror cùng bộ skill nhưng ở định dạng native của platform đó
- Thư mục `.kiro/` ở root dùng cho cấu hình AI assistant của workspace này (tách biệt với nội dung phân phối trong `dict/kiro/`)
