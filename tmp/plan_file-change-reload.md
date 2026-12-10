---
name: plan-file-change-reload
version: 1.1.0
description: Phát hiện file gốc của Tab bị chương trình khác sửa khi User quay lại app, hỏi User tải lại Content từ file (giống Notepad++).
author: TuyenNV
created-at: 2026-12-10
reviewer:
reviewed-at:
status: implemented
---

# Plan: Phát hiện file thay đổi để tải lại

> **Agent Instructions:**
>
> - Chỉ code sau khi User duyệt plan. Làm đúng thứ tự Implementation Steps, đánh `[x]` sau mỗi bước.
> - Đụng cả `pwa` và `desktop`: theo GBR-008, GBR-009, GBR-003, `doc/steering/desktop/structure.md` Mục 5 › Hợp đồng Bridge với `pwa` và Mục 10 › Thêm hàm Bridge.

## Purpose

**What the feature does:** Document `local` đang mở mà file gốc bị chương trình khác sửa (git pull, editor khác…) thì Tab vẫn giữ Content cũ, lần lưu sau ghi đè mất thay đổi bên ngoài. Khi User quay lại app, app kiểm tra file gốc của các Tab; file nào đã đổi thì hỏi User có tải lại không — giống Notepad++.

**User / actor:** User có Tab `local` ghi đè được file gốc: mở bằng hộp thoại / kéo thả trên Chromium (File System Access API), hoặc mở bằng app desktop (hộp thoại, File association).

---

## Requirements

- Mỗi lần cửa sổ app được focus lại, kiểm tra thời điểm sửa (`lastModified`) của file gốc mọi Tab có handle. Khác lần đọc/lưu gần nhất → file đã bị sửa bên ngoài.
- File đã đổi → hộp thoại hỏi từng file: "**{name}** đã bị chương trình khác sửa. Tải lại?" với nút **Tải lại** (mặc định) và **Bỏ qua**. Tab đang `dirty` → nội dung hộp thoại nói rõ tải lại sẽ mất thay đổi chưa lưu (GBR-004).
- **Tải lại:** Content của Tab thay bằng Content của file, giữ nguyên từng ký tự (GBR-001); Tab thành `clean`; undo một bước quay lại Content trước khi tải lại.
- **Bỏ qua:** giữ Content trong Tab, không hỏi lại cho tới khi file đổi lần nữa. Content trong Tab khác file trên đĩa → Tab thành `dirty` (kể cả khi trước đó `clean`, giống Notepad++).
- **File gốc bị xoá / đổi tên** (không còn ở đường dẫn cũ): Tab chuyển thành Document chưa lưu — Document source `new`, bỏ handle, Tab `dirty`; Save lần sau hỏi nơi lưu (GBR-007). Báo bằng toast "**{name}** không còn trên đĩa, đã chuyển thành tài liệu chưa lưu", không hỏi.
- App tự lưu file (Save, Save all, Save As) không bị coi là thay đổi bên ngoài.
- Nhiều file đổi cùng lúc → hỏi lần lượt từng file. Tab bị đóng trong lúc chờ → bỏ qua file đó.
- Renderer không biết đường dẫn file; desktop chỉ đọc/stat được file theo `token` Main process đã cấp (GBR-009). Không log đường dẫn, Content (GBR-003).

**Out of scope:**

- File gốc còn nhưng lỗi khi đọc (mất quyền, khoá…): bỏ qua lần kiểm tra đó, không báo.
- Theo dõi liên tục (`fs.watch`, polling) khi app đang được focus — chỉ kiểm tra lúc focus lại.
- Tuỳ chọn Settings "tự tải lại không hỏi khi Tab clean".
- Tab không có handle: Document `new`, `url`, file mở bằng `<input type="file">` (Firefox, Safari), kéo thả không lấy được handle.
- Cảnh báo xung đột lúc bấm Save khi file đã đổi bên ngoài.

---

## Design

**Thời điểm kiểm tra:** sự kiện `focus` của `window` (cửa sổ desktop được kích hoạt, chuyển lại tab trình duyệt). Không polling, không `fs.watch` — đủ cho nhu cầu "quay lại app sau khi sửa ở chỗ khác" và chạy được cả trình duyệt lẫn desktop.

**Mốc so sánh:** `modified` (ms) của file tại lần đọc/lưu gần nhất, lưu cùng Content trong `DocumentService.saved` theo `tabId`.

