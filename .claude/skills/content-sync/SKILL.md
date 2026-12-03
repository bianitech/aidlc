---
name: content-sync
version: 2.0.0
description: >-
  Đồng bộ nội dung từ source/ sang dict/ (bản phân phối Claude Code: rules,
  skills, plugins). Dùng skill này khi người dùng yêu cầu sync, đồng bộ, cập nhật
  dict từ source, hoặc khi phát hiện source thay đổi mà dict chưa cập nhật.
  Skill tự động theo dõi version qua .sync.log — nếu version không khớp thì
  cần sync lại. Kích hoạt khi user nhắc đến: sync, đồng bộ, cập nhật dict,
  distribute, publish skills/rules/plugin, hoặc hỏi trạng thái sync.
---

# Content Sync

Skill đồng bộ nội dung từ `source/` (nguồn sự thật duy nhất, tiếng Việt) sang `dict/` (bản phân phối cho Claude Code, tiếng Anh).

## Cấu trúc dict

`dict/` chỉ phục vụ Claude Code và mirror đúng cấu trúc `source/`:

```
dict/
├── .claude-plugin/marketplace.json   # khai báo marketplace, liệt kê plugin trong dict/plugins/
├── rules/*.md                        # rule dùng chung
├── skills/<name>/                    # skill độc lập
└── plugins/<plugin>/                 # plugin (.claude-plugin/plugin.json, skills/, shared/, hooks/, README.md)
```

Không còn thư mục theo platform (`dict/claude/`, `dict/cursor/`, `dict/codex/`, `dict/kiro/`) — các platform khác đã bị bỏ có chủ ý. Không tạo lại chúng, không sinh `.mdc`, `AGENTS.md` hay skill dạng `<plugin>-<name>`.

## Khi nào cần sync

- User yêu cầu sync/đồng bộ
- Sau khi chỉnh sửa file trong `source/`
- Khi `.sync.log` cho thấy version không khớp (chạy lệnh kiểm tra trước)

## Quy trình

### Bước 1: Kiểm tra trạng thái sync

Đọc `.sync.log` ở root workspace, so sánh version trong log với version hiện tại của source (xem "Cách xác định version"). Nếu `.sync.log` chưa tồn tại, coi như tất cả đều cần sync. Nếu log còn ở format 1.x, chuyển đổi trước (xem "Chuyển log từ format 1.x").

### Bước 2: Xác định mục cần sync

Quét `source/rules/*.md`, `source/skills/*/`, `source/plugins/*/` để tìm:
- Mục có version khác với `.sync.log`
- Mục source mới chưa có trong log
- Mục đã bị xóa khỏi source (có trong log nhưng không còn trong source) → xoá target tương ứng trong `dict/` và entry trong log, báo trong kết quả

### Bước 3: Sync theo mapping

| Source | Target |
|--------|--------|
| `source/rules/*.md` | `dict/rules/*.md` (trừ `<plugin>-*-trigger.md`) |
| `source/skills/<name>/` | `dict/skills/<name>/` |
| `source/plugins/<plugin>/` (nguyên khối) | `dict/plugins/<plugin>/` |

**Plugin** sync nguyên khối, giữ nguyên cấu trúc: không tách skill ra `dict/skills/`, không đổi `name:`, giữ lệnh `/<plugin>:<name>`, giữ `shared/` và các tham chiếu `../../shared/...` như source. Dịch cả text tiếng Việt trong `plugin.json`, `hooks.json`, `hooks/*.md` và comment/chuỗi prompt trong hook `.js`; sau đó chạy test hook (nếu có, vd. `node --test` trong `hooks/`) để chắc không vỡ.

**Rule trigger của plugin** (`source/rules/<plugin>-*-trigger.md`, vd. `aidlc-review-trigger.md`) **không** sync sang `dict/rules/` — hook SessionStart của plugin đã nạp quy tắc kích hoạt, sync thêm sẽ trùng.

**marketplace.json** (`dict/.claude-plugin/marketplace.json`) không có bản trong source. Chỉ sửa khi có plugin mới trong `source/plugins/` (thêm entry `{ "name", "source": "./plugins/<plugin>", "description" }`) hoặc plugin bị xoá (bỏ entry). Không đụng các field khác.

> Trước khi ghi vào một thư mục target, xem `git log` của nó: nếu target từng bị xoá có chủ ý (commit "remove ...") hoặc mapping mâu thuẫn với hiện trạng `dict/` → dừng và hỏi user, không tự tạo lại.

### Bước 4: Quy tắc chuyển đổi

#### Ngôn ngữ target
- Ngôn ngữ target là tiếng Anh.

