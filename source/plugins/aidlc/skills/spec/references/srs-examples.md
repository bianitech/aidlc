# Ví dụ — Good vs Bad

Tài liệu tham chiếu minh họa cách viết đúng và sai cho từng loại artifact trong SRS.
Đọc file này khi cần kiểm tra chất lượng output hoặc khi không chắc về format.

---

## Business Rule

> Định nghĩa, quy tắc và pattern BR → FR đầy đủ: `./br-fr-guidelines.md`.

❌ **Bad — mơ hồ, mô tả hệ thống thay vì rule:**
```
### BR-001
- **Rule:** Hệ thống phải xử lý đăng nhập một cách an toàn và hợp lý
- **Note:**
```

❌ **Bad — hành vi UI trong BR:**
```
### BR-001
- **Rule:** Khi user nhập sai mật khẩu 5 lần, hệ thống hiển thị popup báo khóa tài khoản.
```

✅ **Good — rule nghiệp vụ, rõ boundary và điều kiện reset:**
```
### BR-001
- **Rule:** Tài khoản bị khóa 30 phút khi nhập sai mật khẩu 5 lần liên tiếp. Số lần sai được tính lại từ 0 sau mỗi lần đăng nhập thành công.
- **Source:** URD mục 3.2 "Security Requirements"
- **Note:** Áp dụng cho mọi hình thức đăng nhập.
```

✅ **FR thực thi BR-001 — tham chiếu, không chép con số:**
```
### FR-02
- **Trigger:** User nhấn "Đăng nhập" (UI-03)
- **Main Flow:**
  1. Kiểm tra thông tin đăng nhập
  2. Nếu đúng → đưa user vào màn hình Trang chủ
- **Alternative / Error:**
  - Sai mật khẩu → hiển thị ERR-001
  - Tài khoản đang bị khóa (theo BR-001) → hiển thị ERR-002, không cho đăng nhập
```

---

## Functional Requirement

❌ **Bad:**
```
### FR-01
- **Trigger:** User submit form
- **Main Flow:** Hệ thống xử lý dữ liệu và trả kết quả
- **Alternative / Error:** Không có ngoại lệ
- **Note:**
```

✅ **Good:**
```
### FR-01
- **Trigger:** User click nút "Đăng ký" (UI-05)
- **Main Flow:**
  1. Kiểm tra tất cả field theo validation của UI-01 → UI-04
  2. Gửi thông tin đăng ký lên hệ thống (địa chỉ email, mật khẩu, họ tên đầy đủ)
  3. Nếu đăng ký thành công → hiển thị màn hình "Đăng ký thành công"
  4. Gửi email xác nhận đến địa chỉ email đã đăng ký (theo BR-003)
- **Alternative / Error:**
  - Email đã tồn tại → hiển thị ERR-002
  - Lỗi hệ thống → hiển thị ERR-003, ghi nhận sự kiện lỗi (LOG-01)
  - Không nhận được phản hồi sau 10 giây → hiển thị ERR-004, cho phép thử lại
- **Source:** URD mục 2.1 "User Registration"
- **Note:** Mật khẩu phải được mã hóa trước khi lưu (tech constraint bắt buộc từ security team)
```

---

## UI Component

❌ **Bad — field Format chứa CSS style, và gộp nhiều sub-element vào 1 UI-NN:**
```
### UI-16
- **Desc:** List item trong Coming Next
- **Label:** N/A
- **Value:** album_cover_url (64×64px), date_time (format "YYYY/MM/DD HH:MM ~"), party_title
- **Control type:** list item (tappable)
- **Format:** Card nền trắng, bo góc 12px, border gray-200, shadow-sm, padding 8px, thumbnail 64×64px bên trái
- **Behavior:** FR-05 (tap → xem chi tiết party)
- **Note:** Date format hiển thị đầy đủ ngày tháng năm theo wireframe.
```

✅ **Good — container + sub-element tách riêng, Format chỉ là data format:**
```
### UI-16
- **Desc:** Card item trong danh sách Coming Next — container tappable chứa thông tin party
- **Label:** N/A
- **Value:** N/A (container)
- **Control type:** list item (tappable)
- **Format:**
- **Behavior:** FR-05 (tap → xem chi tiết party)
- **Note:** Nền trắng, bo góc 12px, border gray-200, shadow-sm, padding 8px

### UI-17
- **Desc:** Ảnh bìa album của party, hiển thị bên trái card
- **Label:** N/A
- **Value:** Ảnh bìa album của party
- **Control type:** image
- **Format:**
- **Behavior:** N/A
- **Note:** Kích thước hiển thị 64×64px, object-fit cover

### UI-18
- **Desc:** Tiêu đề party
- **Label:** N/A
- **Value:** Tên party
- **Control type:** text
- **Format:**
- **Behavior:** N/A
- **Note:**

### UI-19
- **Desc:** Ngày và giờ tổ chức party
- **Label:** N/A
- **Value:** Ngày và giờ tổ chức party
- **Control type:** text
- **Format:** YYYY/MM/DD HH:MM ~
- **Behavior:** N/A
- **Note:**
```

