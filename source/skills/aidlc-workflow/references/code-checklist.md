# Code Quality Checklist (dùng cho Quality Gate sau coding)

> Dùng danh sách này để agent tự kiểm tra code vừa triển khai từ `tasks.md` trước khi báo hoàn thành cho người dùng.

## 1. Tuân thủ Coding Standards / Conventions

- [ ] Code tuân thủ đúng coding convention đã định trong steering
- [ ] Tên biến, hàm, class đúng naming convention đã định trong steering
- [ ] Cấu trúc file / module đặt đúng vị trí theo quy ước dự án
- [ ] Comment và docstring (nếu có) theo đúng style quy ước
- [ ] Không có code thừa, dead code, hay placeholder chưa được thay thế (ví dụ: `TODO`, `pass`, `// implement me`) trừ khi user yêu cầu

## 2. Tuân thủ cấu trúc thư mục

- [ ] File mới được tạo đúng thư mục theo cấu trúc đã định nghĩa
- [ ] Không tự ý tạo thư mục hoặc layer mới ngoài kiến trúc đã có
- [ ] Import path / module path nhất quán với cấu trúc thư mục thực tế

## 3. Design Principles

- [ ] **Single Responsibility / Separation of Concerns**: mỗi hàm, class, module chỉ làm một việc rõ ràng; không trộn lẫn nhiều trách nhiệm vào cùng một chỗ
- [ ] **DRY (Don't Repeat Yourself)**: không có logic bị lặp lại ở nhiều nơi mà lẽ ra nên extract thành hàm / module dùng chung
- [ ] **KISS (Keep It Simple, Stupid)**: code đủ đơn giản để người khác đọc hiểu được; không dùng abstraction phức tạp khi giải pháp đơn giản hơn đã đủ
- [ ] **YAGNI (You Ain't Gonna Need It)**: không có code / abstraction / feature thừa mà chưa ai yêu cầu; chỉ implement đúng những gì spec đòi hỏi

## 4. Logic và Correctness

- [ ] Logic code khớp đúng với yêu cầu trong spec (không thừa, không thiếu feature)
- [ ] Không có file nào bị sửa ngoài phạm vi yêu cầu
- [ ] **Happy path** chạy đúng end-to-end
- [ ] **Error path** trả response đúng format, đúng convention (status code, error message structure…)
- [ ] Các edge case đã được xử lý (null/empty input, boundary values, concurrent access)
- [ ] Không có hardcode giá trị mà lẽ ra phải lấy từ config / env / constants
- [ ] Side-effect an toàn khi retry (idempotency nếu logic cho phép gọi lại)

## 5. Logging & Observability

- [ ] Có log đủ để debug cho các chức năng quan trọng khi xảy ra lỗi trên production (input, output, error detail)
- [ ] Log level phù hợp (info / warn / error), không log thừa ở mức quá verbose
- [ ] Không log thông tin nhạy cảm (password, token, PII…)

## 6. Security & Safety

- [ ] Không lộ credential, secret, hoặc thông tin nhạy cảm trong code
- [ ] Input từ bên ngoài được validate trước khi sử dụng
- [ ] Không có lỗ hổng phổ biến (SQL injection, path traversal, v.v.)

## 7. Dependency & Integration

- [ ] Version của dependency được cài thêm / update pin cụ thể, không dùng wildcard (`*` hoặc `latest`)
- [ ] Code tích hợp đúng với interface / contract của các module khác trong dự án
- [ ] Không break backward compatibility của API / shared interface trừ khi đã lên kế hoạch
