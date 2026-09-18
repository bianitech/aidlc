# Security Cases

Danh sách case đề xuất cho nhóm Security.
Dùng cho: **Nhóm Security** trong testcase.md.

> Chỉ áp dụng khi feature có xử lý dữ liệu nhạy cảm hoặc access control. Bỏ qua nếu không áp dụng.

---

## Injection

| Case | Payload | Expected |
|------|---------|----------|
| SQL injection — basic | `' OR 1=1 --` | Reject, không thực thi query |
| SQL injection — drop | `'; DROP TABLE users --` | Reject, DB không bị thay đổi |
| XSS stored | `<script>alert(1)</script>` vào text field, lưu DB | Không execute khi hiển thị lại |
| XSS reflected | Param URL: `?name=<script>alert(1)</script>` | Encode, không execute |
| HTML injection | `<img src=x onerror=alert(1)>` | Sanitize hoặc encode |

## Authentication & Session

| Case | Mô tả | Expected |
|------|-------|----------|
| Session timeout | Không hoạt động sau N phút | Auto logout, redirect login |
| Session invalidation sau logout | Dùng session token cũ sau logout | 401 — token không còn hợp lệ |
| Brute force login | Thử nhiều password sai liên tiếp | Rate limiting hoặc lockout sau N lần |
| Token không lộ trong URL | Login redirect token | Token không hiện trong URL/query param |
| CSRF protection | Request từ domain khác không có CSRF token | 403 Forbidden |

## Data Exposure

| Case | Mô tả | Expected |
|------|-------|----------|
| Sensitive data trong response | API trả về field không cần thiết (password hash, SSN) | Field không có trong response |
| Sensitive data trong URL | Token, ID nhạy cảm trong URL | Không hiện trong URL |
| Sensitive data trong log | Log API request/response | Không log password, token, PII |
| Password masking | Hiển thị password field | Hiển thị `••••••`, không plain text |

## File Upload Security

| Case | Mô tả | Expected |
|------|-------|----------|
| Upload file nguy hiểm (extension giả) | Đổi tên `.php` → `.jpg` rồi upload | Server validate content, không chỉ extension |
| Path traversal trong tên file | `../../../etc/passwd` | Sanitize tên file, reject hoặc rename |
| Upload file rất lớn (DoS) | Upload file vượt max size nhiều lần | Rate limit hoặc reject ngay |

## Access Control

| Case | Mô tả | Expected |
|------|-------|----------|
| Rate limiting endpoint nhạy cảm | Gửi nhiều request đến `/login`, `/reset-password`, `/otp` | Throttle sau N request |
| IDOR — thay ID trong URL | `/api/users/123/data` → đổi thành `/api/users/456/data` | 403 nếu không có quyền |
| HTTPS enforcement | Truy cập qua HTTP | Redirect về HTTPS |
