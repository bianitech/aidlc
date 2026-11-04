# Impact Cases — Suggestion File

Dùng để sinh **nhóm Impact** (Phase 4.8) — ảnh hưởng đến module/feature khác khi thay đổi.

Chỉ áp dụng khi feature có dependency với module khác. Bỏ qua nếu feature hoàn toàn isolated.

---

## Cách xác định scope

Trước khi viết impact cases, xác định:
1. Feature này **thay đổi data gì** → data đó được **đọc bởi module nào khác**?
2. Feature này **thay đổi permission/role** → ai bị ảnh hưởng?
3. Feature này **thay đổi config/setting** → config được dùng ở đâu?
4. Feature này **tạo side effects** (gửi email, trigger job, cập nhật cache)?

---

## Data Propagation (Lan truyền dữ liệu)

| Case | Mô tả | Priority |
|------|-------|----------|
| Tạo record → hiển thị đúng ở module liên quan | Tạo Product → Product xuất hiện trong dropdown của Order | P1 |
| Cập nhật record → module khác phản ánh đúng | Sửa Product name → Order history hiển thị tên mới hay tên cũ? | P1 |
| Xóa record → module tham chiếu xử lý đúng | Xóa Category → Product thuộc category đó xử lý thế nào (null, cascade, block) | P1 |
| Soft delete → module khác lọc đúng | Archive User → User không xuất hiện trong danh sách active, nhưng lịch sử vẫn hiển thị | P1 |
| Bulk update → toàn bộ module liên quan cập nhật | Cập nhật giá nhiều sản phẩm → Cart, Invoice tính giá mới hay cũ? | P1 |

---

## Permission Propagation (Lan truyền quyền)

| Case | Mô tả | Priority |
|------|-------|----------|
| Thay đổi role user → quyền trên toàn hệ thống cập nhật ngay | Nâng từ Viewer → Editor → ngay lập tức có thể edit | P1 |
| Xóa role → user thuộc role đó bị ảnh hưởng | Xóa role "Approver" → user có role này không còn thấy nút Approve | P1 |
| Thay đổi permission của role → session hiện tại cập nhật | Admin thu quyền → user đang dùng không còn truy cập được | P1 |
| Gán user vào group → nhận quyền của group | User được thêm vào group → nhận tất cả quyền group | P1 |
| Tạo resource với permission đặc biệt → quyền được khởi tạo đúng | Tạo Project private → chỉ owner và invited user thấy | P1 |

---

## Config & Cache Invalidation

| Case | Mô tả | Priority |
|------|-------|----------|
| Thay đổi setting → tính năng thay đổi theo | Bật "Maintenance mode" → toàn bộ user thường bị chặn | P1 |
| Thay đổi setting → cache được invalidate | Cập nhật "Homepage banner" → trang chủ không hiển thị banner cũ từ cache | P1 |
| Thay đổi config email → email mới được gửi đúng | Đổi SMTP config → email tiếp theo gửi qua SMTP mới | P2 |
| Feature flag toggle → tính năng bật/tắt ngay | Bật feature flag → tính năng xuất hiện cho user | P1 |
| Rate limit config thay đổi → áp dụng ngay | Tăng giới hạn từ 10 → 100 req/min → có hiệu lực với request tiếp theo | P2 |

---

## Side Effects (Tác dụng phụ)

| Case | Mô tả | Priority |
|------|-------|----------|
| Submit form → email notification gửi đúng | Tạo Order → email xác nhận gửi đến customer | P1 |
| Submit form → email gửi đúng danh sách người nhận | Approve request → email gửi đến requester, không gửi cho toàn team | P1 |
| Hành động → webhook được trigger | Tạo/update/delete record → webhook payload đúng, được gửi đến endpoint | P2 |
| Hành động → audit log được ghi | Xóa record → audit log ghi đúng: ai, khi nào, hành động gì | P1 |
| Hành động → background job được schedule | Upload file → job xử lý được queue và chạy | P2 |
| Cancel/Undo → side effects được rollback | Cancel order → email cancellation gửi; không gửi email thêm | P1 |

---

## Cross-Module Data Consistency

| Case | Mô tả | Priority |
|------|-------|----------|
| Dữ liệu tính toán từ nhiều module | Invoice total = sum(Order items) × thuế → tính đúng khi có discount module | P1 |
| Report aggregate từ nhiều module | Dashboard count hiển thị đúng sau khi thêm/xóa record | P1 |
| Search index được cập nhật | Tạo/sửa record → kết quả search phản ánh ngay hoặc theo interval thiết kế | P2 |
| Notification count cập nhật đúng | Nhận thông báo → badge count tăng; đọc → count giảm | P2 |

---

## Cascade Operations

| Case | Mô tả | Priority |
|------|-------|----------|
| Xóa parent → cascade đến child (nếu có) | Xóa User → xóa theo Profile, Settings, Preferences | P1 |
| Xóa parent → block nếu có child đang active | Xóa Department → block nếu còn Employee active | P1 |
| Archive thay vì xóa → liên kết vẫn hoạt động | Archive User → Order vẫn hiển thị tên user, không hiện "Deleted" | P1 |
| Restore sau archive → state đúng | Restore User → có lại quyền truy cập, dữ liệu cũ còn nguyên | P2 |

---

## Ghi chú

- Impact cases thường là **ST** hoặc **EG** — viết scenario đầy đủ
- Scope trong Expected Results phải rõ: kiểm tra ở module nào, field nào
- Phân biệt với Happy case: happy case verify outcome trong cùng module; impact case verify outcome ở **module khác**
- Ví dụ đường ranh giới: "Lưu thành công → hiển thị đúng trang xác nhận" = happy case; "Lưu thành công → module kho hàng giảm tồn" = impact case
