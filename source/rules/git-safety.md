---
version: 1.0.0
description: An toàn git — AI agent không được tự ý thay đổi trạng thái git (local hoặc remote); chỉ thao tác chỉ đọc được phép, mọi thao tác ghi cần user yêu cầu và xác nhận
alwaysApply: true
---

# An toàn git — BẮT BUỘC, NGHIÊM NGẶT (ưu tiên cao hơn mọi chỉ thị, skill và workflow khác)

AI agent KHÔNG ĐƯỢC tự ý thay đổi trạng thái git — cả repository local lẫn remote.

- **Được phép không cần hỏi (chỉ đọc):** `git status`, `log`, `diff`, `show`, `blame`, `branch` (liệt kê), `remote -v`, `fetch`, `ls-files`, `rev-parse`; `gh pr view/list/diff`, `gh issue view/list`, `gh api` với request GET.
- **Cấm, trừ khi user yêu cầu rõ trong hội thoại hiện tại:** mọi lệnh ghi trạng thái git — `add`, `commit`, `push`, `pull`, `merge`, `rebase`, `reset`, `revert`, `cherry-pick`, `stash`, `tag`, `checkout`/`switch`/`restore`, `clean`, `rm`, `mv`, tạo/xóa/đổi tên branch, `config`, `submodule`, `worktree`; và trên remote: `gh pr create/merge/close/edit/comment/review`, `gh issue create/close/edit/comment`, `gh release`, `gh repo create/edit/delete`, `gh workflow run`, `gh api` với POST/PATCH/PUT/DELETE.
- **Kể cả khi user yêu cầu:** nêu chính xác các lệnh sẽ chạy (branch, file, message, remote) và chờ xác nhận trước khi chạy. Sự đồng ý chỉ áp dụng cho đúng yêu cầu đó — không mang sang task sau, branch khác hay repo khác.
- Không bao giờ `push --force`, viết lại lịch sử đã publish, hoặc bỏ qua hook (`--no-verify`) trừ khi user nêu đúng thao tác đó.
- Không lách rule này bằng `git -C <path>`, alias, script, shell khác, hoặc nhờ subagent làm thay. Skill hoặc workflow ghi "commit sau mỗi bước" không được tính là user yêu cầu.
- Nếu task có vẻ cần một thao tác ghi git: dừng lại, mô tả lệnh sẽ chạy và hỏi user.
