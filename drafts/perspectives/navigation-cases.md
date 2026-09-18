# Navigation Cases

Danh sách case đề xuất cho nhóm Navigation.
Dùng cho: **Nhóm Navigation** trong testcase.md.

> Chỉ áp dụng mục phù hợp với feature. Bỏ qua mục không liên quan.

---

## Điều hướng cơ bản

| Case | Mô tả | Expected |
|------|-------|----------|
| Vào trang từ menu/sidebar | Click menu item dẫn đến màn hình | Màn hình hiển thị đúng, URL đúng |
| Vào trang từ button/link | Click button/link điều hướng | Màn hình hiển thị đúng |
| Breadcrumb đúng hierarchy | Khi ở trang con, breadcrumb hiển thị đúng cấp | VD: Home > Module > Detail |
| Breadcrumb có thể click | Click breadcrumb cấp cha | Điều hướng về trang cha |
| Tab navigation | Click từng tab | Tab tương ứng active, nội dung đổi |
| Deep link / direct URL | Truy cập trực tiếp URL của trang | Trang load đúng (nếu đã login) |

## Redirect

| Case | Mô tả | Expected |
|------|-------|----------|
| Redirect sau login thành công | Login → redirect đến trang chủ hoặc intended URL | Đúng trang |
| Redirect sau logout | Logout → redirect về trang login | Trang login hiển thị |
| Redirect sau submit/save thành công | Submit form → redirect đến trang kết quả | Trang đúng, data mới hiển thị |
| Redirect sau delete | Xoá record → redirect về list | List hiển thị, record đã mất |
| Intended URL redirect | Truy cập URL khi chưa login → login → về URL ban đầu | Đúng URL gốc |

## Browser Navigation

| Case | Mô tả | Expected |
|------|-------|----------|
| Back button sau navigate | Nhấn back → về trang trước | Trang trước hiển thị đúng state |
| Forward button | Nhấn forward sau back | Trang tiếp theo hiển thị đúng |
| Refresh trang | F5 / Ctrl+R | Trang reload, state phù hợp (form reset hay giữ?) |
| 404 — URL không tồn tại | Truy cập URL sai | Trang 404 thân thiện, có link về home |

## Mobile Navigation (nếu có)

| Case | Mô tả | Expected |
|------|-------|----------|
| Hamburger menu mở/đóng | Tap icon hamburger | Menu slide in/out |
| Swipe gesture | Swipe left/right (nếu có) | Navigate đúng |
| Bottom navigation bar | Tap icon bottom bar | Tab tương ứng active |
