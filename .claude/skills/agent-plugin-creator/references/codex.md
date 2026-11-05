# OpenAI Codex Plugins

Nguồn: https://developers.openai.com/plugins/build/plugins (đọc ngày 2026-11-05)

Định dạng khuyến nghị là package **Agent Plugins** với `plugin.json` ở root. File `.codex-plugin/plugin.json` vẫn được hỗ trợ, nhưng chỉ đóng vai trò overlay tương thích (compatibility fallback). Skill có sẵn `@plugin-creator` trong Codex scaffold theo layout tương thích này.

## Cấu trúc thư mục

```
my-plugin/
├── plugin.json                 # root manifest
├── mcp.json                    # tùy chọn
├── skills/<skill-name>/SKILL.md
├── assets/                     # icon, logo, screenshots
├── hooks/hooks.json            # tùy chọn, chỉ có tác dụng khi cài tay trên Codex desktop
├── .app.json                   # tùy chọn: map tới app (MCP server đã đăng ký)
└── .codex-plugin/plugin.json   # tùy chọn: overlay tương thích
```

`.codex-plugin/` chỉ chứa `plugin.json`. Mọi resource khác (hooks, `.app.json`…) đặt ở root.

## Root `plugin.json`

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
  "name": "my-plugin",
  "version": "0.1.0",
  "description": "…",
  "author": { "name": "…", "email": "…", "url": "…" },
  "license": "MIT",
  "keywords": ["…"],
  "extensions": {
    "com.openai": {
      "hooks": "./hooks/hooks.json",
      "apps": "./.app.json",
      "onboardingSkill": "./skills/setup/SKILL.md",
      "interface": {
        "displayName": "My Plugin",
        "shortDescription": "…",
        "longDescription": "…",
        "developerName": "…",
        "category": "Productivity",
        "capabilities": ["…"],
        "websiteURL": "https://…",
        "privacyPolicyURL": "https://…",
        "termsOfServiceURL": "https://…",
        "defaultPrompt": ["…"],
        "brandColor": "#3B82F6",
        "composerIcon": "./assets/icon.png",
        "logo": "./assets/logo.png",
        "screenshots": ["./assets/s1.png"]
      }
    }
  }
}
```

- `name` viết kebab-case và phải ổn định, vì nó vừa là plugin ID vừa là namespace của các component.
- Root manifest **không cần** field `skills`, vì skill được tự phát hiện từ thư mục `skills/`.
- Nếu đã có `extensions["com.openai"]` inline thì nó **thay thế toàn bộ** overlay `.codex-plugin/plugin.json`, không merge hai bên. Chỉ nên dùng một trong hai cách.
- `hooks` nhận một đường dẫn, mảng đường dẫn, object inline hoặc mảng object. Khi đã khai báo thì Codex không tự tìm `hooks/hooks.json` nữa.

## `mcp.json`

```json
{
  "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
  "mcpServers": {
    "docs": {
      "type": "streamable-http",
      "url": "https://mcp.example.com/mcp",
      "extensions": {
        "com.openai": { "auth": { "type": "oauth", "client": { "mode": "dcr" } } }
      }
    }
  }
}
```

- **Bắt buộc có `type`.** Không được chỉ đổi tên file `.mcp.json` mà scaffold tạo ra thành `mcp.json`.
- Plugin muốn lên public directory phải dùng MCP remote qua HTTPS.
- `auth.type` nhận một trong: `none`, `oauth`, `mixed`, `api_key`.
  - Với OAuth, `client.mode` là `provided` (bắt buộc kèm `clientId`), `dcr` hoặc `cimd`. Ở hai mode `dcr` và `cimd`, không đặt `clientId` hay secret.
  - Với `api_key`, `headerScheme` là `bearer`, `basic` hoặc `custom_header`. Chỉ `custom_header` mới cần `headerName`, và không được dùng `Host`.
- Manifest không có field `clientSecret`. Secret được nhập khi user thiết lập kết nối. Tên field phân biệt hoa thường.

## Hooks

- Chỉ có tác dụng với plugin cài tay trên Codex desktop. Plugin có hooks **không được lên public directory**.
- Đường dẫn phải bắt đầu bằng `./` và nằm trong thư mục plugin.
- Lệnh trong hook nhận các biến `PLUGIN_ROOT` và `PLUGIN_DATA`. Codex cũng set thêm `CLAUDE_PLUGIN_ROOT` và `CLAUDE_PLUGIN_DATA`.
- Schema event giống hooks thường của Codex. User phải review và trust từng hook sau khi cài.

## Marketplace

Có 3 vị trí đặt file:
- Theo repo: `$REPO_ROOT/.agents/plugins/marketplace.json`
- Cá nhân: `~/.agents/plugins/marketplace.json`
- Tương thích legacy: `$REPO_ROOT/.claude-plugin/marketplace.json`

```json
{
  "name": "local-repo",
  "interface": { "displayName": "My Plugins" },
  "plugins": [
    {
      "name": "my-plugin",
      "source": { "source": "local", "path": "./plugins/my-plugin" },
      "policy": { "installation": "AVAILABLE", "authentication": "ON_INSTALL" },
      "category": "Productivity"
    }
  ]
}
```

- `source.path` tính từ **root của marketplace** (không phải từ thư mục `.agents/plugins/`), phải bắt đầu bằng `./` và không được ra ngoài root.
- `policy.installation` nhận `AVAILABLE`, `INSTALLED_BY_DEFAULT` hoặc `NOT_AVAILABLE`. `category` là bắt buộc với mỗi entry.
- Các loại source khác:
  - Git: `"source": "url"`, hoặc `"git-subdir"` kèm `url`, `path` và `ref`/`sha`.
  - npm: cần `package`, có thể thêm `version` và `registry`.

## Cài thử

1. Copy plugin vào `$REPO_ROOT/plugins/<name>` hoặc `~/.codex/plugins/<name>`.
2. Thêm hoặc cập nhật entry trong marketplace để `source.path` trỏ tới plugin.
3. Khởi động lại Codex/ChatGPT desktop và kiểm tra plugin đã xuất hiện.
4. Bật plugin theo project trong `.codex/config.toml` (chỉ áp dụng cho project đã trust):
   ```toml
   [plugins."my-plugin@local-repo"]
   enabled = true
   ```
5. Các lệnh CLI liên quan:
   - `codex plugin marketplace add ./local-marketplace-root` (hoặc `owner/repo[@ref]`)
   - `codex plugin marketplace list`
   - `codex plugin marketplace upgrade`
   - `codex plugin marketplace remove`

Bản đã cài được cache tại `~/.codex/plugins/cache/<marketplace>/<plugin>/<version>/`. Với plugin local, `<version>` là `local`. Sau khi sửa plugin, cập nhật thư mục plugin rồi khởi động lại app.