✅ **Good — input đơn:**
```
### UI-01
- **Desc:** Ô nhập địa chỉ email đăng ký
- **Label:** Email
- **Value:** Trống khi load. Giá trị do user nhập. Nếu từ link mời → tự động điền địa chỉ email được mời.
- **Control type:** input (type="email")
- **Format:** RFC 5322 email format
- **Validation:** On blur: Không được để trống → ERR-005<br>On blur: Sai định dạng email → ERR-006
- **Behavior:** FR-01 (submit form đăng ký)
- **Note:** Autofocus khi page load
```

---

## NFR

❌ **Bad:**
```
### PERF-01
- **Scenario:** Hệ thống phải nhanh
- **Requirement:** Phản hồi kịp thời
- **Note:**
```

✅ **Good:**
```
### PERF-01
- **Scenario:** User submit form đăng ký (FR-01) trong giờ cao điểm (100 concurrent users)
- **Requirement:** API response time ≤ 500ms tại P95. UI feedback (loading indicator) hiển thị trong ≤ 100ms sau click.
- **Note:** Đo trên production environment, không tính network latency client-side.
```

---

## State / Enum — Chuyển từ implementation sang UI label

> Hiển thị badge là hành vi UI → thuộc UI Behavior / FR, không phải BR.

❌ **Bad:**
```
### UI-04
- **Behavior:** Khi state là `ON_AIR`, hiển thị badge trạng thái.
```

✅ **Good:**
```
### UI-04
- **Behavior:** Khi chương trình đang phát sóng, hiển thị badge "NOW ON AIR".
```

---

## Value — Ý nghĩa dữ liệu, không phải tên field

❌ **Bad:**
```
### UI-05
- **Value:** artistName
```

✅ **Good:**
```
### UI-05
- **Value:** Tên nghệ sĩ
```

---

## Thuật ngữ kỹ thuật → Hành vi quan sát được

❌ **Bad:**
```
### FR-04
- **Main Flow:**
  1. Dùng debounce 500ms khi user nhập để tránh query quá nhiều lần.
```

✅ **Good:**
```
### FR-04
- **Main Flow:**
  1. Khi người dùng dừng nhập ít nhất 500ms, hệ thống thực hiện tìm kiếm.
```

---

❌ **Bad:**
```
### BR-011
- **Rule:** Áp dụng FIFO khi queue vượt 1.000 items — removeAt(0) để loại bỏ item cũ nhất.
```

✅ **Good — chính sách lưu giữ, không mô tả cơ chế:**
```
### BR-011
- **Rule:** Danh sách bình luận chỉ giữ tối đa 1.000 bình luận gần nhất.
```

---

## Platform Difference — Trải nghiệm người dùng, không phải implementation

❌ **Bad:**
```
Android dùng removeAt(0), iOS append vào array và truncate.
```

✅ **Good:**
```
Android hiển thị tối đa 1.000 bình luận; khi vượt giới hạn, bình luận cũ nhất biến mất tự động.
iOS hiển thị tối đa 1.000 bình luận; bình luận mới nhất luôn xuất hiện ở đầu danh sách.
```

---

## NFR — Metric người dùng cảm nhận, không phải metric nội bộ

❌ **Bad:**
```
### PERF-02
- **Scenario:** Timer interval
- **Requirement:** Timer cập nhật mỗi 200ms.
```

✅ **Good:**
```
### PERF-02
- **Scenario:** Thanh tiến trình phát nhạc cập nhật trong khi đang phát
- **Requirement:** Thanh tiến trình cập nhật mượt (cập nhật mỗi 200ms), không tạo cảm giác giật hoặc trễ.
```

---

## Source field — Traceability mà không làm bẩn requirement

❌ **Bad (tên hàm trong Main Flow):**
```
### FR-03
- **Main Flow:**
  1. Gọi `refreshData()` để tải lại dữ liệu.
  2. ViewModel cập nhật state và notify observer.
```

✅ **Good:**
```
### FR-03
- **Main Flow:**
  1. Hệ thống tải lại dữ liệu mới nhất.
  2. Giao diện cập nhật theo dữ liệu vừa tải.
- **Source:** `OnAirViewModel.refreshData()`
```
