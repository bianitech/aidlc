---
name: checklist-code-{tên chức năng, kebab-case}
version: 1.0.0
description: {Tóm tắt 1 câu phạm vi review — tính năng nào, code gì đang được checklist này soát xét}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Checklist review Coding cho {tên chức năng}

Checklist này dùng để developer tự kiểm tra trước khi chấp nhận code do AI sinh ra.

## 1 Tuân thủ Coding Standards / Conventions

- [ ] Tên biến, hàm, class đúng naming convention đã định trong steering
- [ ] Cấu trúc file / module đặt đúng vị trí theo quy ước dự án
- [ ] Comment và docstring (nếu có) theo đúng style quy ước
- [ ] Không có code thừa, dead code, hay placeholder chưa được thay thế (ví dụ: `TODO`, `pass`, `// implement me`)

## 2 Tuân thủ cấu trúc thư mục

- [ ] File mới được tạo đúng thư mục theo cấu trúc đã định nghĩa
- [ ] Không tự ý tạo thư mục hoặc layer mới ngoài kiến trúc đã có
- [ ] Import path / module path nhất quán với cấu trúc thư mục thực tế

## 3 Design Principles

- [ ] **Single Responsibility / Separation of Concerns**: mỗi hàm, class, module chỉ làm một việc rõ ràng; không trộn lẫn nhiều trách nhiệm vào cùng một chỗ
- [ ] **DRY (Don't Repeat Yourself)**: không có logic bị lặp lại ở nhiều nơi mà lẽ ra nên extract thành hàm / module dùng chung
- [ ] **KISS (Keep It Simple, Stupid)**: code đủ đơn giản để người khác đọc hiểu được; không dùng abstraction phức tạp khi giải pháp đơn giản hơn đã đủ
- [ ] **YAGNI (You Ain't Gonna Need It)**: không có code / abstraction / feature thừa mà chưa ai yêu cầu; chỉ implement đúng những gì spec đòi hỏi

## 4 Logic và Correctness

- [ ] Logic code khớp đúng với yêu cầu trong spec (không thừa, không thiếu feature)
- [ ] **Happy path** chạy đúng end-to-end
- [ ] **Error path** trả response đúng format, đúng convention (status code, error message structure…)
- [ ] Các edge case đã được xử lý (null/empty input, boundary values, concurrent access)
- [ ] Không có hardcode giá trị mà lẽ ra phải lấy từ config / env / constants
- [ ] Side-effect an toàn khi retry (idempotency nếu logic cho phép gọi lại)

## 5 Logging & Observability

- [ ] Có log đủ để debug khi xảy ra lỗi trên production (input, output, error detail)
- [ ] Log level phù hợp (info / warn / error), không log thừa ở mức quá verbose
- [ ] Không log thông tin nhạy cảm (password, token, PII…)

## 6 Security & Safety

- [ ] Không lộ credential, secret, hoặc thông tin nhạy cảm trong code
- [ ] Input từ bên ngoài được validate trước khi sử dụng
- [ ] Không có lỗ hổng phổ biến phù hợp với loại code đang review (SQL injection, path traversal, v.v.)

## 7 Dependency & Integration

- [ ] Các thư viện / package được thêm vào là có chủ đích, không phải AI tự thêm tuỳ tiện
- [ ] Thư viện mới đã được **thông báo và xác nhận** với leader / BrSE / khách hàng trước khi sử dụng
- [ ] Thư viện mới đã được **đánh giá chất lượng**: số star, độ phổ biến, thời gian maintain gần nhất, license tương thích với dự án
- [ ] Version của dependency được pin cụ thể, không dùng wildcard (`*` hoặc `latest`)
- [ ] Code tích hợp đúng với interface / contract của các module khác trong dự án
- [ ] Không break backward compatibility của API / shared interface trừ khi đã lên kế hoạch

## 8 Tổng thể

- [ ] Toàn bộ thay đổi đã được đọc qua ít nhất một lần (không chỉ nhìn summary của AI)
- [ ] Không có file nào bị AI sửa ngoài phạm vi yêu cầu
- [ ] Kết quả cuối cùng build / chạy được (đã verify bằng build hoặc test tối thiểu)
- [ ] **Regression**: test hiện có vẫn pass, chức năng cũ không bị break
- [ ] **Documentation**: nếu behavior thay đổi, README / API docs / changelog đã được cập nhật tương ứng
