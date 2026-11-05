---
name: content-sync
version: 1.1.0
description: >-
  Đồng bộ nội dung từ source/ sang dict/ cho tất cả platform (Claude, Cursor,
  Codex, Kiro). Dùng skill này khi người dùng yêu cầu sync, đồng bộ, cập nhật
  dict từ source, hoặc khi phát hiện source thay đổi mà dict chưa cập nhật.
  Skill tự động theo dõi version qua .sync.log — nếu version không khớp thì
  cần sync lại. Kích hoạt khi user nhắc đến: sync, đồng bộ, cập nhật platform,
  distribute, publish skills/rules, hoặc hỏi trạng thái sync.
---

# Content Sync

Skill đồng bộ nội dung từ `source/` (nguồn sự thật duy nhất) sang `dict/` (bản phân phối theo platform).

## Khi nào cần sync

- User yêu cầu sync/đồng bộ
- Sau khi chỉnh sửa file trong `source/`
- Khi `.sync.log` cho thấy version không khớp (chạy lệnh kiểm tra trước)

## Quy trình

### Bước 1: Kiểm tra trạng thái sync

Đọc file `.sync.log` ở root workspace. So sánh version ghi trong log với version hiện tại trong các file source.

```
# Đọc .sync.log
# So sánh version từng entry với front-matter version trong source/
# Liệt kê các file cần sync (version mismatch hoặc file mới)
```

Nếu `.sync.log` chưa tồn tại, coi như tất cả file đều cần sync.

### Bước 2: Xác định file cần sync

Quét `source/rules/*.md`, `source/skills/*/`, `source/plugins/*/` (Claude) và `source/plugins/*/skills/*/` (platform khác) để tìm:
- File có version mới hơn so với `.sync.log`
- File source mới chưa có trong log
- File source đã bị xóa (có trong log nhưng không còn trong source)

### Bước 3: Thực hiện sync cho từng platform

Với mỗi file source cần sync, cập nhật target theo đúng mapping:

| Source | Claude | Cursor | Codex | Kiro |
|--------|--------|--------|-------|------|
| `source/rules/*.md` | `dict/claude/rules/*.md` (trừ `<plugin>-*-trigger.md`) | `dict/cursor/rules/*.mdc` | Merge vào `dict/codex/AGENTS.md` | `dict/kiro/steering/*.md` |
| `source/skills/<name>/` | `dict/claude/skills/<name>/` | `dict/cursor/skills/<name>/` | `dict/codex/skills/<name>/` | `dict/kiro/skills/<name>/` |
| `source/plugins/<plugin>/` (toàn bộ plugin) | `dict/claude/plugins/<plugin>/` | — | — | — |
| `source/plugins/<plugin>/skills/<name>/` | (nằm trong plugin ở trên) | `dict/cursor/skills/<plugin>-<name>/` | `dict/codex/skills/<plugin>-<name>/` | `dict/kiro/skills/<plugin>-<name>/` |
| `source/plugins/<plugin>/shared/aidlc.config.yml` | (nằm trong plugin ở trên) | `dict/cursor/aidlc.config.yml` | `dict/codex/aidlc.config.yml` | `dict/kiro/aidlc.config.yml` |

> **Claude hỗ trợ plugin** → `dict/claude/` giữ đúng cấu trúc `source/`: plugin sync nguyên khối sang `dict/claude/plugins/<plugin>/` (`.claude-plugin/plugin.json`, `skills/`, `shared/`, `hooks/`, `README.md`). **Không** tách skill của plugin thành `dict/claude/skills/<plugin>-<name>/`, không đổi `name:`, giữ lệnh `/<plugin>:<name>`, giữ `shared/` và các tham chiếu `../../shared/...` như source. Dịch cả text tiếng Việt trong `plugin.json`, `hooks.json`, `hooks/*.md` và comment/chuỗi prompt trong hook `.js`; sau đó chạy test hook (nếu có) để chắc không vỡ. Rule trigger của skill trong plugin (`source/rules/<plugin>-*-trigger.md`, vd. `aidlc-review-trigger.md`) **không** sync sang `dict/claude/rules/` — hook SessionStart của plugin đã nạp quy tắc kích hoạt, sync thêm sẽ trùng.
>
> **Cursor, Codex, Kiro** (không hỗ trợ plugin): skill trong plugin khi sync đổi tên thành `<plugin>-<name>` (vd. `source/plugins/aidlc/skills/review/` → `dict/*/skills/aidlc-review/`), đồng thời đổi `name:` trong SKILL.md và lệnh `/<plugin>:<name>` thành `/<plugin>-<name>`. `source/plugins/<plugin>/shared/*.md` không có thư mục tương ứng: thay dòng "Đọc `../../shared/<file>.md` ..." trong SKILL.md bằng nội dung file đó (bỏ heading H1), giữ nguyên bảng biến bên dưới.
>
> Trước khi ghi vào một thư mục target, xem `git log` của nó: nếu target từng bị xoá có chủ ý (commit "remove ...") hoặc mapping mâu thuẫn với hiện trạng `dict/` → dừng và hỏi user, không tự tạo lại.

### Bước 4: Quy tắc chuyển đổi

#### Ngôn ngữ target
- Ngỗn ngữ target sử dụng là tiếng Anh.

