# Kiro Powers

Nguồn: https://kiro.dev/docs/powers/create/ (đọc ngày 2026-11-05)

Từ bản này, power mới dùng **định dạng Agent Plugins**. Power viết theo định dạng `POWER.md` cũ vẫn chạy nhưng là legacy, nên **không tạo POWER.md mới**. Để chuyển power cũ sang định dạng mới, dùng power "Power Builder" (repo `kirodotdev/powers`).

## Cấu trúc thư mục

```
my-power/
├── plugin.json        # bắt buộc
├── mcp.json           # tùy chọn
└── skills/
    └── <skill-name>/
        ├── SKILL.md
        ├── scripts/
        └── references/
```

## `plugin.json`

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "my-power",
  "version": "1.0.0",
  "description": "Mô tả ngắn power làm gì",
  "author": { "name": "…", "email": "…", "url": "…" },
  "keywords": ["supabase", "postgres", "database"],
  "homepage": "https://…",
  "repository": "https://…",
  "license": "MIT"
}
```

- Kiro yêu cầu: `$schema`, `name`, `version`, `description`, `author` (tối thiểu có `name`) và `keywords`.
- `name` viết kebab-case, không có dấu cách. Đổi tên sau khi đã cài có thể buộc phải cài lại.
- `keywords` **quyết định khi nào power được kích hoạt**. Hãy dùng đúng thuật ngữ mà developer hay dùng khi nói về công cụ đó (tên sản phẩm, tên CLI, khái niệm chính). Tránh từ quá chung chung như "code" hay "help".

## `mcp.json`

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
  "mcpServers": {
    "supabase-local": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@supabase/mcp-server"],
      "env": { "SUPABASE_TOKEN": "${SUPABASE_TOKEN}" }
    }
  }
}
```

- Secret phải lấy từ biến môi trường, không ghi thẳng vào file.
- Khi cài, Kiro thêm namespace vào tên server, ví dụ `supabase-local` thành `power-supabase-supabase-local`. Đừng hardcode tên server ở dạng đầy đủ trong skill.

## Skill

`SKILL.md` chứa hướng dẫn từng bước cho agent. `scripts/` chứa file thực thi mà agent có thể chạy, còn `references/` chứa tài liệu để agent tra cứu khi cần.

## Component không có trong power

Power theo định dạng mới chỉ gồm skills và MCP. Nếu port từ Claude:
- **Hooks / agents / commands**: chuyển thành skill. Với hook, ghi trong README cách user tự tạo Kiro hook ở workspace (`.kiro/hooks/`).
- **Rule luôn bật**: đưa vào skill, hoặc hướng dẫn trong README cách thêm steering file vào `.kiro/steering/` của workspace.

## Cài thử

1. Mở Kiro, vào panel **Powers**, chọn **Add Custom Power**.
2. Chọn **Import power from a folder**, rồi trỏ tới thư mục power.
3. Thử kích hoạt bằng cách nhắc tới một trong các `keywords` trong cuộc trò chuyện.

## Chia sẻ

- Đẩy lên một GitHub repo public. Power có thể nằm ở root repo hoặc trong thư mục con, và một repo có thể chứa nhiều power (mỗi power một thư mục).
- Người khác cài qua **Add Custom Power**, chọn **Import power from GitHub** rồi dán URL repo. Với repo private, người cài phải có quyền truy cập.