#### Ngoại lệ khi dịch: ví dụ minh họa trong tài liệu hướng dẫn diễn đạt/trình bày
- Áp dụng cho các file hướng dẫn **cách viết, cách diễn đạt, cách trình bày nội dung** (ví dụ: writing-principles, style guide, hướng dẫn viết report/finding).
- Chỉ dịch phần hướng dẫn (tiêu đề, câu giải thích nguyên tắc, mô tả quy tắc).
- **Không dịch các câu/đoạn ví dụ minh họa bằng một ngôn ngữ cụ thể** (các block "Không nên" / "Nên", câu mẫu, đoạn văn mẫu) — vì đây là **mẫu (sample/template)** minh họa cách diễn đạt đúng/sai trong ngôn ngữ gốc, không phải nội dung cần truyền đạt nghĩa. Dịch sẽ làm mất giá trị minh họa (ví dụ: câu mẫu minh họa lỗi diễn đạt tiếng Việt sẽ không còn thể hiện đúng lỗi đó khi dịch sang tiếng Anh).
- Giữ nguyên các ví dụ này ở ngôn ngữ gốc, kể cả khi phần còn lại của file đã được dịch sang ngôn ngữ target.

#### Định dạng file
- **Rules** → `.md`, bỏ YAML front-matter của source (`version`, `alwaysApply`, ...), khớp các file hiện có trong `dict/rules/`.
- **Skills, plugin** → copy toàn bộ thư mục (SKILL.md, references/, templates/, scripts/, ...), giữ cấu trúc y nguyên, giữ front-matter (dịch `description`).

### Bước 5: Cập nhật .sync.log

Sau khi sync thành công, cập nhật `.sync.log` với version mới.

### Bước 6: Báo cáo kết quả

Xuất bảng tóm tắt:

```
| Source | Target | Action |
|--------|--------|--------|
| source/rules/communication.md | dict/rules/communication.md | updated |
| source/skills/content-editing/ | dict/skills/content-editing/ | unchanged |
| source/plugins/aidlc/ | dict/plugins/aidlc/ | updated |
| source/rules/aidlc-review-trigger.md | — | skipped (plugin trigger) |
```

## Ràng buộc

- Không thêm nội dung không có trong source
- Không sửa logic/behavior của skill — chỉ sync text/structure
- Không đụng `.DS_Store` hoặc `.gitignore`
- Không đổi tên file trừ khi source file đã đổi tên
- Chỉ ghi file thực sự có thay đổi (diff-based)

## Format .sync.log

File `.sync.log` nằm ở root workspace, dạng JSON, mỗi entry key theo đường dẫn tương đối trong `source/`:

```json
{
  "last_sync": "2026-12-03T10:30:00Z",
  "skill_version": "2.0.0",
  "entries": {
    "rules/communication.md": { "version": "1.2.0", "synced_at": "2026-12-03T10:30:00Z" },
    "skills/content-editing": { "version": "1.0.0", "synced_at": "2026-11-05T00:00:00Z" },
    "plugins/aidlc": { "version": "<md5 của toàn bộ file plugin>", "synced_at": "2026-12-03T10:30:00Z" }
  }
}
```

Rule trigger của plugin không có entry (không bao giờ sync).

### Cách xác định version

- **Rules**: field `version` trong YAML front-matter của file source
- **Skills**: field `version` trong YAML front-matter của `SKILL.md`
- **Plugin**: hash MD5 của toàn bộ file trong `source/plugins/<plugin>/` (bỏ `__pycache__`, `.DS_Store`, `node_modules`) — vì sửa `hooks/`, `shared/` hay skill đều phải sync lại cả plugin
- Nếu source không có field `version`, dùng hash MD5 của nội dung file làm version

### Chuyển log từ format 1.x

Log 1.x ghi version theo platform (`entries.<key>.platforms.<platform>.version`). Khi gặp:
- Entry có `platforms.claude` → đổi thành `{ "version", "synced_at" }` lấy từ `platforms.claude`
- Entry không có `platforms.claude` (chỉ có cursor/codex/kiro, vd. `skills/aidlc-*`, `rules/aidlc-*-trigger.md`, `aidlc.config.yml`) → xoá
- Ghi `skill_version` mới

Commit chuyển cấu trúc chỉ đổi đường dẫn (`dict/claude/*` → `dict/*`), nội dung giữ nguyên, nên version của `claude` vẫn đúng — không cần full re-sync chỉ vì chuyển format.

### Logic kiểm tra

```
Với mỗi mục trong source (trừ rule trigger của plugin):
  1. Lấy version hiện tại từ source
  2. Lấy version đã ghi trong .sync.log
  3. Khác nhau → cần sync
  4. Không có trong log → mục mới, cần sync
  5. Giống nhau → bỏ qua (unchanged)
```

### Khi user hỏi trạng thái sync

Chạy logic kiểm tra trên và báo cáo:
- ✅ Synced: các mục đã đồng bộ
- ⚠️ Out of date: các mục cần sync lại (kèm version cũ → mới)
- 🆕 New: các mục source mới chưa được sync
- 🗑️ Removed: có trong log/dict nhưng không còn trong source

## Lưu ý quan trọng

- `skill_version` trong `.sync.log` là version của chính skill content-sync này. Khác major (vd. 1.x → 2.x) → chuyển format log như trên; khác minor/patch do đổi quy tắc chuyển đổi → khuyến nghị full re-sync.
