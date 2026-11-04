# Xử lý khi Spec lệch thực tế / Task bị Block

## 1. Khi phát hiện spec lệch với thực tế lúc triển khai

Áp dụng theo mức độ lệch. Trong mọi trường hợp, phải ghi nhận vào bảng "Notes / Deviations" của `tasks.md` (xem `templates/tasks.md`) theo đúng format `[YYYY-MM-DD] [TASK-X.Y] [DEVIATION / ISSUE / QUESTION]: [Mô tả]`.

- **Lệch nhỏ** (không đổi acceptance criteria): agent tự điều chỉnh cách implement cho phù hợp thực tế, ghi 1 dòng loại `DEVIATION` vào Notes/Deviations kèm lý do ngắn, rồi tiếp tục chạy task tiếp theo — không cần dừng lại hỏi.
- **Lệch lớn** (giả định trong `design.md` sai — API không tồn tại, schema khác với mô tả, component không hoạt động như thiết kế): dừng lại, không tự redesign hoặc đoán giải pháp thay thế. Ghi 1 dòng loại `ISSUE` vào Notes/Deviations, báo người dùng, và đề xuất quay lại giai đoạn `design.md` để cập nhật trước khi tiếp tục `tasks.md`.
- **Requirements không khả thi** (không thể đạt acceptance criteria với ràng buộc kỹ thuật/steering hiện tại): dừng lại, không tự hạ tiêu chuẩn hoặc bỏ qua criterion. Ghi 1 dòng loại `QUESTION` vào Notes/Deviations, báo người dùng để xác nhận điều chỉnh `requirements.md` trước khi tiếp tục.

## 2. Khi task bị block bởi dependency

- **Thiếu task tiên quyết do sắp thứ tự sai** (task hiện tại cần kết quả của một task chưa làm, do task list sắp nhầm thứ tự): làm task tiên quyết trước, ghi 1 dòng loại `DEVIATION` vào Notes/Deviations giải thích lý do đổi thứ tự, sau đó cập nhật lại thứ tự cho các task tương tự còn lại trong task list.
- **Task quá lớn, một phần bị block** (một phần của subtask phụ thuộc điều kiện chưa sẵn sàng, phần còn lại làm được ngay): tách task hiện tại thành các subtask nhỏ hơn theo đúng quy tắc "mỗi subtask chỉ làm 1 việc" (xem `templates/tasks.md`), làm phần không bị block trước, ghi 1 dòng loại `DEVIATION` mô tả việc tách task.
- **Phụ thuộc vào phần chưa quyết định** (task cần một quyết định thiết kế mà `design.md` chưa nói rõ hoặc chưa approved): dừng lại, ghi 1 dòng loại `QUESTION` vào Notes/Deviations, hỏi người dùng — không tự đoán hoặc tự chọn quyết định thiết kế mới ngoài phạm vi `design.md` đã approved.

## 3. Khi task yêu cầu vi phạm steering

Nếu implement đúng spec sẽ phá steering về naming, stack, folder/layer, security hoặc coding standards: **dừng lại ngay**, không tự điều chỉnh steering. Ghi 1 dòng loại `QUESTION` vào Notes/Deviations mô tả xung đột cụ thể (spec nói gì, steering nói gì), hỏi người dùng để xác nhận hướng giải quyết — hoặc cập nhật spec, hoặc cập nhật steering, hoặc chấp nhận ngoại lệ có chủ đích.
