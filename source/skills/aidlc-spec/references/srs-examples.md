# Ví dụ — Good vs Bad

Tài liệu tham chiếu minh họa cách viết đúng và sai cho từng loại artifact trong SRS.
Đọc file này khi cần kiểm tra chất lượng output hoặc khi không chắc về format.

---

## Business Rule

❌ **Bad:**
```
### BR-001
- **Rule:** Hệ thống phải xử lý đăng nhập một cách an toàn và hợp lý
- **Note:**
```

✅ **Good:**
```
### BR-001
- **Rule:** Nếu user nhập sai mật khẩu 5 lần liên tiếp → khóa tài khoản 30 phút. Đếm reset khi đăng nhập thành công.
- **Source:** URD mục 3.2 "Security Requirements"
- **Note:** Áp dụng cho cả login form và API authentication.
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
  1. Validate tất cả field theo VAL-01 → VAL-04
  2. Gửi request tạo tài khoản với payload: email, password (hashed), full_name
  3. Nếu tạo thành công → hiển thị màn hình "Đăng ký thành công"
  4. Gửi email xác nhận đến email đã đăng ký (theo BR-003)
- **Alternative / Error:**
  - Email đã tồn tại → hiển thị ERR-002
  - Server error → hiển thị ERR-003, log error (LOG-01)
  - Network timeout > 10s → hiển thị ERR-004, cho phép retry
- **Source:** URD mục 2.1 "User Registration"
- **Note:** Password hash: bcrypt, cost factor = 12 (tech constraint bắt buộc từ security team)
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
- **Value:** album_cover_url
- **Control type:** image
- **Format:**
- **Behavior:** N/A
- **Note:** Kích thước hiển thị 64×64px, object-fit cover

### UI-18
- **Desc:** Tiêu đề party
- **Label:** N/A
- **Value:** party_title
- **Control type:** text
- **Format:**
- **Behavior:** N/A
- **Note:**

### UI-19
- **Desc:** Ngày và giờ tổ chức party
- **Label:** N/A
- **Value:** date_time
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
- **Value:** Trống khi load. Giá trị do user nhập. Nếu từ invite link → pre-fill từ query param `?email=`
- **Control type:** input (type="email")
- **Format:** RFC 5322 email format
- **Behavior:** FR-01 (submit form đăng ký). On blur → VAL-01 (validate format)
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
