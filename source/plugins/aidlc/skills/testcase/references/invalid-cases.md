# Invalid Cases — Suggestion File

Dùng để **completeness check sau EP** (bước 2.5 — Case invalid, mục b) và **tham khảo EG exception** (bước 2.5 — Case invalid, mục d).

Không copy toàn bộ — chỉ lấy các case **phù hợp với spec hiện tại** và chưa được EP nhận ra.

---

## Cách dùng

1. **Completeness check (sau EP)**: Đối chiếu danh sách lớp invalid đã xác định với file này. "Có loại invalid nào phổ biến cho loại field này mà EP chưa nhận ra?" → Bổ sung nếu có.
2. **EG exception**: Xem phần "Case Exception" ở cuối file mỗi loại field để bổ sung các case kinh nghiệm biết dễ vỡ.

---

## Text Field (Input, Textarea)

### Invalid classes phổ biến

| Lớp | Mô tả | Ví dụ test data |
|-----|-------|----------------|
| Rỗng (required) | Không nhập gì, submit | `""` (empty string) |
| Chỉ khoảng trắng | Nhập toàn space/tab | `"   "`, `"\t"` |
| Quá ngắn (minLength) | Ít ký tự hơn min cho phép | 1 ký tự khi min=3 |
| Quá dài (maxLength) | Vượt quá max cho phép | max+1 ký tự |
| Sai kiểu dữ liệu | Nhập số khi yêu cầu text thuần | Phụ thuộc context |

### Case Exception (EG)

- Chỉ dấu cách, tab, newline: `"   \n  \t  "`
- Ký tự HTML: `<script>alert(1)</script>`, `<b>bold</b>`
- Ký tự SQL: `' OR 1=1 --`, `"; DROP TABLE users; --`
- Unicode đặc biệt: `"𝔥𝔢𝔩𝔩𝔬"` (Mathematical Fraktur), `"​"` (zero-width space)
- Emoji và ký tự đặc biệt: `"test 🔥💯"`, `"test©®™"`
- Chuỗi cực dài: 10.000+ ký tự
- Null character: `"\0"` (null byte)
- Newline giữa chuỗi: `"line1\nline2"`

---

## Email Field

### Invalid classes phổ biến

| Lớp | Mô tả | Ví dụ test data |
|-----|-------|----------------|
| Rỗng | Bỏ trống field | `""` |
| Thiếu @ | Không có ký tự @ | `"testexample.com"` |
| Thiếu domain | Chỉ có phần local | `"test@"` |
| Thiếu TLD | Domain không có extension | `"test@example"` |
| Sai format | Format sai nhiều cách | `"@example.com"`, `"test@@example.com"` |
| Khoảng trắng | Có space trong email | `"test @example.com"`, `"test@ example.com"` |

### Case Exception (EG)

- Nhiều dấu @: `"test@@example.com"`
- @ ở đầu: `"@example.com"`
- Domain bắt đầu bằng dấu chấm: `"test@.example.com"`
- Chấm ở cuối domain: `"test@example.com."`
- Subdomain sai: `"test@exam_ple.com"` (underscore trong hostname)
- Email cực dài (>254 ký tự theo RFC 5321)
- Ký tự đặc biệt không hợp lệ: `"te$st@example.com"`

---

## Phone Number Field

### Invalid classes phổ biến

| Lớp | Mô tả | Ví dụ test data |
|-----|-------|----------------|
| Rỗng | Bỏ trống field | `""` |
| Chứa chữ cái | Nhập text thay số | `"abc123"`, `"09012345ab"` |
| Quá ngắn | Ít hơn số digit tối thiểu | `"0901"` |
| Quá dài | Nhiều hơn số digit tối đa | `"090123456789012"` |
| Sai prefix | Prefix không hợp lệ theo quy định | `"1234567890"` (thiếu 0 đầu) |
| Ký tự đặc biệt không cho phép | Có dấu -, (, ) không được phép | Phụ thuộc format cho phép |

### Case Exception (EG)

- Số điện thoại quốc tế khi field chỉ chấp nhận SĐT nội địa: `"+84901234567"`
- Tất cả cùng một số: `"0000000000"`, `"1111111111"`
- Khoảng trắng: `"090 123 4567"`
- Dấu chấm: `"090.123.4567"`

---

## Date / DateTime Field

### Invalid classes phổ biến

| Lớp | Mô tả | Ví dụ test data |
|-----|-------|----------------|
| Rỗng | Bỏ trống field | `""` |
| Sai format | Không đúng định dạng yêu cầu | `"31-12-2024"` khi cần `"YYYY-MM-DD"` |
| Ngày không tồn tại | Ngày không hợp lệ | `"2024-02-30"`, `"2024-13-01"` |
| Ngoài range | Trước min date hoặc sau max date | Phụ thuộc business rule |
| Ngày quá khứ (nếu chỉ chấp nhận tương lai) | Chọn ngày hôm qua hoặc trước | Ngày hôm qua |
| Ngày tương lai (nếu chỉ chấp nhận quá khứ) | Chọn ngày mai | Ngày mai |

### Case Exception (EG)

