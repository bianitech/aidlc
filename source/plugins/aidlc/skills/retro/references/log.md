# aidlc:retro — Ghi retro log

Stop hook gọi file này khi lượt vừa rồi sửa lại file đã sửa ở lượt trước trong phiên dùng skill aidlc, hoặc có sửa code mà cả phiên chưa đọc steering. User cũng có thể yêu cầu trực tiếp ("ghi retro").

**Ghi im lặng:** không hỏi user, không giải thích. Ghi xong chỉ báo một dòng: `Đã ghi retro: {đường dẫn file}`. Không ghi thì kết thúc, không nói gì.

## Khi nào ghi

Ghi khi tin nhắn gần nhất của user chỉ ra output (tài liệu hoặc code) do skill aidlc tạo trong phiên này bị sai, thiếu, thừa hoặc không đúng ý, và AI phải sửa.

Stop hook báo **vi phạm steering** (sửa code khi phiên chưa đọc steering) → luôn ghi một issue, không cần user sửa: `skill: steering-rule`, `artifact`: các file code đã sửa, `what: Sửa code khi chưa đọc steering`, `evidence: "Stop hook: chưa đọc steering"`, `root_cause: not-followed`, `target: feedback`. Mục đích là thống kê mức độ vi phạm.

Không ghi khi:
- User đổi ý hoặc thêm yêu cầu mới. Output không sai, chỉ là yêu cầu khác đi.
- User chỉ hỏi, hoặc duyệt output ("ok", "tiếp đi").
- Issue đã có trong file log của phiên này.

## File

- `{retro_dir}`: key `retro_dir` trong `aidlc.config.yml` ở project root. Mặc định là `docs/retro`.
- Tìm `{retro_dir}/*-{session}.yml`. Có thì thêm issue vào cuối `issues`. Chưa có thì tạo `{retro_dir}/{YYYY-MM-DD}-{session}.yml`.

```yaml
session: abcdef12
date: 2026-11-04
issues:
  - id: 1
    date: 2026-11-04
    skill: develop/fixbug            # skill/flow sinh output bị sửa
    skill_version: 3.2.0             # version trong front-matter SKILL.md đã nạp
    artifact: docs/specs/auth/details/web/fixbug_login.md
    what: Không kiểm tra token null trước khi đề xuất fix
    evidence: "còn trường hợp token null thì sao?"
    root_cause: skill-gap            # project-pref | skill-gap | not-followed | one-off
    lesson: Liệt kê edge case (null, rỗng, giá trị biên) trước khi đề xuất fix
    target: feedback                 # perspective:<file> | feedback | none
    status: new                      # new | applied | skipped
```

Một lượt user sửa nhiều điểm khác nhau thì ghi mỗi điểm thành một issue.

## Phân loại

| `root_cause` | Khi nào | `target` |
|--------------|---------|----------|
| `project-pref` | Cách làm riêng của dự án này: thuật ngữ, mức chi tiết, quy ước, trọng tâm | `perspective:<file>`, với file lấy theo bảng trong `shared/conventions.md` § Perspective (vd. `perspective:spec/fixbug.md`) |
| `skill-gap` | Skill thiếu hoặc mơ hồ, dự án nào dùng skill này cũng sẽ gặp | `feedback` |
| `not-followed` | Skill đã quy định nhưng AI không làm theo | `feedback` |
| `one-off` | Chỉ đúng cho feature này, hoặc là sai requirement/dữ liệu nghiệp vụ (vd. "max 50 ký tự chứ không phải 100"; xem `shared/conventions.md` § Perspective) | `none`, và đặt `status: skipped` |

## Cách viết

- `evidence`: trích ngắn nguyên văn câu của user. Không chép mật khẩu, token hay dữ liệu khách hàng.
- `lesson`: một câu dạng quy tắc, dùng được cho lần sau, không gắn với tên feature.
- `what`: output sai ở điểm nào, một câu.
