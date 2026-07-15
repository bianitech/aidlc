# QA Coverage Checklist

Dùng checklist này để tìm coverage gap sau khi đọc requirement. Chỉ áp dụng mục liên quan — không thêm case generic vô nghĩa.

---

## 1. Navigation (nếu có UI)

- [ ] Điều hướng đến trang/màn hình chính
- [ ] Breadcrumb hiển thị đúng hierarchy
- [ ] Tab/menu navigation hoạt động
- [ ] Deep link / direct URL access
- [ ] Back/forward browser button behavior
- [ ] Redirect sau login/logout/action
- [ ] Mobile navigation (hamburger menu, swipe)
- [ ] 404 / page not found handling

## 2. UI

### Layout & Style
- [ ] Responsive design (mobile, tablet, desktop)
- [ ] Font, color, spacing theo design system
- [ ] Alignment, grouping logic
- [ ] Dark mode / theme (nếu có)

### Elements
- [ ] Label/text hiển thị đúng (không typo, đúng ngôn ngữ)
- [ ] Placeholder text
- [ ] Tooltip / help text
- [ ] Hint / description text
- [ ] Icon ý nghĩa rõ ràng
- [ ] Required field indicator (*)

### Conditions
- [ ] Điều kiện hiển thị/ẩn element
- [ ] Enable/disable states
- [ ] Read-only states
- [ ] Loading states
- [ ] Empty states
- [ ] Error states

### Validation
- [ ] Required field validation (submit form trống)
- [ ] Format validation (email, phone, date)
- [ ] Range validation (min/max)
- [ ] Real-time validation vs on-submit
- [ ] Error message hiển thị đúng vị trí, đúng nội dung

### Events
- [ ] Click, double-click
- [ ] Hover
- [ ] Focus/blur
- [ ] Keyboard events (Enter submit, Tab navigation, Escape close)
- [ ] Scroll behavior
- [ ] Drag & drop (nếu có)

## 3. Response (API)

- [ ] Success response (200, 201)
- [ ] Validation error (400, 422)
- [ ] Authentication error (401)
- [ ] Authorization error (403)
- [ ] Not found (404)
- [ ] Server error (500)
- [ ] Timeout handling
- [ ] Retry mechanism
- [ ] Response body structure đúng
- [ ] Error message từ API hiển thị đúng trên UI

## 4. Data Flow

- [ ] User input → gửi đúng trong API request body
- [ ] API request → lưu đúng vào DB
- [ ] DB data → hiển thị đúng trên màn kết quả
- [ ] Edit flow: load data cũ → sửa → save → verify data mới
- [ ] Delete flow: xoá → verify không còn trong list/DB
- [ ] Data type conversion (string → number, date format)
- [ ] Data truncation / overflow handling
- [ ] Data persistence sau refresh, logout/login, close/reopen

## 5. Performance

- [ ] Page load time (first load, subsequent load)
- [ ] API response time under normal load
- [ ] Large dataset handling (1000+ records)
- [ ] Search/filter performance với nhiều data
- [ ] File upload/download speed với file lớn
- [ ] Concurrent users (nếu có yêu cầu)
- [ ] Memory leak khi thao tác lâu
- [ ] Lazy loading / pagination effectiveness

## 6. Security

- [ ] Authentication required cho protected resources
- [ ] Authorization — role-based access control
- [ ] SQL injection prevention
- [ ] XSS prevention
- [ ] CSRF protection
- [ ] Sensitive data không lộ trong URL/response/log
- [ ] Password masking, không hiện plain text
- [ ] Session timeout & invalidation
- [ ] Rate limiting cho sensitive endpoints
- [ ] File upload type/content validation (không chỉ extension)

## 7. Impact (Cross-module)

- [ ] Thay đổi data ở module A → hiển thị đúng ở module B
- [ ] Xoá record → reference ở module khác xử lý thế nào
- [ ] Permission change → ảnh hưởng tức thì hay cần re-login
- [ ] Config change → apply ngay hay cần restart
- [ ] Cache invalidation khi data thay đổi
- [ ] Notification/email trigger khi action xảy ra
- [ ] Audit log ghi đúng khi thao tác
- [ ] Backward compatibility (nếu có version API)

---

## Checklist áp dụng theo feature type

| Feature type | Areas bắt buộc | Areas tuỳ chọn |
|-------------|-----------------|----------------|
| CRUD form | UI, Response, Data Flow, Security | Navigation, Performance, Impact |
| List/Search | UI, Response, Data Flow, Performance | Navigation, Impact |
| Workflow/Approval | UI, Response, Data Flow, Security, Impact | Performance |
| File upload/export | UI, Response, Data Flow, Performance, Security | Impact |
| Dashboard/Report | UI, Response, Performance, Data Flow | Navigation |
| Auth/Permission | Security, Response, UI, Impact | — |
| API-only (no UI) | Response, Data Flow, Security, Performance | Impact |
