# Pattern EARS & Gợi ý Edge Case

## 1. Bảng pattern EARS

| Pattern | Cấu trúc | Dùng khi |
| --- | --- | --- |
| Ubiquitous | `THE <component> SHALL <hành vi>` | Luôn đúng, không điều kiện |
| Event-driven | `WHEN <sự kiện>, THE ... SHALL ...` | Phản ứng với một hành động |
| State-driven | `WHILE <trạng thái>, THE ... SHALL ...` | Đúng trong suốt một trạng thái |
| Unwanted event | `IF <điều kiện lỗi>, THEN THE ... SHALL ...` | Xử lý lỗi, edge case |
| Optional feature | `WHERE <feature có mặt>, THE ... SHALL ...` | Hành vi phụ thuộc cấu hình |

## 2. Gợi ý edge case khi viết Acceptance Criteria

Khi soạn `requirements.md`, với mỗi requirement, cân nhắc thêm criterion (thường ở dạng `IF ... THEN ... SHALL ...`) cho các trường hợp sau nếu áp dụng — không bắt buộc thêm nếu component không có khả năng gặp case đó:

- Input rỗng, null, hoặc thiếu field bắt buộc
- Giá trị ở biên (min/max, độ dài tối đa, 0 item / N item)
- Thao tác thất bại giữa chừng (network lỗi, transaction rollback)
- Actor không có quyền truy cập thực hiện hành động
- Nhiều actor cùng tác động lên cùng dữ liệu (concurrent access)
- Collection/danh sách trống khi hiển thị
