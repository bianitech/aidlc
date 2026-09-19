# Permission Cases — Suggestion File

Dùng để sinh **nhóm Permission** (Phase 4.2).

Lấy các case theo role/workflow của spec hiện tại. Bỏ qua các category không áp dụng.

---

## Authentication (Xác thực)

| Case | Mô tả | Priority |
|------|-------|----------|
| Truy cập trang cần đăng nhập khi chưa login | Redirect về trang login | P0 |
| Truy cập trang cần đăng nhập sau khi login | Hiển thị đúng nội dung | P0 |
| Session hết hạn → truy cập trang bảo vệ | Redirect về login, sau login về trang ban đầu | P1 |
| Truy cập trang public khi đã đăng nhập | Không redirect, hiển thị bình thường (hoặc redirect về home nếu thiết kế như vậy) | P1 |
| Đăng xuất → truy cập lại URL đã login | Redirect về login | P1 |
| Remember me / persistent session | Sau khi đóng browser và mở lại → còn đăng nhập hay không (theo thiết kế) | P2 |

---

## Role-Based Access Control (RBAC)

Áp dụng từng role trong spec với từng chức năng cần kiểm tra.

### Read Access

| Case | Mô tả | Priority |
|------|-------|----------|
| Role CÓ quyền xem → thấy nội dung | Danh sách/chi tiết hiển thị đầy đủ | P0 |
| Role KHÔNG có quyền xem → bị chặn | 403 hoặc redirect hoặc ẩn menu | P1 |
| Role được xem nhưng không edit → không thấy nút Edit | Nút Edit ẩn hoặc disabled | P1 |

### Write Access

| Case | Mô tả | Priority |
|------|-------|----------|
| Role CÓ quyền tạo mới → tạo thành công | Submit form → record được tạo | P0 |
| Role KHÔNG có quyền tạo → bị block | Nút "Tạo mới" ẩn; truy cập trực tiếp API → 403 | P1 |
| Role CÓ quyền chỉnh sửa → sửa thành công | Edit và save → changes được lưu | P0 |
| Role KHÔNG có quyền chỉnh sửa → bị block | Form hiển thị read-only hoặc redirect | P1 |

### Delete Access

| Case | Mô tả | Priority |
|------|-------|----------|
| Role CÓ quyền xóa → xóa thành công | Click Delete → confirm → record bị xóa | P0 |
| Role KHÔNG có quyền xóa → nút ẩn/disabled | Không thấy nút Delete; gọi API delete trực tiếp → 403 | P1 |
| Admin xóa record của user khác | Thành công nếu admin có quyền cross-user delete | P1 |

---

## Resource-Level Permission

| Case | Mô tả | Priority |
|------|-------|----------|
| User xem resource của chính mình | Thành công | P0 |
| User xem resource của người khác | 403 hoặc 404 (theo thiết kế) | P0 |
| User sửa resource của chính mình | Thành công | P0 |
| User sửa resource của người khác | 403 — không được phép dù cùng role | P0 |
| User xóa resource của chính mình | Thành công | P1 |
| User xóa resource của người khác | 403 | P1 |
| Admin xem/sửa resource của bất kỳ user nào | Thành công (nếu admin có quyền) | P1 |

---

## Workflow Stage Permission

Áp dụng khi feature có workflow có trạng thái (Draft → Pending → Approved → Rejected).

| Case | Mô tả | Priority |
|------|-------|----------|
| Người tạo có thể edit khi status = Draft | Thành công | P0 |
| Người tạo KHÔNG thể edit khi status = Pending | Form read-only hoặc bị block | P1 |
| Approver có thể Approve/Reject khi Pending | Nút Approve/Reject hiển thị và hoạt động | P0 |
| Người tạo KHÔNG thể tự Approve | Nút Approve ẩn hoặc 403 | P1 |
| Sau khi Approved → không ai edit được (trừ Admin) | Form lock | P1 |
| Transition ngược (Approved → Draft) bị chặn (nếu không cho phép) | Nút "Revert to Draft" ẩn hoặc 403 | P1 |
| Reviewer role chỉ comment, không Approve được | Nút Approve ẩn với role Reviewer | P1 |

---

## API-Level Permission Bypass

Kiểm tra backend không chỉ dựa vào UI để enforce permission.

| Case | Mô tả | Priority |
|------|-------|----------|
| Gọi API tạo record với role không có quyền | HTTP 403, không tạo record | P1 |
| Gọi API xóa record của user khác (không phải admin) | HTTP 403 | P1 |
| Gọi API với expired/invalid token | HTTP 401 | P1 |
| Gọi API với token của role thấp hơn cho endpoint yêu cầu role cao | HTTP 403 | P1 |

---

## UI Permission Visibility

| Case | Mô tả | Priority |
|------|-------|----------|
| User không có quyền → nút action ẩn hoặc disabled | Không thấy "Xóa", "Duyệt", "Export" nếu không có quyền | P1 |
| Menu item ẩn theo quyền | "Quản lý người dùng" chỉ Admin thấy | P1 |
| Field read-only theo quyền | User thường không thể sửa field "Trạng thái" | P1 |
| Sensitive data ẩn theo quyền | Số tài khoản, lương chỉ hiển thị cho người có quyền | P1 |

---

## Ghi chú

- Với mỗi role trong spec, kiểm tra: Read, Create, Update, Delete cho từng resource
- Ưu tiên test API-level bypass vì UI chỉ là first line of defense
- Permission case và Security case có thể overlap — xem thêm `security-cases.md` cho góc độ attacker
