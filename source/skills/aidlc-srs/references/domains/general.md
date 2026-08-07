# Domain: General

Defaults áp dụng cho mọi domain khi không có yêu cầu đặc thù.

## NFR Defaults

### Security Baseline

<!-- [DOMAIN-DEFAULT: general] -->
#### SEC: Input Validation
Hệ thống phải validate và sanitize tất cả input từ user trước khi xử lý. Không cho phép SQL injection, XSS, hoặc command injection.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: general] -->
#### SEC: HTTPS
Mọi giao tiếp giữa client và server phải qua HTTPS (TLS 1.2+). Không cho phép HTTP plaintext trên production.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: general] -->
#### SEC: Authentication Token
Session token / JWT phải có thời hạn (expiry). Access token ≤ 30 phút, refresh token ≤ 7 ngày.
<!-- [END DOMAIN-DEFAULT] -->

### Logging Baseline

<!-- [DOMAIN-DEFAULT: general] -->
#### LOG: Audit Trail
Hệ thống phải log các sự kiện: login/logout, thay đổi dữ liệu quan trọng, thay đổi quyền. Log entry chứa: user_id, timestamp, action, resource, result (success/fail).
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: general] -->
#### LOG: Retention
Log phải được lưu tối thiểu 90 ngày. Log không được chỉnh sửa hoặc xóa trong thời gian retention.
<!-- [END DOMAIN-DEFAULT] -->

### Availability Baseline

<!-- [DOMAIN-DEFAULT: general] -->
#### AVL: Uptime
Hệ thống phải đạt uptime ≥ 99.5% (≤ 43.8 giờ downtime/năm), đo trên rolling 30 ngày.
<!-- [END DOMAIN-DEFAULT] -->

<!-- [DOMAIN-DEFAULT: general] -->
#### AVL: Recovery
Khi xảy ra sự cố, hệ thống phải recovery trong vòng RTO ≤ 4 giờ. Dữ liệu mất tối đa RPO ≤ 1 giờ.
<!-- [END DOMAIN-DEFAULT] -->

### Performance Baseline

<!-- [DOMAIN-DEFAULT: general] -->
#### PERF: Response Time
API response time ≤ 500ms tại P95 dưới tải bình thường. Page load time ≤ 3s trên kết nối 4G.
<!-- [END DOMAIN-DEFAULT] -->

## Business Rules phổ biến

- Pagination mặc định: 20 items/page, tối đa 100 items/page
- Date format mặc định: ISO 8601 (YYYY-MM-DD) cho storage, format local cho display
- Soft delete thay vì hard delete cho dữ liệu nghiệp vụ

## Compliance Checklist

- [ ] Input validation cho mọi form field
- [ ] HTTPS enforced
- [ ] Authentication required cho protected routes
- [ ] Audit log cho CRUD operations trên dữ liệu quan trọng
- [ ] Error messages không expose thông tin nội bộ (stack trace, DB schema)
