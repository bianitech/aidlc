# Invalid Cases — General (Không bao gồm case biên)

Danh sách các case invalid thường gặp cho từng loại input.
Dùng cho: **Logic > Case invalid general** và **Case exception**.
Không bao gồm min-1/max+1 — xem `boundary-cases.md`.

> Chỉ áp dụng mục liên quan đến requirement. Bỏ qua mục không áp dụng.

---

## Text / String

| Case | Mô tả | Expected |
|------|-------|----------|
| Empty required | Để trống field bắt buộc | Validation error: "Required" |
| Whitespace only | Chỉ nhập space / tab / newline | Validation error (không coi là có giá trị) |
| Leading/trailing spaces | `" abc "` — thừa khoảng trắng đầu/cuối | Tùy spec: trim hoặc reject |
| Sai format email | `abc`, `abc@`, `abc.com`, `@abc.com` | Validation error: "Invalid email" |
| Sai format phone | Quá ngắn, ký tự lạ, không đúng pattern | Validation error |
| Sai format URL | Thiếu protocol, domain sai | Validation error |
| Nhập số vào alpha-only | Field yêu cầu chỉ chữ, nhập `123` | Validation error |
| Nhập chữ vào numeric-only | Field yêu cầu chỉ số, nhập `abc` | Validation error |
| Ký tự không được phép | Nhập `<`, `>`, `"` khi field không cho phép | Validation error |
| Trùng lặp (unique field) | Nhập giá trị đã tồn tại trong DB | Error: "Already exists" |
| Case sensitivity | Nhập `Test` khi đã tồn tại `test` hoặc `TEST` — field unique, case-insensitive | Error: "Already exists" (nếu spec không phân biệt hoa/thường) |

### Case exception (Text)

| Case | Mô tả |
|------|-------|
| SQL injection | `' OR 1=1 --`, `'; DROP TABLE users --` |
| XSS / Script | `<script>alert(1)</script>`, `<img onerror=alert(1)>` |
| Unicode đặc biệt | Tiếng Việt có dấu, 日本語, العربية, ký tự RTL |
| Emoji | 🔥 👍 — một số DB không lưu được UTF-8 4-byte |
| Chuỗi cực dài | Paste 10.000+ ký tự vào field |
| Null byte | `\0` trong chuỗi |

---

## Number / Numeric

| Case | Mô tả | Expected |
|------|-------|----------|
| Empty required | Để trống field số bắt buộc | Validation error: "Required" |
| Nhập chữ | `abc`, `12abc`, `abc12` | Validation error: "Must be a number" |
| Số âm (khi không cho phép) | `-1`, `-999` | Validation error |
| Số 0 (khi 0 không hợp lệ) | VD: nhập 0 vào mẫu số, số lượng sản phẩm | Validation error theo business rule |
| Số thập phân (khi chỉ nhận nguyên) | `1.5`, `0.1` | Validation error |
| Dấu phân cách sai | `1,000` thay `1000` (hoặc ngược lại tùy locale) | Validation error hoặc parse sai |
| Ký hiệu khoa học | `1e10`, `2.5E-3` | Tùy spec: reject hoặc accept |
| Ký tự tiền tệ | `$100`, `100đ`, `100,000 VND` | Validation error |
| Dấu +/- ở đầu | `+5`, `-` (chỉ dấu, không có số) | Validation error |

### Case exception (Number)

| Case | Mô tả |
|------|-------|
| MAX_INT / MAX_LONG | Số cực lớn gây overflow |
| Precision lỗi | `0.1 + 0.2 = 0.30000000000000004` — lỗi floating point |
| Rounding tiền tệ | Làm tròn sai với số tiền nhiều chữ số thập phân |

---

## Date / Time

| Case | Mô tả | Expected |
|------|-------|----------|
| Empty required | Để trống ngày bắt buộc | Validation error: "Required" |
| Sai format | `32/01/2025`, `2025-13-01`, `31-2-2025` | Validation error: "Invalid date" |
| Ngày không tồn tại | `30/02`, `31/04`, `31/06`, `31/09`, `31/11` | Validation error |
| Start > End | Ngày bắt đầu sau ngày kết thúc | Validation error: "Start must be before end" |
| Nhập quá khứ (past-only) | Field chỉ cho tương lai, nhập ngày hôm qua | Validation error |
| Nhập tương lai (future-only) | Field chỉ cho quá khứ, nhập ngày mai | Validation error |
| Nhập text | `"hôm nay"`, `"tomorrow"`, `"next week"` | Validation error |

