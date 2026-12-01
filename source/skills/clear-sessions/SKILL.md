---
name: clear-sessions
description: Xóa mọi chat session Claude Code của project hiện tại (giữ memory và session đang chạy). Chỉ chạy khi user gọi /clear-sessions.
disable-model-invocation: true
---

# Xóa chat session của project hiện tại

1. Chạy đúng lệnh theo hệ điều hành (không hỏi lại, user gọi skill là đã đồng ý):

**Windows** — PowerShell tool:

```powershell
$dir = Join-Path $HOME (".claude\projects\" + ((Get-Location).Path -replace '[^a-zA-Z0-9]', '-'))
if (-not (Test-Path $dir)) { "Không tìm thấy thư mục session: $dir"; return }
$items = Get-ChildItem $dir | Where-Object { $_.Name -ne 'memory' -and $_.BaseName -ne '${CLAUDE_SESSION_ID}' }
$items | Remove-Item -Recurse -Force -Confirm:$false
"Đã xóa $($items.Count) mục trong $dir"
```

**macOS / Linux** — Bash tool:

```bash
dir="$HOME/.claude/projects/$(pwd | sed 's/[^a-zA-Z0-9]/-/g')"
[ -d "$dir" ] || { echo "Không tìm thấy thư mục session: $dir"; exit 0; }
n=0
for f in "$dir"/*; do
  [ -e "$f" ] || continue
  case "$(basename "$f")" in memory|'${CLAUDE_SESSION_ID}'|'${CLAUDE_SESSION_ID}'.*) continue;; esac
  rm -rf -- "$f"; n=$((n+1))
done
echo "Đã xóa $n mục trong $dir"
```

2. Báo kết quả cho user bằng tiếng Việt, ngắn gọn:
   - Số mục đã xóa và đường dẫn thư mục.
   - Đã giữ thư mục `memory/` và session hiện tại (`${CLAUDE_SESSION_ID}`).
   - Hướng dẫn refresh VS Code để danh sách session cập nhật: nhấn `Ctrl+Shift+P` (macOS: `Cmd+Shift+P`) → chọn **Developer: Reload Window**.
