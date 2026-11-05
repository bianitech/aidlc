---
name: agent-plugin-creator
version: 1.0.0
description: >-
  Tạo plugin cho các nền tảng AI agent ngoài Claude Code: Cursor, Kiro
  (power) và OpenAI Codex. Workflow có hướng dẫn từ đầu đến cuối: làm rõ yêu
  cầu, chọn component, dựng manifest đúng spec của từng nền tảng, triển khai
  skill/rule/MCP/hook, kiểm tra và hướng dẫn cài thử. Dùng khi user muốn
  "tạo plugin cho Cursor", "tạo Kiro power", "tạo Codex plugin", "chuyển plugin
  Claude sang Cursor/Kiro/Codex", "port plugin", "đóng gói plugin đa nền
  tảng", hoặc hỏi cấu trúc plugin.json / marketplace.json / POWER.md của
  Cursor, Kiro, Codex. Không dùng cho plugin Claude Code thuần — khi đó dùng
  /plugin-dev:create-plugin.
---

# Agent Plugin Creator (Cursor / Kiro / Codex)

Skill này tương đương `/plugin-dev:create-plugin` nhưng nhắm tới Cursor, Kiro và Codex. Spec lấy từ tài liệu chính thức (cập nhật 2026-11), chi tiết nằm trong `references/`.

## Nền tảng chung: chuẩn Agent Plugins

Cả 3 nền tảng đều đọc được **Agent Plugins** (agent-plugins.org): một package tối thiểu dùng được ở mọi nơi.

```
my-plugin/
├── plugin.json                # manifest gốc
├── skills/<skill-name>/SKILL.md
└── mcp.json                   # tùy chọn
```