### Case exception (Date)

| Case | Mô tả |
|------|-------|
| Timezone mismatch | UTC+7 vs UTC — ngày hiển thị khác nhau |
| Ngày hết hạn | Dùng ngày đã expired cho voucher/token |
| Daylight saving time | Giờ mùa hè/đông gây nhảy 1 giờ |

---

## Dropdown / Select

| Case | Mô tả | Expected |
|------|-------|----------|
| Không chọn gì (required) | Bỏ qua dropdown bắt buộc | Validation error: "Required" |
| Option bị disabled | Cố chọn option đang bị disabled | UI ngăn chặn; API phải reject nếu gửi thẳng |
| Gửi value ngoài danh sách (API) | POST value không có trong enum/list | API error 400/422 |
| Chọn trùng (multi-select) | Chọn cùng 1 option 2 lần | UI ngăn hoặc deduplicate |

---

## File Upload

| Case | Mô tả | Expected |
|------|-------|----------|
| Không upload (required) | Bỏ qua file bắt buộc | Validation error: "Required" |
| Type không hỗ trợ | Upload `.exe`, `.bat`, `.sh`, `.php` | Validation error: "File type not allowed" |
| Extension giả mạo | Đổi tên `.exe` → `.jpg` và upload | Server phải validate content, không chỉ extension |
| File rỗng (0 byte) | Upload file không có nội dung | Validation error hoặc warning |
| File bị hỏng (corrupted) | Upload file đã bị hỏng / truncated | Preview crash, server error 400/500 |
| Tên file có ký tự đặc biệt | `%20`, `#`, `../`, `<script>` trong tên file | Sanitize tên file, không path traversal |
| Tên file trùng | Upload file có tên trùng với file đã tồn tại | Tùy spec: overwrite, rename tự động, hoặc báo lỗi |
| Quá số lượng cho phép | Upload max+1 file cùng lúc (nếu có giới hạn số lượng) | Validation error: "Exceeds max file count" |
| Hỗn hợp valid + invalid type | Chọn nhiều file: có file đúng type và file sai type | Reject toàn bộ hoặc chỉ reject file sai type — theo spec |

---

## Search / Filter

| Case | Mô tả | Expected |
|------|-------|----------|
| Case sensitivity | Tìm `Admin` vs `admin` vs `ADMIN` | Kết quả nhất quán theo spec (case-insensitive hay sensitive?) |
| Ký tự đặc biệt trong query | Nhập `%`, `*`, `?`, `[`, `]` vào ô tìm kiếm | Không crash, không regex injection |
| Filter combination mâu thuẫn | Chọn 2 filter loại trừ nhau (VD: status=active AND status=inactive) | Empty result hoặc validation error — không crash |
| Sort field có giá trị null | Sort theo column mà nhiều record có giá trị null | Không crash; null xếp đầu hoặc cuối nhất quán |
| Empty state sau filter mạnh | Filter đến mức không có record nào khớp | Hiển thị empty state UI, không lỗi |
| Thay đổi page size | Đổi số record/trang (VD: 10→50→100) | Danh sách reload đúng số lượng; trang reset về trang 1 |

---

## Password

| Case | Mô tả | Expected |
|------|-------|----------|
| Empty | Để trống | Validation error: "Required" |
| Thiếu uppercase (nếu required) | `password123!` | Validation error: "Must contain uppercase" |
| Thiếu số (nếu required) | `Password!` | Validation error: "Must contain number" |
| Thiếu ký tự đặc biệt (nếu required) | `Password1` | Validation error |
| Confirm password không khớp | Password ≠ Confirm | Validation error: "Passwords do not match" |
| Quá ngắn (dưới min) | Dùng `boundary-cases.md` cho điểm biên cụ thể | Validation error |
