# Writing Principles — Nguyên tắc viết test case

Đọc 1 lần trước khi bắt đầu bước 2 (Sinh test case). Áp dụng xuyên suốt toàn bộ quá trình sinh test case.

---

## 0. Đối tượng đọc là Tester

Test case được viết để **tester thực hiện**, không phải để developer hay AI đọc. Viết như đang hướng dẫn một người chưa biết gì về code nhưng biết dùng ứng dụng.

- **Viết ở góc nhìn:** QA designer, thao tác như người dùng cuối.
- **Tester dùng để:** làm từng bước và so kết quả pass/fail.
- **Người đọc phụ:** dev, khách hàng nghiệm thu.

**Viết ngắn gọn, tự nhiên, trực tiếp theo hành động và kết quả:**
- ❌ "Invoke the authentication endpoint with invalid credentials" → ✅ "Nhập sai mật khẩu và nhấn Đăng nhập"
- ❌ "Verify the DOM element renders with the correct CSS property" → ✅ "Button 'Lưu' hiển thị màu xanh và có thể click được"
- ❌ "Perform equivalence class validation on the input field" → ✅ "Nhập giá trị ngoài phạm vi cho phép"

**Tránh thuật ngữ kỹ thuật khi có thể diễn đạt bằng ngôn ngữ thông thường:**

| Thay vì | Dùng |
|---------|------|
| "API trả về HTTP 403" | "Hệ thống hiển thị thông báo 'Bạn không có quyền truy cập'" (nếu có UI) |
| "Record được persist vào database" | "Dữ liệu được lưu, hiển thị lại trong danh sách" |
| "Trigger the onSubmit event handler" | "Click nút 'Gửi'" |
| "Null pointer exception" | "Hệ thống hiển thị lỗi" (nếu tester không cần biết loại lỗi) |

> Ngoại lệ: giữ thuật ngữ kỹ thuật khi tester cần biết (VD: test API trực tiếp, test performance với số liệu cụ thể).

---

## 1. Độc lập với implementation

Test case dựa trên **requirement và expected behavior**, không dựa trên cách code được viết.

- Đúng: "Khi nhập email sai format → hệ thống hiển thị message 'Email không hợp lệ'"
- Sai: "Hàm `validateEmail()` trả về false khi input không có dấu @"

Code có thể sai — test case là thước đo đúng/sai dựa trên spec.

> Ngoại lệ: nếu user yêu cầu rõ ràng "gen testcase dựa vào code" → có thể tham chiếu implementation.

---

## 2. Tiêu đề (Title)

Mô tả **hành vi cụ thể** — phải trả lời được "Hệ thống làm gì khi nào?".

**Cấm từ mơ hồ** không kèm chi tiết:
- ❌ "Kiểm tra email hợp lệ" → ✅ "Email chứa ký tự đặc biệt bị từ chối với message lỗi format"
- ❌ "Test login thành công" → ✅ "Đăng nhập với tài khoản active và mật khẩu đúng → redirect về Dashboard"
- ❌ "Validate form đúng" → ✅ "Submit form với tất cả field hợp lệ → record được lưu, hiển thị success toast"

---

## 3. Test Steps

Mỗi bước chỉ **1 action duy nhất**.

- ❌ "Nhập username và click login" → tách thành 2 bước riêng
- ❌ "Điền form và submit" → tách thành nhiều bước

**Bước chỉ chứa thao tác** — không chứa verify/kiểm tra:
- ❌ "Nhập email → kiểm tra field hiển thị" — phần "kiểm tra" thuộc Expected Results
- ✅ "Nhập 'test@' vào field Email"

Thứ tự bước phải mô phỏng đúng thao tác thực tế của user.

---

## 4. Expected Results

Phải **observable và verifiable** — người test nhìn thấy/đo được.

- ❌ "Hệ thống xử lý đúng" → ✅ "Toast message 'Lưu thành công' hiển thị trong 3 giây"
- ❌ "Hiển thị bình thường" → ✅ "Button 'Submit' có background #0066CC, text màu trắng, height 40px"
- ❌ "Data được lưu" → ✅ "Record mới xuất hiện trong danh sách với Name = 'Test', Status = 'Active'"

**Số lượng Expected Results = số lượng Test Steps** (mỗi bước có 1 kết quả tương ứng).

> Nếu 1 bước không có kết quả quan sát được (VD: bước điều hướng chỉ để setup) → ghi "— (setup step)" trong Expected Results tương ứng.

---

## 5. Test Data

Dữ liệu **cụ thể, không placeholder**:

- ❌ `{email}`, `{username}`, `{password}` → ✅ `email: "test@example.com"`, `password: "Abc@12345"`
- ❌ "nhập dữ liệu hợp lệ" → ✅ `name: "Nguyễn Văn A"`, `phone: "0901234567"`

**Với dữ liệu phụ thuộc nguồn tạo khác** (VD: account để login, record đã tồn tại) → mô tả điều kiện cần có, không bịa giá trị:
- ✅ "Cần: 1 tài khoản role Admin đã tồn tại trong hệ thống"
- ✅ "Cần: sản phẩm ID=123 có trạng thái 'Published' trong DB"

---

## 6. Precondition

Mô tả **trạng thái hệ thống cần có** trước khi bắt đầu test steps — không phải step đầu tiên.

- ❌ "Mở trình duyệt và vào trang login" → đây là step, không phải precondition
- ✅ "User đã đăng nhập với role Manager. Tồn tại ít nhất 1 project có trạng thái Active."

Nếu không có precondition đặc biệt → ghi `None`.

---

## 7. Mỗi test case có đúng 1 mục đích

Không gộp nhiều mục đích kiểm tra vào 1 test case:

- ❌ "Verify email validation AND password strength AND login redirect"
- ✅ Tách thành 3 case riêng biệt

**Tiêu chí**: nếu case fail, có thể xác định ngay vấn đề ở đâu mà không cần debug thêm.

---

## 8. Ngôn ngữ và chú thích ngoại ngữ

Dùng ngôn ngữ **nhất quán trong cùng spec**. Nếu spec dùng tiếng Việt → test case dùng tiếng Việt. Nếu spec dùng tiếng Anh → test case dùng tiếng Anh.

Tên field, button, message phải viết **đúng như trong UI/spec** (case-sensitive nếu cần):
- ❌ "Nhấn nút Lưu" nếu trong UI ghi "Save"
- ✅ "Click button 'Save'"

**Khi UI/màn hình dùng ngôn ngữ khác với test case**, bắt buộc chú thích nghĩa ngay sau text ngoại ngữ (dạng `"text gốc" — [dịch nghĩa]`):

- ✅ "Click button '保存' — [Lưu]"
- ✅ "Trường '姓名' — [Họ tên] hiển thị thông báo lỗi '必須項目です' — [Trường bắt buộc]"
- ✅ "Chọn menu '設定' — [Cài đặt] → '通知' — [Thông báo]"

Nguyên tắc: tester phải hiểu được test case mà **không cần biết ngôn ngữ của UI**. Nếu test data là text ngoại ngữ cần nhập vào field → cũng chú thích nghĩa trong Test Data.

---

## 9. Thứ tự trình bày

Trong cùng 1 coverage area, sắp xếp test case theo:
1. **Case chính** (basic, most common)
2. **Case thay đổi** (alternate của case chính)
3. **Theo độ phổ biến** (validate required trước validate format)
4. **Theo luồng sử dụng tự nhiên** (step 1 trước step 2 trong wizard)