#### Ngoại lệ khi dịch: ví dụ minh họa trong tài liệu hướng dẫn diễn đạt/trình bày
- Áp dụng cho các file hướng dẫn **cách viết, cách diễn đạt, cách trình bày nội dung** (ví dụ: writing-principles, style guide, hướng dẫn viết report/finding).
- Chỉ dịch phần hướng dẫn (tiêu đề, câu giải thích nguyên tắc, mô tả quy tắc).
- **Không dịch các câu/đoạn ví dụ minh họa bằng một ngôn ngữ cụ thể** (các block "Không nên" / "Nên", câu mẫu, đoạn văn mẫu) — vì đây là **mẫu (sample/template)** minh họa cách diễn đạt đúng/sai trong ngôn ngữ gốc, không phải nội dung cần truyền đạt nghĩa. Dịch sẽ làm mất giá trị minh họa (ví dụ: câu mẫu minh họa lỗi diễn đạt tiếng Việt sẽ không còn thể hiện đúng lỗi đó khi dịch sang tiếng Anh).
- Giữ nguyên các ví dụ này ở ngôn ngữ gốc, kể cả khi phần còn lại của file đã được dịch sang ngôn ngữ target.

#### Chuyển đổi file type
- **Claude rules** → `.md` với YAML front-matter (`description`, `alwaysApply`)
- **Cursor rules** → `.mdc` với YAML front-matter (`description`, `alwaysApply`)
- **Codex rules** → sections trong `AGENTS.md` (dùng markdown heading, không front-matter)
- **Kiro steering** → `.md` với YAML front-matter (`description`, `alwaysApply`)

#### Skill files
- Copy toàn bộ thư mục skill (SKILL.md, references/, templates/, scripts/, etc.)
- Giữ cấu trúc thư mục y nguyên

### Bước 5: Cập nhật .sync.log

Sau khi sync thành công, cập nhật `.sync.log` với version mới.

### Bước 6: Báo cáo kết quả

Xuất bảng tóm tắt:

```
| File | Platform | Action |
|------|----------|--------|
| source/rules/communication.md | claude | updated |
| source/rules/communication.md | cursor | updated |
| source/rules/communication.md | codex | updated |
| source/rules/communication.md | kiro | unchanged |
| source/skills/aidlc-workflow/ | claude | updated |
```

## Ràng buộc

- Không thêm nội dung không có trong source
- Không sửa logic/behavior của skill — chỉ sync text/structure
- Không đụng `.DS_Store` hoặc `.gitignore`
- Không đổi tên file trừ khi source file đã đổi tên
- Chỉ ghi file thực sự có thay đổi (diff-based)

## Format .sync.log

File `.sync.log` nằm ở root workspace, dùng JSON để dễ parse:

```json
{
  "last_sync": "2025-07-14T10:30:00Z",
  "skill_version": "1.1.0",
  "entries": {
    "rules/communication.md": {
      "platforms": {
        "claude": { "version": "1.1.0", "synced_at": "2025-07-14T10:30:00Z" },
        "cursor": { "version": "1.0.0", "synced_at": "2025-07-01T08:00:00Z" }
      }
    },
    "plugins/aidlc": {
      "platforms": {
        "claude": { "version": "<md5 của toàn bộ file plugin>", "synced_at": "2025-07-14T10:30:00Z" }
      }
    },
    "plugins/aidlc/skills/review": {
      "platforms": {
        "cursor": { "version": "4.1.0", "synced_at": "2025-07-14T10:30:00Z" }
      }
    }
  }
}
```

### Cách xác định version

- **Rules**: đọc field `version` trong YAML front-matter của file source
- **Skills**: đọc field `version` trong YAML front-matter của `SKILL.md` trong thư mục skill source
- **Plugin (Claude)**: hash MD5 của toàn bộ file trong `source/plugins/<plugin>/` (bỏ `__pycache__`, `.DS_Store`) — vì sửa `hooks/`, `shared/` hay skill đều phải sync lại cả plugin
- Nếu file source không có field `version`, dùng hash MD5 của nội dung file làm version
- Version ghi **theo từng platform** (`platforms.<platform>.version`): sync một phần platform chỉ cập nhật platform đó, platform khác giữ version cũ (để vẫn báo out of date). Log cũ dạng `version` + `platforms: [...]` → đổi sang dạng này khi ghi.

### Logic kiểm tra

```
Với mỗi entry trong source:
  1. Lấy version hiện tại từ source file
  2. Lấy version đã ghi trong .sync.log cho platform đang xét
  3. Nếu khác nhau → cần sync
  4. Nếu không có trong .sync.log → file mới, cần sync
  5. Nếu giống nhau → bỏ qua (unchanged)
```

### Khi user hỏi trạng thái sync

Chạy logic kiểm tra trên và báo cáo:
- ✅ Synced: các file đã đồng bộ
- ⚠️ Out of date: các file cần sync lại (kèm version cũ → mới)
- 🆕 New: các file source mới chưa được sync

## Lưu ý quan trọng

- `skill_version` trong `.sync.log` là version của chính skill content-sync này (dùng để detect nếu skill được nâng cấp và cần re-sync toàn bộ)
- Nếu `skill_version` trong log khác với version hiện tại của skill → khuyến nghị full re-sync
