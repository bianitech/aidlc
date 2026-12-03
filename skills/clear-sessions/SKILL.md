---
name: clear-sessions
description: Delete every Claude Code chat session of the current project (keeps memory and the running session). Only run when the user invokes /clear-sessions.
disable-model-invocation: true
---

# Delete chat sessions of the current project

1. Run exactly the command for the operating system (do not ask again, invoking the skill means the user has agreed):

**Windows** — PowerShell tool:

```powershell
$dir = Join-Path $HOME (".claude\projects\" + ((Get-Location).Path -replace '[^a-zA-Z0-9]', '-'))
if (-not (Test-Path $dir)) { "Session directory not found: $dir"; return }
$items = Get-ChildItem $dir | Where-Object { $_.Name -ne 'memory' -and $_.BaseName -ne '${CLAUDE_SESSION_ID}' }
$items | Remove-Item -Recurse -Force -Confirm:$false
"Deleted $($items.Count) items in $dir"
```

**macOS / Linux** — Bash tool:

```bash
dir="$HOME/.claude/projects/$(pwd | sed 's/[^a-zA-Z0-9]/-/g')"
[ -d "$dir" ] || { echo "Session directory not found: $dir"; exit 0; }
n=0
for f in "$dir"/*; do
  [ -e "$f" ] || continue
  case "$(basename "$f")" in memory|'${CLAUDE_SESSION_ID}'|'${CLAUDE_SESSION_ID}'.*) continue;; esac
  rm -rf -- "$f"; n=$((n+1))
done
echo "Deleted $n items in $dir"
```

2. Report the result to the user in Vietnamese, briefly:
   - Number of items deleted and the directory path.
   - The `memory/` directory and the current session (`${CLAUDE_SESSION_ID}`) were kept.
   - How to refresh VS Code so the session list updates: press `Ctrl+Shift+P` (macOS: `Cmd+Shift+P`) → choose **Developer: Reload Window**.
