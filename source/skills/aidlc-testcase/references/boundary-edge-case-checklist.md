# Boundary & Edge Case Checklist

Dùng checklist này để bổ sung boundary/edge case cho test case. Chỉ áp dụng mục liên quan — không thêm case generic vô nghĩa.

---

## Text Fields

- [ ] Rỗng cho required field
- [ ] Chỉ có khoảng trắng (spaces, tabs)
- [ ] Khoảng trắng đầu/cuối (leading/trailing spaces)
- [ ] Độ dài min - 1, min, max, max + 1
- [ ] Ký tự đặc biệt: `!@#$%^&*()_+-=[]{};':",.<>/?`
- [ ] Unicode/non-English: tiếng Việt có dấu, 日本語, العربية
- [ ] Emoji: 🔥 👍 ❤️
- [ ] Chuỗi rất dài (paste 10000+ ký tự)
- [ ] Tên trùng lặp, case sensitivity (`Test` vs `test` vs `TEST`)
- [ ] HTML/Script injection: `<script>alert(1)</script>`, `<img onerror=...>`
- [ ] SQL injection: `' OR 1=1 --`, `"; DROP TABLE --`

## Numeric Fields

- [ ] Rỗng
- [ ] Zero (0)
- [ ] Số âm (-1, -999)
- [ ] Số thập phân (1.5, 0.001)
- [ ] Số rất lớn (999999999, MAX_INT)
- [ ] Ký tự không phải số ("abc", "12abc")
- [ ] Ký hiệu khoa học (1e10, 2.5E-3)
- [ ] Có dấu phân cách (1,000 hoặc 1.000)
- [ ] Min - 1, Min, Max, Max + 1
- [ ] Precision/rounding cho tiền tệ, phần trăm

## Date & Time Fields

- [ ] Rỗng cho required date
- [ ] Format sai (31/13/2025, 2025-13-01)
- [ ] Ngày bắt đầu > ngày kết thúc
- [ ] Ngày bắt đầu = ngày kết thúc
- [ ] Ngày quá khứ, hôm nay, tương lai
- [ ] Ngày nhuận (29/02)
- [ ] Biên tháng/năm (31/01, 28/02, 30/06)
- [ ] Timezone khác nhau
- [ ] Ngày hết hạn (expired date)
- [ ] Giới hạn past-only hoặc future-only

## Dropdown & Multi-select

- [ ] Không chọn gì (no selection)
- [ ] Chọn 1 option hợp lệ
- [ ] Chọn tất cả (select all)
- [ ] Chọn vượt max cho phép (max + 1)
- [ ] Chọn trùng
- [ ] Option bị disabled
- [ ] Thay đổi parent field sau khi child đã có value

## File Upload & Attachment

- [ ] Không upload file
- [ ] File type hỗ trợ (.pdf, .jpg, .png, ...)
- [ ] File type không hỗ trợ (.exe, .bat, .sh)
- [ ] File rỗng (0 byte)
- [ ] File đúng max size
- [ ] File vượt max size
- [ ] Nhiều file cùng lúc
- [ ] Tên file trùng
- [ ] Tên file có ký tự đặc biệt
- [ ] File bị hỏng (corrupted)
- [ ] Preview, xoá, thay thế, download file đã upload
- [ ] File vẫn còn sau save/reopen

## Search, Filter, Sort, Pagination

- [ ] Exact match
- [ ] Partial match (substring)
- [ ] Case khác nhau (HOA/thường)
- [ ] Ký tự đặc biệt trong search
- [ ] Không có kết quả
- [ ] Clear/reset search
- [ ] 1 filter, nhiều filter kết hợp
- [ ] Filter combination không hợp lệ
- [ ] Reset all filters
- [ ] Sort ascending/descending
- [ ] Sort với giá trị rỗng
- [ ] Sort sau khi filter
- [ ] Trang đầu, trang sau, trang trước, trang cuối
- [ ] Thay đổi page size
- [ ] Không có record nào (empty state)

## Workflow & Permissions

- [ ] Role không có quyền
- [ ] Role read-only
- [ ] Owner vs non-owner
- [ ] Approver vs requester
- [ ] User bị inactive/disabled
- [ ] Transition hợp lệ
- [ ] Transition không hợp lệ (skip bước)
- [ ] Resubmit record đã bị reject
- [ ] Edit record đã cancelled
- [ ] Truy cập trực tiếp URL/API restricted resource

## Rare User Behavior

- [ ] Double-click submit
- [ ] Navigate away khi có unsaved changes
- [ ] Refresh browser giữa form
- [ ] Back button sau submit
- [ ] 2 user/tab edit cùng 1 record (concurrent)
- [ ] Session timeout giữa thao tác
- [ ] Copy-paste dữ liệu lớn vào field
- [ ] Resize browser/responsive breakpoint
- [ ] Disable JavaScript (nếu relevant)
- [ ] Slow network / timeout
