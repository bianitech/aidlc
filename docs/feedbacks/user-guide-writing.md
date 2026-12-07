# Feedback — Viết tài liệu hướng dẫn

Tổng hợp từ feedback khi viết `README.vi.md` của plugin aidlc. Áp dụng khi viết README, hướng dẫn cài đặt, hướng dẫn sử dụng.

## 1. Nêu bài toán trước khi giới thiệu giải pháp

- Mở đầu bằng bài toán tổng quát mà sản phẩm hướng đến, kèm ví dụ cụ thể. VD: "Plugin hướng đến xử lý bài toán tổng quát: một hệ thống gồm nhiều project do nhiều team phụ trách. VD: hệ thống bán hàng gồm API, dashboard, trang bán hàng, app mobile."
- Sau đó mới nói sản phẩm giải quyết bài toán đó thế nào.
- Bài toán là trường hợp tổng quát thì thêm lưu ý cho trường hợp đơn giản. VD: "Plugin vẫn hoạt động bình thường với dự án đơn lẻ."

## 2. Nêu rõ giả định và cách áp dụng cho trường hợp khác

- Quy trình mô tả theo vai trò thì nêu giả định về team (có những vai trò nào).
- Nói rõ cách áp dụng khi một người kiêm nhiều vai trò: người đó thực hiện mọi hoạt động ứng với các vai trò mình đảm nhận.
- Hướng dẫn chọn sẵn một phương án mặc định (VD: scope cài đặt) thì nói đó là lựa chọn của hướng dẫn, người đọc có thể chọn khác. VD: "Hướng dẫn dưới đây cài ở scope user. Bạn có thể chọn scope khác khi cài."

## 3. Mọi mục và nội dung đều có tiêu đề và lời dẫn

- Không để bảng, danh sách, lệnh xuất hiện ngay sau tiêu đề hoặc giữa đoạn mà không có câu dẫn.
- Nội dung quan trọng (VD: danh sách skill, tính năng) phải có tiêu đề riêng, không nằm lẫn trong đoạn mở đầu.
- Lời dẫn trả lời các câu hỏi người đọc cần biết:
  - Đây là gì?
  - Dùng để làm gì, vì sao nên dùng / nên làm?
  - Không làm thì sao? (VD: không có file cấu hình thì dùng giá trị mặc định)
  - Các mục con là các bước làm lần lượt, hay các lựa chọn thay thế nhau?
- Mục tùy chọn thì nói rõ là tùy chọn và vì sao vẫn nên làm.

## 4. Cấu trúc mục phản ánh đúng quan hệ nội dung

- Các bước tuần tự mới là các mục cùng cấp (2.1 → 2.2 → 2.3).
- Các cách làm thay thế nhau thì gom vào **một** mục, mỗi cách là một lựa chọn con (VD: "Cách 1 / Cách 2 / Cách 3"), kèm câu dẫn "Chọn **một** trong các cách sau".
- Đổi số mục thì cập nhật mục lục và mọi tham chiếu "mục X.Y" trong tài liệu.

## 5. Chỉ viết thông tin người đọc cần để hành động

- Mô tả người dùng làm gì và nhận được gì; bỏ chi tiết triển khai nội bộ mà người dùng không thao tác tới: đường dẫn file cấu hình nội bộ, tên hook, cơ chế bên trong.
- Sai: "Repo này là marketplace `biani-aidlc` (khai báo ở `.claude-plugin/marketplace.json`). Chạy ở thư mục bất kỳ:"
- Đúng: "Repo này đã được setup như một Claude marketplace. Để cài đặt, chạy các lệnh sau ở thư mục bất kỳ:"
- Một thông tin chỉ viết ở một chỗ; không lặp lại ở nhiều mục.

## Checklist

- [ ] Có mô tả bài toán tổng quát + ví dụ + lưu ý cho trường hợp đơn giản
- [ ] Nêu giả định (vai trò, lựa chọn mặc định) và cách áp dụng khi khác giả định
- [ ] Mọi mục, bảng, danh sách, lệnh đều có tiêu đề / lời dẫn
- [ ] Lời dẫn trả lời: là gì, để làm gì, không làm thì sao, tuần tự hay lựa chọn
- [ ] Các lựa chọn thay thế được gom thành option con, không ngang hàng với các bước
- [ ] Không có chi tiết nội bộ người dùng không cần (đường dẫn file nội bộ, tên hook, cơ chế)
- [ ] Mục lục và tham chiếu số mục khớp với cấu trúc hiện tại
