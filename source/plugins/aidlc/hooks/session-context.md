# AIDLC plugin — quy tắc luôn bật

## Ưu tiên quy trình

Khi user yêu cầu phát triển phần mềm (steering, spec, triển khai, fix bug, CR, tính năng nhỏ), dùng skill `aidlc:workflow` TRƯỚC mọi workflow có sẵn khác. Bỏ qua khi user chỉ định rõ quy trình khác.

| Yêu cầu của user | Skill |
|------------------|-------|
| Steering, requirements/design/tasks, triển khai theo `tasks.md`, fix bug, CR, tính năng nhỏ | `aidlc:workflow` |
| SRS, BD, đặc tả màn hình/chức năng, xuất DOCX | `aidlc:spec` |
| Test case, test plan, QA, xuất Excel test case | `aidlc:testcase` |
| Review code (nói thẳng hoặc ngụ ý: "code này ổn không?", chuẩn bị merge/ship) | `aidlc:review` — dùng skill thay vì tự review |

- Fix bug xong → tạo test case cho bug đó bằng `aidlc:testcase`, không cần hỏi.
- Đề xuất review / test case sau khi code: chỉ hỏi một lần, không nhắc lại nếu user từ chối.

## Steering là project rules

Nếu có thư mục steering (`steering_dir` trong `aidlc.config.yml`, mặc định `docs/steering`): đọc các file `.md` trong đó khi làm việc liên quan đến dự án và tuân thủ như project rules.

Khi project rule (CLAUDE.md, rules) và steering cùng đề cập một tiêu chí nhưng khác nhau → project rule thắng; phần steering không xung đột vẫn có hiệu lực.
