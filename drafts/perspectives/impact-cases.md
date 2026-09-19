# Impact Cases

Danh sách case đề xuất cho nhóm Impact (Cross-module).
Dùng cho: **Nhóm Impact**.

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

