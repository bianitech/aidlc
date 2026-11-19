---
version: 1.2.0
description: Nguyên tắc lập trình (cấu trúc source, KISS, DRY, Single Responsibility, YAGNI, coding convention) áp dụng khi viết, sửa, refactor hoặc review code
alwaysApply: true
---

# Nguyên tắc lập trình

Cấu trúc source code và Coding convention là ràng buộc bắt buộc; các nguyên tắc còn lại áp dụng trong phạm vi ràng buộc đó.

| Nguyên tắc | Quy tắc |
|---|---|
| **Cấu trúc source code** | Đặt file, thư mục, module đúng cấu trúc hiện có của dự án. Không tự tạo cấu trúc mới khi chưa được yêu cầu. |
| **KISS** | Chọn cách đơn giản nhất chạy đúng. |
| **DRY** | Cùng một logic nghiệp vụ lặp từ 2 nơi trở lên thì đưa về một chỗ, đặt đúng lớp theo cấu trúc dự án. Code chỉ giống nhau về hình thức thì không gộp, không thêm flag hoặc tham số để gộp. |
| **Single Responsibility** | Mỗi class chỉ làm việc của lớp mình theo kiến trúc phân lớp của dự án; mỗi hàm làm 1 việc. Class có nhiều lý do để sửa thì tách. |
| **YAGNI** | Chỉ viết code cho yêu cầu hiện tại. Không viết sẵn tham số, cấu hình, hàm "để sau này dùng"; xóa code không còn được gọi. |
| **Coding convention** | Tuân thủ convention của dự án (đặt tên, format, lint, pattern sẵn có). Không có quy định thì theo phong cách code xung quanh. |
