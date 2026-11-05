# Code Criteria

> Các tiêu chí này dùng ở hai điểm: (1) **khi viết code** ở Phase B — B3 (`spec-flow.md`) — code theo tiêu chí ngay từ đầu; (2) **final check** ở B4 — rà lại lần cuối trước khi báo hoàn thành. Tiêu chí nào không pass thì sửa code rồi verify lại đúng tiêu chí đó, không cần chạy lại toàn bộ danh sách.

## 1. Coding conventions & cấu trúc

Code tuân thủ đúng naming, style, và cấu trúc file đã định trong steering. File mới đặt đúng thư mục; **không tự tạo layer/thư mục mới ngoài kiến trúc đã có**; import path nhất quán với cấu trúc thực tế. Không có dead code, TODO, hay placeholder chưa được thay thế.

## 2. Đúng phạm vi spec

Logic khớp chính xác với requirements — không thiếu feature, không thêm feature ngoài spec. Không có file nào bị sửa ngoài phạm vi task.

## 3. Clean code

- **SRP ở mức hàm:** mỗi hàm/class làm một việc rõ ràng, không phình trách nhiệm.
- **DRY:** không copy-paste logic; phần lặp lại nên extract thành hàm/module dùng chung.
- **Đơn giản & không thừa (KISS/YAGNI):** chọn giải pháp đơn giản nhất đủ dùng; không thêm abstraction/tham số/nhánh cho tình huống chưa ai yêu cầu.

## 4. Correctness

Happy path chạy đúng end-to-end. Error path trả response đúng format và convention đã định trong design. Edge case được xử lý: null/empty input, boundary values, và concurrent access (khi áp dụng).

## 5. Không hardcode

Giá trị cấu hình lấy từ config / env / constants, không nhúng thẳng trong code.

## 6. Logging

Các sự kiện quan trọng được log theo chiến lược đã định trong design. Log level phù hợp. Không log thông tin nhạy cảm (password, token, PII).

## 7. Security

Không lộ credential hay secret trong code. Input từ bên ngoài được validate đúng layer đã định trong design, tránh các lỗ hổng phổ biến (SQL injection, path traversal, v.v.).

## 8. Dependency

Version của dependency mới được pin cụ thể (không dùng `*` hay `latest`). Không break backward compatibility của shared interface trừ khi design đã định rõ migration path.