- `PickedFile` / `LoadedDocument` thêm `modified?: number`. File System Access: `File.lastModified` lúc đọc. Desktop: `OpenedFile.modified` = `stat.mtimeMs` lúc Main process đọc file.
- Sau mỗi lần ghi (`save`, `saveAs`) đọc lại `modified` của handle → lần lưu của chính app không bị báo.

**`systems/file` — `FileManager`:**

- `modified(handle): Promise<number | null>` — FS handle: `(await handle.getFile()).lastModified`, `NotFoundError` → `null`; desktop: `desktop.fileModified(token)`. `null` = file không còn; lỗi khác ném ra.
- `reread(handle): Promise<PickedFile>` — FS handle: dùng lại `readHandles`; desktop: `desktop.readFile(token)` rồi `readFile` (UTF-8 fatal → `DocumentReadException`).

**`services/document` — `DocumentService`:**

- `changes(tabIds): Promise<{ tabId; kind: 'changed' | 'missing' }[]>` — Tab có handle: `modified` = `null` → `missing`; ≠ mốc đã lưu → `changed`; `modified` ném lỗi → bỏ qua Tab đó.
- `reload(tabId)`: `reread` → `checkSize` → cập nhật `saved` (content, modified) **trước**, rồi `EditorManager.replaceAll` — listener `docChanged` gọi `isDirty` thấy Content khớp nên Tab thành `clean`. `replaceAll` là một transaction nên undo được một bước.
- `ignoreChange(tabId): Promise<boolean>`: `reread` → `saved` = Content + `modified` của file trên đĩa → trả `isDirty` của Tab. "Content đã lưu" luôn là Content trên đĩa nên Tab tự `dirty` khi khác file, và tự `clean` nếu User sửa lại cho khớp.
- `detach(tabId): boolean`: bỏ handle, `saved.content` = `''` (Document mới chưa có file) → trả `isDirty`.

**`stores/workspace` — action mới `detachFile(tabId)`:** gọi `documentService.detach`, patch Tab `{ source: 'new', dirty }` (cùng mẫu `save`: service + patch).

**`views/screens/workspace`:**

- `WorkspaceScreen`: `useEffect` gắn `focus` của `window` → `documentService.changes(id các Tab)`:
  - `missing` → `detachFile(tabId)` + toast `menu.fileMissing`.
  - `changed` → `setDialog((d) => d ?? { kind: 'reload', tabIds })` (đang mở hộp thoại khác thì không chen vào; focus bắn liên tiếp không mở hai lần).
  - Lỗi đi qua `guard` như các thao tác Document khác.
- `ReloadDialog` (ở `dialogs.tsx`, cùng mẫu `ConfirmCloseDialog`): hiện file đầu tiên trong `tabIds` còn Tab; Tải lại → `reload`; Bỏ qua → `setDirty(tabId, await ignoreChange(tabId))`; xử lý xong thì `setDialog` với phần còn lại hoặc `null`.
- i18n: nhóm key `reloadDialog` (`title`, `body`, `bodyDirty`, `reload`, `ignore`) và `menu.fileMissing` ở `pwa/src/i18n/{vi,en}/workspace.json` (GBR-006).

**Bridge desktop (2 hàm mới, theo Mục 10 › Thêm hàm Bridge):**

| Hàm `DesktopApi` | Kênh IPC | Main process |
| --- | --- | --- |
| `fileModified(token): Promise<number \| null>` | `file:modified` | Kiểm tra nguồn gửi + `token` có trong map; `stat(path).mtimeMs`; `ENOENT` → `null`; lỗi khác → reject chỉ với mã lỗi |
| `readFile(token): Promise<{ data: Uint8Array; modified: number }>` | `file:read` | Kiểm tra nguồn gửi + `token`; `readFile` + `stat`; lỗi → reject chỉ với mã lỗi |

`OpenedFile` thêm `modified: number`. Dùng `node:fs/promises` (cấm `*Sync` trong IPC handler).

**Integrates with:** `FileManager` (`pwa/src/systems/file`), `desktop` system (`pwa/src/systems/desktop`), `DocumentService`, `EditorManager.replaceAll`, `useWorkspaceStore`, `main/ipc/file.ts` của desktop.

---

## Files Changed