`plugin.json` tối thiểu:

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "my-plugin",
  "version": "0.1.0",
  "description": "…",
  "author": { "name": "…" },
  "keywords": ["…"]
}
```

Các quy tắc của schema:
- Bắt buộc có `$schema` và `name`. Schema dùng `additionalProperties: false`, nên **mọi field lạ đều làm manifest không hợp lệ**. Phần riêng của từng nền tảng đặt trong `extensions["<reverse-domain>"]`.
- `name` dài 1–64 ký tự, chỉ gồm `a-z0-9.-`, phải bắt đầu và kết thúc bằng chữ hoặc số, không được chứa `--` hay `..`.
- Field hợp lệ: `version`, `description`, `author{name,email,url}`, `homepage`, `repository`, `license`, `keywords`, `extensions`.
- `mcp.json` dùng `"$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json"`, khai báo server trong `mcpServers`, và **mỗi server bắt buộc có `type`** (`stdio`, `streamable-http`…).

Phần mỗi nền tảng thêm vào chuẩn chung:

| | Cursor | Kiro | Codex |
|---|---|---|---|
| Manifest riêng | `.cursor-plugin/plugin.json` (đủ tính năng) | chỉ root `plugin.json` (POWER.md là legacy) | `extensions["com.openai"]` hoặc overlay `.codex-plugin/plugin.json` |
| Component ngoài skills + MCP | rules, agents, commands, hooks, variables | — (kích hoạt bằng `keywords`) | hooks (chỉ cài tay trên desktop), apps, interface |
| Đọc thêm | [references/cursor.md](references/cursor.md) | [references/kiro.md](references/kiro.md) | [references/codex.md](references/codex.md) |

Chỉ đọc file reference của nền tảng user đã chọn.

## Phase 1: Discovery

1. Tạo todo list cho 6 phase.
2. Xác định:
   - Plugin giải quyết vấn đề gì, ai dùng, dùng khi nào.
   - **Nền tảng đích**: Cursor, Kiro, Codex (chọn một hoặc nhiều).
   - Có port từ plugin Claude Code sẵn có không (ví dụ `source/plugins/<name>/`)? Nếu có thì đọc `.claude-plugin/plugin.json` và cấu trúc của plugin đó trước.
3. Hỏi những gì còn mơ hồ bằng AskUserQuestion, rồi tóm tắt lại và xin user xác nhận.

## Phase 2: Chọn chiến lược đóng gói và component

Chọn layout theo bảng dưới:

| Tình huống | Layout khuyến nghị |
|---|---|
| Chỉ có skill và/hoặc MCP, cần chạy trên nhiều nền tảng | **Một package Agent Plugins dùng chung** (root `plugin.json`), thêm `extensions` nếu cần |
| Cần rules / agents / commands / hooks trên Cursor | Thêm `.cursor-plugin/plugin.json` song song với root manifest |
| Cần hooks / interface / apps trên Codex | Thêm `extensions["com.openai"]` vào root manifest, hoặc dùng overlay `.codex-plugin/plugin.json` |
| Kiro | Root `plugin.json` với `keywords` thật tốt là đủ. Không tạo POWER.md mới |

Liệt kê component trong một bảng (loại, số lượng, mục đích, nền tảng hỗ trợ). Với component mà một nền tảng **không hỗ trợ**, phải chỉ rõ cách xử lý thay thế (xem mục "Map component" bên dưới), rồi chờ user xác nhận.

### Map component từ Claude Code

| Claude Code | Cursor | Kiro | Codex |
|---|---|---|---|
| `skills/<n>/SKILL.md` | giữ nguyên | giữ nguyên | giữ nguyên |
| `commands/*.md` | `commands/` | chuyển thành skill | chuyển thành skill |
| `agents/*.md` | `agents/` (frontmatter `name`, `description`) | chuyển thành skill | chuyển thành skill |
| `hooks/hooks.json` | `hooks/hooks.json` (**tên event camelCase**, xem cursor.md) | bỏ, ghi chú vào README | `hooks/hooks.json` (chỉ cài tay desktop, không lên được public directory) |
| `.mcp.json` | `mcp.json` | `mcp.json` (thêm `type`) | `mcp.json` (thêm `type`, và **không chỉ đổi tên** `.mcp.json`) |
| `${CLAUDE_PLUGIN_ROOT}` | `${CURSOR_PLUGIN_ROOT}` (cũng expand `${CLAUDE_PLUGIN_ROOT}`) | dùng đường dẫn tương đối / env | `PLUGIN_ROOT` (cũng set `CLAUDE_PLUGIN_ROOT`) |
| Rule luôn bật (CLAUDE.md) | `rules/*.mdc` | chuyển thành skill, hoặc ghi vào README (steering đặt ở workspace) | chuyển thành skill, hoặc gợi ý thêm vào `AGENTS.md` |

## Phase 3: Thiết kế chi tiết

Làm rõ từng component, hỏi hết trong một lượt rồi **chờ user trả lời**:
- **Skill**: câu nói nào kích hoạt nó, cần script hay reference gì, nội dung chính nặng hay nhẹ.
- **Rule (Cursor)**: dùng `alwaysApply` hay `globs`.
- **MCP**: `stdio` hay remote HTTPS, cách xác thực, env var nào. Không hardcode secret.
- **Hooks**: event nào, script nào, `matcher` ra sao.
- **Kiro keywords**: dùng đúng từ mà developer hay nói về công cụ đó.
- **Codex**: có định lên public directory không (nếu có thì không dùng hooks, MCP phải là remote HTTPS).

## Phase 4: Dựng cấu trúc và manifest

1. Chọn tên kebab-case hợp lệ với pattern ở trên, rồi hỏi user muốn đặt plugin ở đâu.
2. Tạo thư mục và manifest theo đúng file reference của từng nền tảng đích.
3. Tạo `README.md` gồm: tổng quan, cách cài trên từng nền tảng, env var cần có, và giới hạn của từng nền tảng.
4. Nếu repo chứa nhiều plugin, tạo marketplace (Cursor: `.cursor-plugin/marketplace.json`; Codex: `.agents/plugins/marketplace.json`). Kiro không cần marketplace: mỗi power nằm trong một thư mục con.

## Phase 5: Triển khai component

- **Skill**: load skill `plugin-dev:skill-development` để viết SKILL.md. Frontmatter chỉ cần `name` (kebab-case) và `description` (mô tả làm gì và khi nào dùng). Thân skill viết ở dạng mệnh lệnh, chi tiết đẩy sang `references/`.
- **MCP**: load `plugin-dev:mcp-integration` để nắm khái niệm, nhưng **viết theo format của nền tảng** (xem reference), không theo `.mcp.json` của Claude.
- **Hooks (Cursor/Codex)**: load `plugin-dev:hook-development` để nắm khái niệm, rồi map lại tên event cho đúng nền tảng.
- Mọi đường dẫn trong manifest phải là tương đối, bắt đầu bằng `./` khi cần, không có `..`, không dùng đường dẫn tuyệt đối.

## Phase 6: Validate và hướng dẫn cài thử

Chạy checklist sau cho từng nền tảng:
- [ ] Manifest là JSON hợp lệ (`python -m json.tool plugin.json`).
- [ ] Root `plugin.json` không có field ngoài schema. Field riêng nằm trong `extensions`.
- [ ] `name` khớp pattern, và giống nhau giữa root manifest với manifest riêng của nền tảng.
- [ ] Mỗi `skills/<dir>/` có `SKILL.md` với frontmatter `name` và `description`.
- [ ] Mỗi server trong `mcp.json` có `type`. Không có secret trong repo.
- [ ] Mọi `${VAR}` trong `mcp.json` của Cursor đều được khai báo trong `variables`.
- [ ] Đường dẫn không chứa `..` hay đường dẫn tuyệt đối.

Có thể dùng agent `plugin-dev:skill-reviewer` để review từng skill. **Không** dùng `plugin-dev:plugin-validator`, vì agent này kiểm theo spec của Claude Code.

Cuối cùng, đưa user các bước cài thử cục bộ, lấy từ mục "Cài thử" trong file reference của từng nền tảng, rồi tóm tắt: những file đã tạo, component nào được hỗ trợ hay đã bị chuyển đổi trên từng nền tảng, và bước tiếp theo (publish lên marketplace hay chia sẻ qua GitHub).

## Lưu ý khi dùng trong repo ai-skills

- Plugin canonical nằm ở `source/plugins/<name>/` (tiếng Việt). Bản cho từng nền tảng là đầu ra dẫn xuất (tiếng Anh) trong `dict/<platform>/`. Sau khi tạo xong, hỏi user có muốn dùng skill `content-sync` để phân phối hay không.
- Spec của các nền tảng thay đổi nhanh. Nếu một field có vẻ đã lỗi thời, đọc lại URL nguồn ghi trong file reference trước khi viết.
