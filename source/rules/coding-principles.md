---
version: 1.0.0
description: Nguyên tắc lập trình KISS, DRY, Single Responsibility, YAGNI áp dụng khi viết, sửa, refactor hoặc review code
alwaysApply: true
---

# Nguyên tắc lập trình

| Nguyên tắc | Quy tắc |
|---|---|
| **KISS** | Chọn cách đơn giản nhất chạy đúng. |
| **DRY** | Logic lặp từ 2 nơi trở lên đưa về một chỗ. |
| **Single Responsibility** | Mỗi class chỉ làm việc của lớp mình theo kiến trúc phân lớp của dự án (xem steering `structure.md`); mỗi hàm làm 1 việc. Class có nhiều lý do để sửa thì tách. |
| **YAGNI** | Chỉ viết code cho yêu cầu đã có trong spec. Không viết sẵn tham số, cấu hình, hàm "để sau này dùng"; xóa code không còn được gọi. |