| File | Operation | Description |
| --- | --- | --- |
| `desktop/src/shared/desktop-api.ts` | Edit | `OpenedFile.modified`; thêm `fileModified`, `readFile` vào `DesktopApi` |
| `desktop/src/shared/ipc.ts` | Edit | Thêm kênh `file:modified`, `file:read` |
| `desktop/src/main/ipc/file.ts` | Edit | `openFiles` gửi kèm `modified`; handler `file:modified`, `file:read` (kiểm tra nguồn gửi, token) |
| `desktop/src/preload/index.cts` | Edit | Ánh xạ `fileModified`, `readFile` → kênh |
| `desktop/test/unittest/main/ipc/file.test.ts` | Edit | Test 2 handler mới: nguồn lạ, token lạ, file mất → `null` |
| `desktop/test/e2e/open-file.spec.ts` | Edit | Mở file qua File association → sửa file trên đĩa → focus → tải lại → Content mới |
| `desktop/package.json`, `desktop/CHANGELOG.md` | Edit | `0.4.1` → `0.5.0` |
| `pwa/src/systems/desktop/index.ts` | Edit | `DesktopFile.modified`; khai báo + bọc `fileModified`, `readFile` |
| `pwa/src/systems/file/index.ts` | Edit | `PickedFile.modified`; `FileManager.modified`, `FileManager.reread`; điền `modified` ở `readHandles`, `fromDrop`, `onLaunch` |
| `pwa/src/services/document.ts` | Edit | `modified` trong `LoadedDocument`/`saved`; cập nhật sau `save`; `changes`, `reload`, `ignoreChange`, `detach` |
| `pwa/src/stores/workspace.ts` | Edit | Action `detachFile` |
| `pwa/src/systems/editor/index.ts` | Edit | Comment `replaceAll`: dùng cho cả Normalize và tải lại |
| `pwa/src/views/screens/workspace/dialogs.tsx` | Edit | `ReloadDialog` |
| `pwa/src/views/screens/workspace/WorkspaceScreen.tsx` | Edit | `DialogState` `reload`; effect `focus`; render `ReloadDialog` |
| `pwa/src/i18n/vi/workspace.json`, `pwa/src/i18n/en/workspace.json` | Edit | Key `reloadDialog.*`, `menu.fileMissing` |
| `pwa/test/unittest/services/document.test.ts` | Edit | Test `changes` (changed / missing), `reload`, `ignoreChange` (dirty khi khác đĩa), `detach`, save không bị báo đổi |
| `pwa/test/unittest/systems/file/*` | Edit | Test `modified`/`reread` với handle giả (nếu file test có sẵn mock handle) |
| `pwa/package.json`, `pwa/CHANGELOG.md` | Edit | `2.4.1` → `2.5.0` |

---

## Implementation Steps

- [x] **1.** Bridge desktop
  - **File:** `desktop/src/shared/*.ts`, `desktop/src/main/ipc/file.ts`, `desktop/src/preload/index.cts`
  - **What to do:** Thêm `modified` vào `OpenedFile` (stat sau khi đọc trong `openFiles`); handler `file:modified`, `file:read` theo bảng Design; ánh xạ trong Preload.
  - **Verify:** `task desktop:build` qua; unit test mới trong `file.test.ts` qua.

- [x] **2.** `pwa` đọc mốc `modified`
  - **File:** `pwa/src/systems/desktop/index.ts`, `pwa/src/systems/file/index.ts`
  - **What to do:** Khai báo lại type Bridge; `FileManager.modified`, `FileManager.reread`; điền `modified` cho mọi đường mở file có handle.
  - **Verify:** Type check `pwa` qua; chạy trên trình duyệt (không có Bridge) không lỗi.

- [x] **3.** `DocumentService` + store
  - **File:** `pwa/src/services/document.ts`, `pwa/src/stores/workspace.ts`
  - **What to do:** Lưu `modified` khi `register`, cập nhật sau `save`/`saveAs`; thêm `changes`, `reload`, `ignoreChange`, `detach`; action `detachFile`.
  - **Verify:** Unit test: file đổi → `changed`; file mất → `missing`; sau `save` → không có; `reload` → Content mới, `isDirty` false; `ignoreChange` → không còn trong `changes`, trả `true` khi Content khác đĩa; `detach` → không còn handle, Save lần sau đi Save As.

