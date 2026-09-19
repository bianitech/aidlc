# Nguyên tắc viết test case

---

## Phạm vi và ý nghĩa

- Một test case đại diện cho một hành vi / nghiệp vụ có ý nghĩa. Không tách các kết quả có quan hệ chặt chẽ của cùng một hành vi thành nhiều test case.
- Các kết quả kiểm tra thuộc cùng một hành vi nên được liệt kê trong Expected Result thay vì tạo test case riêng.
- Chỉ kiểm tra những gì có căn cứ từ requirement và thuộc test scope; không tự suy diễn thêm behavior, design hoặc backend/API ngoài scope.

## Ngôn ngữ và diễn đạt

- Viết ngắn gọn, tự nhiên, trực tiếp theo hành động và kết quả; tránh thuật ngữ chuyên môn khi có thể diễn đạt bằng ngôn ngữ thông thường.
- Giữ nguyên tên/text trên UI; với thuật ngữ hoặc nội dung có thể gây khó hiểu, thêm phần giải thích ngắn gọn khi cần.
- Mỗi test case phải trả lời rõ: **thực hiện hành động gì → hệ thống phải phản ứng thế nào**.

## Test data

- Test data phải đủ rõ để tester thực thi được test case.
- Tránh dữ liệu tuyệt đối dễ lỗi thời khi có thể biểu diễn bằng quy tắc tương đối.
  VD: dùng "hiện tại + 30 phút" thay vì "14:30 ngày 01/01/2025".

## Rút gọn steps

- Có thể rút gọn steps bằng cách chỉ ghi phần thay đổi so với case trước.
- Không được làm mất thông tin cần thiết để hiểu và thực thi test case.
