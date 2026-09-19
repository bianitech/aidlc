# Navigation Cases — Suggestion File

Dùng để sinh **nhóm Navigation** (Phase 4.1).

Lấy các case phù hợp với navigation structure của spec. Không áp dụng tất cả — bỏ qua những case không liên quan.

---

## Direct URL Access

| Case | Mô tả | Priority |
|------|-------|----------|
| Truy cập URL hợp lệ khi đã đăng nhập | Nhập URL trực tiếp → load đúng trang | P1 |
| Truy cập URL khi chưa đăng nhập | Redirect về trang login, sau login redirect về URL ban đầu | P1 |
| Truy cập URL với ID không tồn tại | `/resource/99999` → hiển thị 404 hoặc redirect về danh sách | P1 |
| Truy cập URL với ID không thuộc về user | `/orders/123` (của user khác) → 403 hoặc redirect | P1 |
| Bookmark URL sau khi resource bị xóa | Vào URL resource đã delete → 404 hoặc redirect có thông báo | P2 |

---

## Menu & Sidebar Navigation

| Case | Mô tả | Priority |
|------|-------|----------|
| Click menu item → navigate đúng trang | Mỗi menu item dẫn đến trang đúng | P0 |
| Active state đúng | Menu item của trang hiện tại được highlight | P1 |
| Menu item bị disabled (theo quyền) | User không có quyền → menu item ẩn hoặc disabled | P1 |
| Menu collapse/expand (sidebar) | Click collapse → sidebar thu lại, nội dung chính mở rộng | P2 |
| Sub-menu dropdown | Hover/click vào menu có sub-menu → dropdown hiển thị đúng | P1 |

---

## Tab Navigation

| Case | Mô tả | Priority |
|------|-------|----------|
| Click tab → nội dung đúng tab hiển thị | Nội dung switch đúng, không bị lẫn | P0 |
| Active tab hiển thị đúng style | Tab đang chọn có style khác biệt | P1 |
| Chuyển tab → không mất data | Data tab A không bị reset khi đổi sang tab B rồi quay lại A | P1 |
| Default tab khi load trang | Trang mở lần đầu → tab mặc định được chọn | P1 |
| Tab đầu tiên / cuối cùng | Tab đầu không có Previous, tab cuối không có Next | P2 |

---

## Breadcrumb

| Case | Mô tả | Priority |
|------|-------|----------|
| Breadcrumb hiển thị đúng hierarchy | Trang hiện tại trong breadcrumb đúng path | P1 |
| Click breadcrumb item → navigate đúng | Click node cha → quay về trang cha | P1 |
| Node cuối (current page) không click được | Current page trong breadcrumb không phải link | P2 |
| Breadcrumb khi truy cập sâu (nested) | Path dài → breadcrumb truncate hoặc scroll đúng | P2 |

---

## Pagination

| Case | Mô tả | Priority |
|------|-------|----------|
| Click Next → trang tiếp theo load đúng | Items trang 2 khác trang 1, không trùng lặp | P1 |
| Click Previous → trang trước load đúng | Quay về trang trước với dữ liệu đúng | P1 |
| Click số trang cụ thể | Nhảy đến đúng trang | P1 |
| Trang đầu → Previous bị disabled | Không thể về trang 0 | P1 |
| Trang cuối → Next bị disabled | Không thể qua trang không tồn tại | P1 |
| Thay đổi page size → reset về trang 1 | Sau khi đổi 10→25 items/trang, về trang 1 | P2 |
| URL reflect page number | URL thay đổi khi chuyển trang (cho phép bookmark) | P2 |
| Tổng số items và số trang hiển thị đúng | "Showing 21-30 of 150 items" chính xác | P1 |

---

## Back & Forward Button

| Case | Mô tả | Priority |
|------|-------|----------|
| Browser Back → quay về trang trước | Back button trình duyệt hoạt động đúng | P1 |
| Back sau khi submit form → không tái submit | Sau submit thành công → Back → không bị submit lại | P1 |
| Back sau redirect → không loop | Sau redirect A→B → Back từ B về đúng nơi trước A | P2 |
| Forward sau Back | Browser Forward hoạt động đúng | P2 |

---

## Deep Link & URL State

| Case | Mô tả | Priority |
|------|-------|----------|
| URL phản ánh trạng thái hiện tại | Filter/search/sort được mã hóa trong URL | P2 |
| Chia sẻ URL → người khác thấy cùng view | Copy URL, mở tab mới → cùng kết quả | P2 |
| URL với query params hợp lệ | `?page=2&sort=name&order=asc` → load đúng | P1 |
| URL với query params không hợp lệ | `?page=abc` → fallback về mặc định, không crash | P2 |
| Hash navigation | Scroll đến đúng section khi click anchor link | P2 |

---

## Scroll Behavior

| Case | Mô tả | Priority |
|------|-------|----------|
| Navigate đến trang mới → scroll về top | Không giữ vị trí scroll của trang trước | P1 |
| Scroll position giữ khi Back (nếu có yêu cầu) | Back về list → giữ vị trí scroll | P2 |
| Sticky header/navbar | Header vẫn hiển thị khi scroll xuống | P1 |
| Infinite scroll load thêm | Scroll xuống cuối → items tiếp theo load | P1 |

---

## Loading States

| Case | Mô tả | Priority |
|------|-------|----------|
| Loading indicator hiển thị khi navigate | Spinner hoặc skeleton xuất hiện khi đang load | P1 |
| Loading state không bị stuck | Sau max timeout → hiển thị error hoặc empty state | P2 |
| Click nhiều lần trong khi đang load | Không tạo duplicate request hoặc flash content | P2 |
