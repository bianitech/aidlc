# Permission Cases

Danh sách case đề xuất cho nhóm Permission (Authentication & Authorization).
Dùng cho: **Nhóm Permission** trong testcase.md.

> Chỉ áp dụng mục phù hợp với feature. Bỏ qua mục không liên quan.

---

## Authentication

| Case | Mô tả | Expected |
|------|-------|----------|
| Truy cập protected page khi chưa login | Vào URL trực tiếp khi chưa có session | Redirect về login page |
| Truy cập protected page khi đã login | Vào URL khi có session hợp lệ | Trang hiển thị bình thường |
| Session expired giữa thao tác | Token/session hết hạn trong khi dùng | Auto redirect về login, hiển thị thông báo |
| Token hết hạn (JWT expired) | Gửi request với token cũ | 401 Unauthorized, redirect login |
| Truy cập API khi chưa authenticated | Call API không có Bearer token | 401 Unauthorized |

## Authorization — Role-based

| Case | Role | Expected |
|------|------|----------|
| Full permission | Admin / Owner | Xem, tạo, sửa, xoá được |
| Read-only | Viewer / Guest | Chỉ xem, không có nút sửa/xoá |
| Không có quyền vào trang | Role không được phép | 403 Forbidden hoặc redirect, không hiện nội dung |
| Không có quyền action | Role có thể vào trang nhưng không có quyền 1 action | Button ẩn hoặc disabled; API reject 403 |
| Owner action | User là owner của record | Có thể sửa/xoá |
| Non-owner action | User không phải owner | Không thể sửa/xoá record của người khác |
| Approver | User có role approver | Thấy nút Approve/Reject |
| Requester | User có role requester | Không thấy nút Approve/Reject |

## Authorization — Resource-level

| Case | Mô tả | Expected |
|------|-------|----------|
| Truy cập resource của người khác qua URL | Thay ID trong URL để xem record người khác | 403 hoặc 404 (không lộ data) |
| Truy cập API resource không thuộc mình | GET/PUT/DELETE /api/resources/{other-id} | 403 Forbidden |
| User bị inactive / disabled | Tài khoản bị khoá, cố đăng nhập | Login fail, thông báo tài khoản bị khoá |
| Thay đổi role có hiệu lực | Admin đổi role của user | User thấy quyền mới (ngay hoặc sau re-login tùy spec) |

## Workflow / Approval (nếu có)

| Case | Loại | Expected |
|------|------|----------|
| Transition hợp lệ giữa các trạng thái | Basic | VD: Draft → Pending → Approved — mỗi bước thành công |
| Resubmit record đã bị reject | Alternate | Cho phép sửa và submit lại; trạng thái về Pending |
| Edit record đã cancelled | Exception | Thường không cho phép; hiển thị lỗi phù hợp |
| Skip bước trong workflow | Exception | Hệ thống block, không cho nhảy bước |
| Transition không hợp lệ (Approved → Draft) | Exception | 400/403; trạng thái không đổi |
