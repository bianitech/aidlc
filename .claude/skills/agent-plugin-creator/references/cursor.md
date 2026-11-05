# Cursor Plugins

Nguồn: https://cursor.com/docs/reference/plugins (đọc ngày 2026-11-05)

## Hai định dạng

| Định dạng | Manifest | Component |
|---|---|---|
| Agent Plugins (chuẩn mở) | `plugin.json` ở root | skills, MCP |
| Cursor Plugins | `.cursor-plugin/plugin.json` | skills, MCP, rules, agents, commands, hooks, variables |

Cursor **không** expand `${PLUGIN_ROOT}` và `${PLUGIN_DATA}` của chuẩn chung. Thay vào đó dùng `${CURSOR_PLUGIN_ROOT}` (Cursor cũng expand `${CLAUDE_PLUGIN_ROOT}`).

## Cấu trúc thư mục

```
my-plugin/
├── .cursor-plugin/plugin.json
├── rules/*.mdc
├── skills/<name>/SKILL.md
├── agents/*.md
├── commands/*.md
├── hooks/hooks.json
├── mcp.json
├── assets/logo.svg
├── scripts/
└── README.md
```

Nếu plugin chỉ có một skill, có thể đặt `SKILL.md` ngay ở root. Cách này chỉ được dùng khi không có thư mục `skills/` và manifest không khai báo field `skills`.

## `.cursor-plugin/plugin.json`

```json
{
  "name": "my-plugin",
  "description": "…",
  "version": "0.1.0",
  "author": { "name": "…", "email": "…" },
  "homepage": "https://…",
  "repository": "https://…",
  "license": "MIT",
  "keywords": ["…"],
  "logo": "assets/logo.svg"
}
```

- Bắt buộc có `name`: viết thường kebab-case (`a-z0-9`, `-`, `.`), bắt đầu và kết thúc bằng chữ hoặc số.
- Có thể khai báo đường dẫn component: `rules`, `agents`, `skills`, `commands` nhận string hoặc mảng. `hooks` nhận đường dẫn hoặc object inline. `mcpServers` nhận string, object hoặc mảng. **Khi đã khai báo field nào thì auto-discovery của component đó bị tắt.**
- `logo` nên là đường dẫn tương đối và đã commit vào repo (Cursor tự chuyển nó thành URL `raw.githubusercontent.com`).
- `variables` là JSON Schema dạng object có `properties`. Chỉ chấp nhận các keyword: `type`, `title`, `description`, `default`, `enum`, `const`, `properties`, `required`, `items` và các ràng buộc độ dài / số. Tham chiếu biến bằng `${VAR}` trong `mcp.json`. **Không dùng `${env:...}`.** Giá trị secret do admin đặt trong dashboard (mục Plugins).

```json
"variables": {
  "type": "object",
  "properties": {
    "API_KEY": { "type": "string", "description": "API key cho dịch vụ X" }
  },
  "required": ["API_KEY"]
}
```

## Format component

**Rule** (`rules/*.mdc`):
```markdown
---
description: Khi nào áp dụng rule
alwaysApply: false
globs: ["**/*.ts"]
---
Nội dung rule…
```

**Skill** (`skills/<dir>/SKILL.md`): frontmatter có `name` (kebab-case) và `description`.

**Agent** (`agents/*.md`): frontmatter có `name` và `description`, phần thân là system prompt.

**Command** (`commands/*.md|.txt`): frontmatter tùy chọn, có `name` và `description`.

**Hooks** (`hooks/hooks.json`):
```json
{
  "hooks": {
    "beforeShellExecution": [
      { "command": "./scripts/check.sh", "matcher": "rm|curl|wget" }
    ]
  }
}
```

Tên event (dùng camelCase, **khác với Claude**):
- Agent: `sessionStart`, `sessionEnd`, `preToolUse`, `postToolUse`, `postToolUseFailure`, `subagentStart`, `subagentStop`, `beforeShellExecution`, `afterShellExecution`, `beforeMCPExecution`, `afterMCPExecution`, `beforeReadFile`, `afterFileEdit`, `beforeSubmitPrompt`, `preCompact`, `stop`, `afterAgentResponse`, `afterAgentThought`
- Tab: `beforeTabFileRead`, `afterTabFileEdit`
- App: `workspaceOpen`

Map từ Claude: `PreToolUse` → `preToolUse`, `PostToolUse` → `postToolUse`, `SessionStart` → `sessionStart`, `UserPromptSubmit` → `beforeSubmitPrompt`, `Stop` → `stop`, `SubagentStop` → `subagentStop`, `PreCompact` → `preCompact`. Hook dạng prompt của Claude **không có bản tương đương**, nên phải viết lại thành script.

**MCP** (`mcp.json`):
```json
{
  "mcpServers": {
    "my-server": {
      "command": "node",
      "args": ["${CURSOR_PLUGIN_ROOT}/server/index.js"],
      "env": { "API_KEY": "${API_KEY}" }
    },
    "remote": { "url": "https://api.example.com/mcp", "headers": { "Authorization": "Bearer ${API_KEY}" } }
  }
}
```

Transport được suy ra từ `command` hoặc `url`. Trong prompt phê duyệt, server hiện với tên `plugin-<plugin>-<server>`.

## Marketplace (repo có nhiều plugin)

File `.cursor-plugin/marketplace.json` đặt ở root repo, kích thước tối đa 10 MB:
```json
{
  "name": "my-marketplace",
  "owner": { "name": "…" },
  "metadata": { "description": "…", "pluginRoot": "plugins" },
  "plugins": [
    { "name": "my-plugin", "source": "my-plugin", "description": "…" }
  ]
}
```

Với mỗi entry, Cursor đọc `<source>/.cursor-plugin/plugin.json` rồi merge vào entry. Khi trùng field, giá trị trong manifest thắng. Tên plugin trong marketplace phải là duy nhất.

## Cài thử và publish

- Cài thử: đưa plugin vào một Git repo rồi cài ở cấp project hoặc user. Nếu cần các bước chính xác, đọc lại trang docs vì trang reference không mô tả chi tiết.
- Publish: gửi link repo tại https://cursor.com/marketplace/publish. Đội Cursor sẽ review.
- Checklist review: `name` là duy nhất, `description` rõ ràng, frontmatter hợp lệ, logo đã commit và dùng đường dẫn tương đối, README đầy đủ, mọi `${VAR}` đều được khai báo, không có đường dẫn `..` hay đường dẫn tuyệt đối.
