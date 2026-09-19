# Security Cases — Suggestion File

Dùng để sinh **nhóm Security** (Phase 4.8).

Chỉ áp dụng khi feature xử lý dữ liệu nhạy cảm, user-generated content, hoặc có access control. Không áp dụng cơ học — chọn case phù hợp với attack surface thực tế của spec.

---

## Input Validation & Injection

| Case | Mô tả | Áp dụng khi | Priority |
|------|-------|-------------|----------|
| SQL Injection — basic | `' OR 1=1 --` vào search/filter field | Field input được dùng trong DB query | P1 |
| SQL Injection — advanced | `'; DROP TABLE users; --` | Field input dùng trong DB query | P1 |
| XSS — stored | `<script>alert('xss')</script>` vào text field được lưu và hiển thị lại | Field lưu và render nội dung user | P1 |
| XSS — reflected | `<script>alert(1)</script>` trong URL param | URL param được render vào HTML | P1 |
| XSS — DOM-based | Payload qua hash/fragment | SPA với DOM manipulation | P2 |
| Command injection | `; ls -la` trong field | Field giá trị dùng trong shell command | P1 |
| LDAP injection | `*)(uid=*)` | Field dùng trong LDAP query | P2 |
| Template injection | `{{7*7}}`, `${7*7}` | Template rendering với user input | P2 |

---

## Authentication & Session

| Case | Mô tả | Priority |
|------|-------|----------|
| Brute force login | Thử nhiều password liên tiếp → account lock hoặc rate limit | P1 |
| Credential enumeration | Phân biệt "email không tồn tại" vs "password sai" leak thông tin | P1 |
| Session fixation | Inject session ID trước login → sau login session ID vẫn như cũ | P2 |
| Session hijacking via cookie | Cookie không có HttpOnly flag → có thể đọc qua JS | P1 |
| CSRF | Form submit từ domain khác không bị block | P1 |
| Expired token vẫn được chấp nhận | Dùng JWT/session đã hết hạn | P1 |
| Token trong URL | Token được truyền qua URL param → xuất hiện trong server log | P2 |
| Logout không invalidate server-side session | Sau logout, dùng lại cookie cũ → vẫn truy cập được | P1 |

---

## Authorization (IDOR & Privilege Escalation)

| Case | Mô tả | Priority |
|------|-------|----------|
| IDOR — read | Thay ID trong URL để xem record của user khác: `/orders/123` → `/orders/124` | P0 |
| IDOR — update | Gửi PUT/PATCH với ID của record user khác | P0 |
| IDOR — delete | Gửi DELETE với ID của record user khác | P0 |
| Horizontal privilege escalation | User A truy cập tài nguyên của User B cùng role | P1 |
| Vertical privilege escalation | User thường gọi API admin: POST /admin/users | P1 |
| Mass assignment | Gửi thêm field `role: "admin"` trong request body | P1 |

---

## Data Exposure

| Case | Mô tả | Priority |
|------|-------|----------|
| Sensitive data trong response | API response chứa password hash, full card number, SSN không cần thiết | P1 |
| Sensitive data trong URL | Password, token trong query string: `?token=xxxxx` | P1 |
| Sensitive data trong log | Request/response log chứa thông tin nhạy cảm | P2 |
| Directory listing | Truy cập `/uploads/` → thấy danh sách file | P2 |
| Stack trace trong response | Error 500 trả về stack trace đầy đủ | P2 |
| Version disclosure | Response header tiết lộ phiên bản server/framework | P3 |

---

## File Upload Security

| Case | Mô tả | Priority |
|------|-------|----------|
| Upload file thực thi | Upload `.php`, `.exe`, `.sh` → không được execute | P1 |
| Upload với Content-Type giả | File `.exe` đổi extension thành `.jpg` | P1 |
| Path traversal trong filename | Filename: `../../etc/passwd` | P1 |
| Upload malicious image | Image chứa embedded script (EXIF data) | P2 |
| Stored XSS qua SVG | Upload SVG với JavaScript | P1 |

---

## Transport Security

| Case | Mô tả | Priority |
|------|-------|----------|
| HTTP → HTTPS redirect | Truy cập HTTP → tự động redirect HTTPS | P1 |
| Mixed content | Trang HTTPS load resource qua HTTP | P1 |
| Sensitive API chỉ qua HTTPS | API endpoint nhận credential không hoạt động qua HTTP | P1 |

---

## Rate Limiting & Abuse Prevention

| Case | Mô tả | Priority |
|------|-------|----------|
| Rate limit API endpoint nhạy cảm | Login, register, OTP gửi: bị limit sau N request | P1 |
| Rate limit sau khi vượt ngưỡng | Nhận HTTP 429, message rõ ràng, có retry-after | P1 |
| Account lockout sau failed login | Sau N lần sai → account lock, email thông báo | P1 |

---

## Phân biệt với Permission Cases

| Khía cạnh | Permission case | Security case |
|-----------|----------------|---------------|
| **Góc độ** | User hợp lệ bị từ chối do không có quyền | Attacker cố tình bypass access control |
| **Method** | Test qua UI với đúng user | Test qua API manipulation, URL tampering |
| **Ví dụ** | User role "Viewer" không thấy nút Delete | User gửi DELETE API request với ID của người khác |

Nếu một case có thể test từ cả 2 góc độ → tạo 2 case riêng (khác angle và expected result cụ thể).

---

## Ghi chú

- Đây là **EG cases** — không có suggestion file riêng theo EP/BVA
- Design Method: `EG` cho tất cả security case
- Priority: thường P1 cho IDOR, injection; P2 cho information disclosure
- Với injection: không chỉ test frontend validation — phải test API bypass frontend
