# Impact Cases

Danh sách case đề xuất cho nhóm Impact (Cross-module) và Logic flows.
Dùng cho: **Nhóm Impact** và **Logic > State Flow / Happy case** trong testcase.md.

> Chỉ áp dụng khi feature có dependency với module khác. Bỏ qua nếu không áp dụng.

---

## Cross-module Impact

### Data Propagation

| Case | Mô tả | Expected |
|------|-------|----------|
| Thay đổi data ở module A → module B | VD: Đổi tên user → hiển thị đúng ở comment/order | Module B hiển thị data mới |
| Xoá record có reference | Xoá user đang có order / Xoá category đang có product | Cascade delete, hoặc block, hoặc set null — theo spec |
| Xoá record → list ở module khác | Record bị xoá → không còn trong dropdown/list của module B | Không còn hiển thị option đã xoá |

### Permission Propagation

| Case | Mô tả | Expected |
|------|-------|----------|
| Thay đổi role có hiệu lực ngay | Admin đổi role user → user đang login | Hiệu lực ngay hoặc sau re-login — theo spec |
| Revoke permission | Thu hồi quyền của user | Không còn access được resource |

### Config & Cache

| Case | Mô tả | Expected |
|------|-------|----------|
| Config change apply | Đổi setting → reload page | Setting mới có hiệu lực |
| Cache invalidation | Cập nhật data → user khác xem lại | Thấy data mới, không thấy data cache cũ |
| Feature flag | Bật/tắt feature | Feature hiển thị/ẩn đúng |

### Side Effects

| Case | Mô tả | Expected |
|------|-------|----------|
| Notification/email trigger | Action xảy ra → email/notification được gửi | Email/notification đúng nội dung, đúng người nhận |
| Audit log ghi đúng | Thao tác CRUD → audit log | Log có: action, user, timestamp, target ID |
| Webhook trigger | Action → webhook được gọi | Webhook payload đúng, đúng endpoint |
| Backward compatibility | Client dùng API v1 khi server đã có v2 | API v1 vẫn hoạt động đúng |

---

## Logic — API Response & Data Flow

### API Response Scenarios

| Case | HTTP Status | Expected |
|------|-------------|----------|
| Thao tác thành công | 200 / 201 | Response body đúng cấu trúc; UI hiển thị thành công |
| Gửi dữ liệu không hợp lệ | 400 / 422 | Error message từ API hiển thị đúng trên UI |
| Truy cập khi chưa đăng nhập | 401 | Redirect về login |
| Truy cập khi không đủ quyền | 403 | Hiển thị thông báo lỗi phù hợp |
| Resource không tồn tại (đã xoá ở tab khác) | 404 | UI handle đúng, không crash |
| Server error | 500 | Hiển thị error message thân thiện, không lộ stack trace |
| API timeout | — | UI không bị treo; hiển thị timeout message |
| Retry sau timeout | — | Recovery flow hoạt động đúng |

### Data Flow Scenarios

| Case | Loại flow | Expected |
|------|-----------|----------|
| User input → gửi đúng trong API request body | Basic | Verify request payload đúng field/value |
| API response → lưu đúng vào DB | Basic | Verify DB state sau call |
| DB data → hiển thị đúng trên màn kết quả | Basic | Round-trip: data không bị mất/biến đổi |
| Edit flow: load data cũ → sửa → save → verify data mới | Alternate | Full edit cycle |
| Delete flow: xoá → verify không còn trong list / DB | Alternate | Full delete cycle |
| Data type conversion (string → number, date format) | Exception | Parse fail → error rõ ràng, không silent error |
| Data truncation (255-char field nhận 300 chars) | Exception | Mất data silently hay báo lỗi? |
| Data persistence sau logout → login lại | Exception | Session data không bị mang sang session mới |

---

## Logic — File Upload & Search Flows

### File Upload Flows

| Case | Loại flow | Expected |
|------|-----------|----------|
| Upload file hợp lệ → preview hiển thị | Basic | Preview đúng file |
| Xoá file đã upload | Alternate | State reset về no-file |
| Thay thế file đã upload bằng file khác | Alternate | File mới ghi đè file cũ |
| Download file đã upload | Alternate | File download đúng, không corrupt |
| File vẫn còn sau save form và reopen | Basic | Persistence check |

### Search / Filter / Sort Flows

| Case | Loại flow | Expected |
|------|-----------|----------|
| Tìm kiếm → xem kết quả → clear/reset search | Basic + Alternate | Kết quả xoá, hiển thị lại toàn bộ |
| Áp dụng filter → xem kết quả → reset all filters | Alternate | Filter xoá, về trạng thái ban đầu |
| Sort kết quả sau khi đã filter | Alternate | Sort áp dụng trên filtered result, không mất filter |