- [x] **4.** Hộp thoại và trigger focus
  - **File:** `dialogs.tsx`, `WorkspaceScreen.tsx`, `i18n/{vi,en}/workspace.json`, `systems/editor/index.ts`
  - **What to do:** `ReloadDialog`, `DialogState` `reload`, effect `focus` theo Design; key i18n hai ngôn ngữ.
  - **Verify:** `task dev` trên Chromium: mở file bằng hộp thoại, sửa file bằng editor khác, quay lại tab → hộp thoại hiện; Tải lại / Bỏ qua đúng như Requirements; xoá file rồi quay lại → toast, Tab `dirty`.

- [x] **5.** E2E desktop + version
  - **File:** `desktop/test/e2e/open-file.spec.ts`, `{pwa,desktop}/package.json`, `{pwa,desktop}/CHANGELOG.md`
  - **What to do:** Case E2E theo bảng Files Changed (stub không cần: hộp thoại là của `pwa`); nâng version + changelog.
  - **Verify:** `task desktop:test:e2e` qua.

**✓ Checkpoint:** Trên cả trình duyệt Chromium và app desktop: sửa file gốc bên ngoài → focus lại app → hỏi tải lại; tự Save trong app rồi focus lại → không hỏi; lint, build, unit test, E2E của hai project đều qua.

---

## Result Verification

- [ ] Tab `clean`, file sửa bên ngoài → focus lại app → hộp thoại hiện → Tải lại → Content mới, Tab `clean`, Ctrl+Z quay về Content cũ.
- [ ] Tab `dirty` → hộp thoại có cảnh báo mất thay đổi; Bỏ qua → giữ Content đang soạn, focus lại lần nữa không hỏi.
- [ ] Tab `clean` → Bỏ qua → Tab thành `dirty`; Save → ghi đè file, Tab `clean`.
- [ ] Hai file đổi cùng lúc → hỏi lần lượt hai hộp thoại.
- [ ] Save trong app rồi chuyển cửa sổ qua lại → không hỏi.
- [ ] File gốc bị xoá → toast báo, Tab `dirty`, Content giữ nguyên; Save → hộp thoại chọn nơi lưu; đóng Tab → hỏi lưu (GBR-004).
- [ ] File CRLF sửa bên ngoài (vẫn CRLF) → tải lại giữ CRLF (GBR-001).
- [ ] Firefox (không có handle) → không có hộp thoại, không lỗi console.

**Test command:**
```bash
task lint && task test
task desktop:lint && task desktop:build && task desktop:test && task desktop:test:e2e
```

---

## Notes

| Date | Step | Type | Description |
| --- | --- | --- | --- |
| 2026-12-10 | 3 | ISSUE | `EditorManager` cố định `lineSeparator` lúc tạo editor: file đổi kiểu xuống dòng (LF ↔ CRLF) bên ngoài thì tải lại giữ kiểu cũ. Ghi `// shortcut:` tại `reload`; cần thì tạo lại editor khi kiểu xuống dòng đổi |
| 2026-12-10 | — | QUESTION | User chốt: Bỏ qua → đánh dấu `dirty`; file gốc bị xoá → chuyển thành Document mới chưa lưu |
| 2026-12-10 | 3 | ISSUE | Document bị chuyển thành `new` mà Content rỗng thì `isDirty` = false (không có gì để mất) |
| 2026-12-10 | 3 | DEVIATION | Thêm cờ `saving` trong `DocumentService`: `changes` bỏ qua Tab đang ghi đè file gốc. Focus có thể quay lại giữa lúc lưu (hộp thoại xin quyền ghi của Chromium) → báo nhầm "file bị sửa" |
| 2026-12-10 | 3 | DEVIATION | `reload`, `ignoreChange` trả dirty mới để nơi gọi `setDirty` — `replaceAll` không dispatch khi Content giống nhau nên listener `docChanged` không chạy |
| 2026-12-10 | 4 | DEVIATION | Hộp thoại tải lại đang mở gặp focus mới → thay bằng danh sách mới (thay vì giữ nguyên), để không kẹt khi mọi Tab trong danh sách cũ đã đóng |
| 2026-12-10 | 1 | DEVIATION | Gộp kiểm tra nguồn gửi + token của `file:write`, `file:modified`, `file:read` vào một hàm `fileOf` trong `main/ipc/file.ts`; cập nhật `doc/steering/desktop/structure.md` (danh sách Bridge) |
| 2026-12-10 | 4 | ISSUE | Chưa kiểm tra thủ công trên Chromium (`task dev`, File System Access thật); E2E desktop đã phủ luồng File association |

---

## Open Questions

None.