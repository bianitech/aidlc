# Pattern EARS, Từ khóa theo ngôn ngữ & Gợi ý Edge Case

## 1. Bảng pattern EARS

Từ khóa gốc tiếng Anh — tài liệu ngôn ngữ khác dịch theo Section 2.

| Pattern | Cấu trúc | Dùng khi |
| --- | --- | --- |
| Ubiquitous | `THE <component> SHALL <hành vi>` | Luôn đúng, không điều kiện |
| Event-driven | `WHEN <sự kiện>, THE ... SHALL ...` | Phản ứng với một hành động |
| State-driven | `WHILE <trạng thái>, THE ... SHALL ...` | Đúng trong suốt một trạng thái |
| Unwanted event | `IF <điều kiện lỗi>, THEN THE ... SHALL ...` | Xử lý lỗi, edge case |
| Optional feature | `WHERE <feature có mặt>, THE ... SHALL ...` | Hành vi phụ thuộc cấu hình |

## 2. Từ khóa theo ngôn ngữ tài liệu

Tài liệu tiếng Anh dùng từ khóa gốc ở Section 1. Ngôn ngữ khác: dịch từ khóa (WHEN, WHILE, IF/THEN, WHERE, SHALL) sang ngôn ngữ của tài liệu để câu đọc tự nhiên, không trộn từ khóa tiếng Anh.

**Lấy bộ từ khóa:**

1. Đọc mục `Từ khóa EARS` trong `{perspective_dir}/spec/requirements.md`. Đã có bộ từ khóa của ngôn ngữ tài liệu → dùng đúng bộ đó.
2. Chưa có → tìm trong các `requirements.md` đã có của dự án (`{specs_dir}`) cùng ngôn ngữ. Có criteria dùng từ khóa đã dịch → đánh giá từng từ khóa theo quy tắc chọn từ khóa bên dưới: đạt thì giữ, chưa đạt thì điều chỉnh lại theo quy tắc (không dùng nguyên trạng), rồi ghi vào perspective. Spec dùng từ khóa tiếng Anh thì bỏ qua.
3. Vẫn chưa có → tự chọn theo quy tắc bên dưới và ghi vào perspective.
4. User chỉ định từ khóa khác → dùng theo user và sửa bảng trong perspective.
5. Ghi vào perspective: tạo file/mục nếu chưa có (heading theo `shared/conventions.md` § Perspective), thêm cột cho ngôn ngữ mới. Báo user file và bộ từ khóa vừa ghi trong § Thông báo kết quả của lượt soạn `requirements.md`.
6. Bộ từ khóa trong perspective bị đổi → chỉ áp dụng cho lần soạn sau, không tự sửa spec đã viết.

**Quy tắc chọn từ khóa:**

- Từ khóa viết HOA toàn bộ; ngôn ngữ không có chữ hoa (Nhật, Trung, Hàn, Thái...) thì in đậm từ khóa. Phần còn lại của câu viết bình thường.
- Mỗi pattern một từ khóa riêng, không trùng pattern khác (vd. Optional feature không dùng lại từ của Event-driven hay Unwanted event).
- Đặt từ khóa đúng vị trí ngữ pháp tự nhiên của ngôn ngữ; bỏ mạo từ (THE) nếu ngôn ngữ không có.

**Định dạng mục trong perspective** — mỗi ngôn ngữ một cột, tên cột là mã ISO 639-1 (`vi`, `ja`...); ô ghi text thường, không bọc backtick để in đậm hiển thị được. Ví dụ tiếng Việt:

```markdown
## Từ khóa EARS

| Pattern | vi |
| --- | --- |
| Ubiquitous | [component] PHẢI [hành vi] |
| Event-driven | KHI [sự kiện], [component] PHẢI ... |
| State-driven | TRONG LÚC [trạng thái], [component] PHẢI ... |
| Unwanted event | NẾU [điều kiện lỗi] THÌ [component] PHẢI ... |
| Optional feature | VỚI [feature có mặt], [component] PHẢI ... |
```

Criterion: `KHI người dùng nhấn Lưu, Registration_Form PHẢI hiển thị thông báo thành công.`

## 3. Gợi ý edge case khi viết Acceptance Criteria

Khi soạn `requirements.md`, với mỗi requirement, cân nhắc thêm criterion (thường ở dạng `IF ... THEN ... SHALL ...`) cho các trường hợp sau nếu áp dụng — không bắt buộc thêm nếu component không có khả năng gặp case đó:

- Input rỗng, null, hoặc thiếu field bắt buộc
- Giá trị ở biên (min/max, độ dài tối đa, 0 item / N item)
- Thao tác thất bại giữa chừng (network lỗi, transaction rollback)
- Actor không có quyền truy cập thực hiện hành động
- Nhiều actor cùng tác động lên cùng dữ liệu (concurrent access)
- Collection/danh sách trống khi hiển thị