- Ngày 29/2 của năm không nhuận: `"2023-02-29"`
- Ngày 31 của tháng có 30 ngày: `"2024-04-31"`
- Epoch 0: `"1970-01-01"` (kiểm tra DB/system xử lý)
- Năm quá lớn: `"9999-12-31"` hoặc `"10000-01-01"`
- Chỉ nhập text: `"hôm nay"`, `"now"`

---

## Number Field (Integer / Decimal)

### Invalid classes phổ biến

| Lớp | Mô tả | Ví dụ test data |
|-----|-------|----------------|
| Rỗng | Bỏ trống field | `""` |
| Chứa chữ cái | Nhập text thay số | `"abc"`, `"12a3"` |
| Số âm (nếu chỉ chấp nhận dương) | Giá trị âm | `-1`, `-100` |
| Ngoài range | Nhỏ hơn min hoặc lớn hơn max | Phụ thuộc business rule |
| Số thực khi cần số nguyên | Nhập decimal | `"1.5"` khi field là integer |

### Case Exception (EG)

- Số 0 khi business rule không cho phép: `0`
- Số cực lớn: `2147483648` (INT overflow), `9007199254740993` (JS safe integer + 1)
- Precision lỗi: `0.1 + 0.2` (floating point), nhiều số thập phân: `1.123456789012345`
- Ký hiệu khoa học: `"1e10"`, `"1.5e-3"`
- Ký tự number-like: `"١٢٣"` (Arabic-Indic digits)
- Dấu phẩy thay dấu chấm: `"1,500"` khi locale khác

---

## Password Field

### Invalid classes phổ biến (phụ thuộc policy)

| Lớp | Mô tả | Ví dụ test data |
|-----|-------|----------------|
| Rỗng | Bỏ trống | `""` |
| Quá ngắn | Ít hơn min length | `"abc"` khi min=8 |
| Thiếu số (nếu yêu cầu) | Không có digit | `"abcdefgh"` |
| Thiếu chữ hoa (nếu yêu cầu) | Không có uppercase | `"abc12345"` |
| Thiếu ký tự đặc biệt (nếu yêu cầu) | Không có special char | `"Abc12345"` |
| Confirm password không khớp | 2 field khác nhau | password: `"Abc@1234"`, confirm: `"Abc@1235"` |

### Case Exception (EG)

- Password = username
- Password chỉ toàn 1 ký tự lặp lại: `"aaaaaaaa"`
- Password có khoảng trắng đầu/cuối: `" Abc@1234 "`
- Password chứa ký tự tab/newline
- Password cực dài (>1000 ký tự) — kiểm tra truncation hoặc bcrypt timing

---

## URL Field

### Invalid classes phổ biến

| Lớp | Mô tả | Ví dụ test data |
|-----|-------|----------------|
| Rỗng | Bỏ trống | `""` |
| Thiếu protocol | Không có http/https | `"www.example.com"` |
| Protocol sai | Protocol không hợp lệ | `"ftp://example.com"` khi chỉ chấp nhận http/https |
| Domain không tồn tại | URL syntax đúng nhưng domain không resolve | `"https://thisdoesnotexist12345.com"` |

### Case Exception (EG)

- URL với port lạ: `"http://example.com:99999"`
- URL với fragment: `"https://example.com#section"` (nếu không muốn fragment)
- URL với credentials: `"https://user:pass@example.com"`
- URL cực dài (>2048 ký tự)
- JavaScript protocol: `"javascript:alert(1)"` — XSS check
- Data URI: `"data:text/html,<h1>test</h1>"`

---

## File Upload

### Invalid classes phổ biến

| Lớp | Mô tả | Ví dụ |
|-----|-------|-------|
| File type không cho phép | Sai extension/MIME type | Upload .exe khi chỉ nhận .pdf |
| File quá lớn | Vượt giới hạn kích thước | File 11MB khi limit 10MB |
| File rỗng | File có 0 byte | Empty file |

### Case Exception (EG)

- File extension giả: đổi tên `script.exe` thành `image.jpg` (MIME type mismatch)
- File path traversal trong filename: `"../../etc/passwd.pdf"`
- Filename với ký tự đặc biệt: `"test<script>.pdf"`, `"test;rm -rf.jpg"`
- Double extension: `"malware.pdf.exe"`
- File nén lớn (zip bomb): file nhỏ nhưng giải nén ra cực lớn

---

## Dropdown / Select Field

### Invalid classes phổ biến

| Lớp | Mô tả |
|-----|-------|
| Không chọn gì (required) | Giữ giá trị mặc định "Chọn..." |
| Giá trị không trong danh sách | Gửi value không có trong options (bypass UI) |

### Case Exception (EG)

- Thao túng request: gửi value không hợp lệ qua API (bypass frontend validation)
- Option bị disabled: gửi value của option đã disabled

---

## Multi-select / Checkbox

### Invalid classes phổ biến

| Lớp | Mô tả |
|-----|-------|
| Không chọn gì (required ≥1) | Submit mà không check item nào |
| Vượt giới hạn tối đa | Chọn nhiều hơn max cho phép |
| Ít hơn giới hạn tối thiểu | Chọn ít hơn min cho phép |

---

## Ghi chú chung

- **Mỗi lớp invalid = 1 test case riêng** (isolate nguyên nhân)
- Không tạo test case cho mọi case exception — chỉ lấy những case có khả năng thực sự gặp trong domain của spec
- Security-related cases (injection, XSS) → xem thêm `security-cases.md`
