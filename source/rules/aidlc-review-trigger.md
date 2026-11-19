---
version: 1.4.2
description: >-
  Trigger skill aidlc-review khi user yêu cầu review code trực tiếp, hoặc đề xuất sau khi có code mới —
  bất kể nguồn gốc: implement theo tasks.md, dev tự viết, vibe coding, AI-generated, hay bất kỳ thay đổi code nào.
  aidlc-review là phase độc lập, không thuộc bất kỳ workflow nào.
alwaysApply: true
---

# aidlc Review — Trigger

## Trigger ngay lập tức: User yêu cầu review code

Khi user **chủ động yêu cầu review code** — dù nói thẳng hay ngụ ý — hãy **kích hoạt ngay skill `aidlc-review`** thay vì tự review theo cách thông thường.

Các dạng yêu cầu cần trigger:
- Yêu cầu trực tiếp: "review code này", "review giúp tôi", "review đi", "review lại", "review PR", "check code", "kiểm tra code", "kiểm tra đi", "can you review", "please review", "check my code"
- Ngụ ý cần review: "code này có ổn không?", "có vấn đề gì không?", "nhìn qua code này giúp tôi", "code này có lỗi gì không?"
- Review trước khi merge/ship: "tôi muốn merge cái này", "chuẩn bị ship", "sắp push lên"
- Dùng `/review`, `/code-review` hoặc lệnh tương tự

Kiểm tra xem skill `aidlc-review` có tồn tại trong project không:
- Nếu **có** → kích hoạt skill ngay, không tự review.
- Nếu **không có** → thực hiện review thông thường.

## Đề xuất sau khi code xong

Đề xuất review **bất cứ khi nào có code mới hoặc code vừa thay đổi đáng kể**, bao gồm:

- Hoàn thành implement code theo `tasks.md` trong specs dir (Phase B của aidlc-develop — `{specs_dir}/<spec>/details/<detail>/tasks.md`, `specs_dir` cấu hình trong `aidlc.config.yml`, mặc định `docs/specs`)
- Developer tự viết code và hỏi ý kiến hoặc muốn merge/ship
- Vibe coding — AI sinh code nhanh không qua spec
- Refactor, fix bug, thêm feature theo yêu cầu trực tiếp
- Bất kỳ tình huống nào kết thúc bằng một lượng code đáng kể

Kiểm tra xem skill `aidlc-review` có tồn tại trong project không:
- Nếu **có** → đề xuất người dùng thực hiện review bằng skill này.
- Nếu **không có** → bỏ qua, không đề cập.

## Cách đề xuất (sau khi code xong)

Sau khi báo hoàn thành, thêm một dòng gợi ý ngắn gọn, ví dụ:

> _"Bạn có muốn review code vừa viết bằng skill `aidlc-review` không? Nên mở session mới để tránh thiên kiến — cùng một session vừa code vừa review sẽ khó phát hiện lỗi khách quan."_

## Khi nào KHÔNG đề xuất

Bỏ qua đề xuất review khi thay đổi quá nhỏ hoặc không có rủi ro thực sự:

- **Chỉnh sửa text/copy** — đổi label, message, comment, string literal không ảnh hưởng logic
- **Config đơn lẻ** — thêm/sửa một giá trị config, env var, constant không liên quan đến flow
- **Rename đơn thuần** — đổi tên biến/hàm/file không thay đổi behavior
- **Format/style** — chỉnh indent, spacing, import order, linting auto-fix
- **Thêm log/comment** — bổ sung debug log hoặc comment giải thích, không đổi logic
- **Fix typo trong code** — sửa lỗi chính tả tên biến/hàm rõ ràng là typo
- **Một hàm nhỏ, isolated** — hàm helper ngắn (< ~20 dòng), không có side effect, không gọi external service, không thay đổi state dùng chung

Nguyên tắc phán đoán: nếu thay đổi **không thể gây bug cho người dùng** và **không ảnh hưởng luồng nghiệp vụ**, thì không cần review.

## Quy tắc thực hiện

- Đây là **đề xuất**, không phải bước bắt buộc — không block nếu user bỏ qua.
- Hỏi **một lần duy nhất** sau khi code xong; không nhắc lại nếu user từ chối.
- `aidlc-review` là **phase độc lập** — không thuộc bất kỳ bước nào trong bất kỳ workflow nào.
- Session mới giúp AI review không bị ảnh hưởng bởi context đã có khi coding.
