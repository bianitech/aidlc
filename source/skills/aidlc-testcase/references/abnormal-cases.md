# Abnormal Cases — Suggestion File

Dùng để sinh **Logic > Case error** (Phase 4.6).

Mỗi item đã được gán loại: **ST** (exception flow — có thứ tự bước) hoặc **EG** (trigger đơn lẻ).

---

## Cách dùng

1. Đọc danh sách → chọn các case phù hợp với spec (không lấy tất cả)
2. Cân nhắc: feature này có flow phức tạp, session, network dependency, concurrent access không?
3. Với case loại **ST**: viết scenario đầy đủ (precondition → steps → expected)
4. Với case loại **EG**: trigger đơn lẻ, không cần nhiều bước

---

## Network & Connectivity

| Case | Loại | Mô tả |
|------|------|-------|
| Mất kết nối giữa chừng | ST | User đang thao tác → mất mạng → submit → kiểm tra behavior |
| Slow network (timeout) | ST | Request timeout do mạng chậm → hệ thống hiển thị thông báo và fallback |
| Server error (5xx) | EG | API trả về 500 khi submit form hợp lệ |
| Service unavailable (503) | EG | Dependent service không khả dụng |
| Partial response | EG | API trả về response incomplete/malformed |

---

## Session & Authentication

| Case | Loại | Mô tả |
|------|------|-------|
| Session hết hạn giữa form | ST | User đang điền form → session expired → submit → được redirect về login, data có được giữ không? |
| Session hết hạn giữa wizard | ST | User ở step 3/5 → session expired → login lại → có quay lại đúng bước không? |
| Đăng nhập cùng lúc 2 thiết bị | EG | Đăng nhập tab B trong khi tab A đang mở → behavior tab A |
| Token hết hạn (API) | EG | Gửi request với expired JWT/Bearer token |
| Session invalidation sau logout | EG | Sau logout, dùng lại session token cũ → phải bị reject |

---

## Form & Data Entry

| Case | Loại | Mô tả |
|------|------|-------|
| Refresh giữa form | ST | Điền 1 phần form → F5 refresh → data có được giữ không? |
| Back button sau submit thành công | ST | Submit form → success → nhấn Back → không tái submit, hoặc hiện cảnh báo |
| Back button về bước trước (wizard) | ST | Wizard step 3 → click Back về step 2 → data step 2 còn hay reset? |
| Đóng tab giữa chừng | EG | User đóng tab đang có form chưa submit → draft có được lưu không? |
| Paste dữ liệu bất thường | EG | Paste từ clipboard chứa HTML hoặc ký tự đặc biệt |
| Copy-paste từ Excel | EG | Dữ liệu từ Excel có thể chứa tab, newline ẩn |

---

## Concurrent Operations

| Case | Loại | Mô tả |
|------|------|-------|
| Double-click Submit | EG | Click nút Submit 2 lần nhanh → chỉ tạo 1 record |
| Submit 2 tab cùng lúc | ST | Mở form ở 2 tab, submit gần như đồng thời → behavior |
| Concurrent edit | ST | User A và User B cùng edit 1 record → User A save → User B save → conflict handling |
| Delete record đang được edit | EG | User A edit record → User B delete record → User A save → behavior |
| Concurrent status change | EG | 2 admin cùng approve cùng 1 request → chỉ 1 succeed |

---

## Navigation & Workflow

| Case | Loại | Mô tả |
|------|------|-------|
| Truy cập trực tiếp URL bước sau (skip step) | ST | Truy cập trực tiếp URL của step 3 wizard khi chưa hoàn thành step 1, 2 |
| Quay lại sau khi đã hoàn thành workflow | ST | Sau khi Approve, nhấn Back → không thể edit lại trạng thái đã khóa |
| Deep link với ID không hợp lệ | EG | Truy cập `/orders/99999999` với ID không tồn tại → 404 hoặc redirect |
| Bookmark URL sau khi resource bị xóa | ST | Vào bookmark URL resource đã bị xóa → hiện 404 hoặc redirect về danh sách |
| Transition trạng thái không hợp lệ | EG | Cố chuyển từ "Cancelled" → "Approved" (bỏ qua giai đoạn) |

---

## Data Integrity

| Case | Loại | Mô tả |
|------|------|-------|
| Xóa record đang được tham chiếu | ST | Xóa Category đang có Products → hiển thị warning hoặc cascade |
| Tạo record trùng lặp | EG | Submit form 2 lần nhanh → tạo 2 record giống nhau |
| Import data có duplicate | ST | Import file chứa duplicate rows → hệ thống xử lý thế nào (skip/update/error) |
| Update record khi đang được sử dụng | EG | Update Permission role trong khi user đang dùng session với role cũ |

---

## File Operations

| Case | Loại | Mô tả |
|------|------|-------|
| Upload bị interrupt | ST | Upload file lớn → mất kết nối giữa chừng → file có bị corrupt không? |
| Download file đang được tạo | EG | Request download file đang được generate → behavior |
| Disk full | EG | Upload khi server không còn đủ dung lượng |
| File bị xóa sau khi tải lên | EG | Link download trỏ đến file đã bị xóa khỏi storage |

---

## Browser & Client

| Case | Loại | Mô tả |
|------|------|-------|
| Disable JavaScript | EG | Tắt JS → form còn hoạt động không? validation còn chạy không? |
| Multiple browser tabs | EG | Mở cùng 1 trang trên 2 tab, thao tác ở 1 tab → tab kia có bị stale không? |
| Print page hoặc PDF export | EG | Print khi đang có modal, tooltip hiển thị |
| Browser autofill sai | EG | Browser autofill điền sai vào field (VD: điền password vào field khác) |

---

## Ghi chú

- Không áp dụng tất cả cases — chỉ lấy những case có **khả năng thực tế** xảy ra với spec hiện tại
- Priority mặc định: ST exception flow → P2; EG → P2/P3
- Các case security-related (session, token) → xem thêm `security-cases.md`
