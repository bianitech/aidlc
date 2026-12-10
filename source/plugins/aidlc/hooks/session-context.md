# AIDLC plugin — quy tắc luôn bật

## Ưu tiên quy trình

Khi user yêu cầu phát triển phần mềm (steering, spec, triển khai, fix bug, CR, tính năng nhỏ), dùng skill `aidlc:develop` TRƯỚC mọi workflow có sẵn khác. Bỏ qua khi user chỉ định rõ quy trình khác.

| Yêu cầu của user | Skill |
|------------------|-------|
| Steering, requirements/design/tasks, triển khai theo `tasks.md`, fix bug, "lỗi", "crash", hotfix, CR, tính năng nhỏ | `aidlc:develop` |
| SRS, BD, đặc tả màn hình/chức năng, xuất DOCX | `aidlc:spec` |
| Test case, "gen test case", test plan, QA, xuất Excel test case | `aidlc:testcase` |
| Review code (nói thẳng: "review đi", "check code"; hoặc ngụ ý: "code này ổn không?", chuẩn bị merge/ship/push) | `aidlc:review` — dùng skill thay vì tự review |
| Tổng hợp retro, cập nhật perspective từ retro log, feedback cho skill | `aidlc:retro` |

- Đề xuất review / test case sau khi code: chỉ hỏi một lần, không nhắc lại nếu user từ chối.

## Steering là project rules

Nếu có thư mục steering (`steering_dir` trong `aidlc.config.yml`, mặc định `docs/steerings`): **trước khi phân tích, thiết kế, lên giải pháp hoặc sửa code cho dự án, PHẢI đọc steering, kể cả với thay đổi nhỏ, việc làm theo mockup hay Vibe code. Không được tự đánh giá là "nhỏ" để bỏ qua.** Đọc `overview.md` và `product.md` của project đang làm (`{steering_dir}/{project}/product.md`; project = phần trước `_` của tên detail, hoặc project có đường dẫn code chứa file đang sửa theo `overview.md`; không rõ → hỏi user; tài liệu xuyên project → đọc steering của mọi project bị đụng). `product.md` là điểm vào: các file steering khác (`tech.md`, `structure.md`, `details/*.md`) chỉ đọc khi việc đang làm khớp cột "Khi nào đọc" ở Section 0 (Bản đồ steering); có viết hoặc sửa code thì luôn đọc `tech.md` và `structure.md`. Tuân thủ steering như project rules.

Khi project rule (CLAUDE.md, rules) và steering cùng đề cập một tiêu chí nhưng khác nhau → project rule thắng; phần steering không xung đột vẫn có hiệu lực.
