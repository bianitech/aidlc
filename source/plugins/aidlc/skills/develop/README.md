# aidlc:develop

Skill hợp nhất quy trình tạo **steering** (hướng dẫn AI cấp dự án), **spec** (thiết kế cấp tính năng), **Quick Flow** (một file plan cho task nhỏ) và **Vibe code** (sửa thẳng cho light change). AI tự nhận diện ý định của bạn và chạy đúng flow.

---

## Input (Đầu vào)

| Bạn muốn làm gì | Input cần cung cấp |
|---|---|
| Tạo/cập nhật steering (product, tech, structure) | Mô tả dự án, stack, kiến trúc — hoặc repo có sẵn code để AI tự phân tích |
| Tạo/cập nhật spec cho feature | Mô tả tính năng cần xây dựng |
| Triển khai code từ spec | Tên spec + detail (vd. `article-management` / `web`) đã có `tasks.md` |
| Fix bug / CR nhỏ / tính năng nhỏ (Quick Flow) | Mô tả bug/CR/tính năng — AI soạn một file plan để bạn duyệt |
| Thay đổi cực nhỏ (Vibe code) | Mô tả thay đổi — AI sửa thẳng, không tạo file tài liệu |

---

## Output (Đầu ra)

### Steering (cấp dự án)

```
docs/steerings/                (= steering_dir)
├── overview.md     # Các project, quan hệ, thuật ngữ chung — dưới 100 dòng
└── {project}/      # Mỗi project một thư mục
    ├── product.md      # Điểm vào: domain, business rules, thuật ngữ + bản đồ steering
    ├── tech.md         # Stack, coding standards, forbidden patterns
    ├── structure.md    # Kiến trúc, thư mục, dependency rules
    └── details/        # Tùy chọn: case cụ thể nhưng quan trọng (entity map, tích hợp ngoài, code mẫu...)
```

Steering viết ở mức **quy luật**, không liệt kê hiện trạng: thêm feature mới theo đúng steering thì steering vẫn đúng, không phải bổ sung. Case cụ thể cần ghi lại thì tách vào `details/`, mỗi chủ đề một file.

AI luôn đọc `overview.md` + `product.md`; viết/sửa code thì đọc thêm `tech.md`, `structure.md`; file `details/` chỉ đọc khi việc đang làm khớp cột "Khi nào đọc" trong Bản đồ steering (`product.md` Section 0).

### Spec (cấp tính năng)

```
docs/specs/{spec}/details/{detail}/   (= detail_dir; detail = {project}[_{subspec}])
├── requirements.md   # Cái gì & tại sao
├── design.md         # Làm thế nào
└── tasks.md          # Thứ tự triển khai
```

Tài liệu (bộ spec, plan, CR, fixbug) đụng nhiều project vẫn là một tài liệu, đặt ở detail của project chính; mỗi project khác có file trỏ `details/{project}[_{subspec}]/ref_{file}` (cùng subspec với tài liệu chính) để nhìn thư mục là thấy phạm vi. Chi tiết: `shared/conventions.md` § Tài liệu xuyên project.

### Triển khai

Code được viết theo `tasks.md`, checkbox được tick `[x]` khi hoàn thành từng task. Sau khi coding, AI tự chạy **Quality Gate** theo `references/code-criteria.md` — sửa code đến khi checklist pass rồi mới báo hoàn thành.

---

## Cách kích hoạt & sử dụng

### Kích hoạt

**Cách 1 (chính):** Gõ `/aidlc:develop` để kích hoạt skill trực tiếp, sau đó mô tả yêu cầu:

```text
/aidlc:develop
Tạo steering cho dự án này. Stack: NestJS, PostgreSQL, React.
```

**Cách 2:** Prompt trực tiếp — nếu nội dung chứa từ khoá kích hoạt (như "tạo steering", "tạo spec", "triển khai"), rule `aidlc-develop-trigger` sẽ tự động nhận diện và gọi skill. AI tự nhận diện flow phù hợp.

### Steering Flow

**Input tối thiểu:** Overview dự án + tech stack (hoặc repo có sẵn code để AI tự phân tích).

```text
Tạo steering cho dự án này.
- Sản phẩm: Hệ thống quản lý đơn hàng cho chuỗi F&B
- Actors: Admin, Staff, Customer
- Stack: NestJS, PostgreSQL, React, Redis
...
```

Hoặc attach tài liệu PRD/overview nếu có, kèm câu: "Tạo steering dựa trên tài liệu này."

**Pipeline:** `product.md` → `tech.md` → `structure.md` (mỗi bước dừng chờ bạn xác nhận; file `details/` nếu có được tạo cùng bước liên quan)

### Spec Flow

**Input tối thiểu:** High-level requirement của tính năng — mô tả cái gì cần làm, cho ai, kết quả mong muốn.

```text
Tạo spec cho tính năng user-auth.
- User có thể đăng ký bằng email/password
- Xác thực email qua OTP
- Đăng nhập trả về JWT, refresh token
- Quên mật khẩu qua email reset link
- Admin có thể khóa/mở tài khoản
```

Hoặc attach file requirement/brief có sẵn, kèm câu: "Tạo spec dựa trên tài liệu này."

Nếu đã có SRS/BD hoặc tài liệu requirement hoàn thiện (tài liệu **base-on**), `requirements.md` chỉ ghi phần chưa có hoặc khác base-on — phần còn lại trỏ ID, không viết lại.

**Pipeline:** `requirements.md` → `design.md` → `tasks.md` (mỗi bước dừng chờ bạn xác nhận)

### Triển khai từ spec có sẵn

**Input tối thiểu:** Tên spec (và detail nếu spec có nhiều detail) đã có `tasks.md`.

```text
Triển khai tasks của feature user-auth.
```

AI đọc steering + spec rồi code theo `tasks.md` từ trên xuống.

### Quick Flow (task nhỏ)

Cho bug, change request nhỏ, hoặc tính năng mới nhỏ chưa có spec. AI soạn **một file plan duy nhất** (`fixbug_{bug}.md` / `cr_{cr}.md` / `plan_{plan}.md`) trong thư mục detail của spec, dừng chờ bạn duyệt rồi mới code.

```text
Fix bug: nút "Lưu" ở màn hình profile không hoạt động khi email rỗng.
```

Nếu scope thực tế lớn hơn dự kiến (chạm schema, nhiều module, business flow mới...), AI sẽ đề xuất escalate lên Spec Flow.

### Vibe code (light change)

Cho thay đổi cực nhỏ, thấp rủi ro (sửa copy/label, config đơn lẻ, rename, thêm log, helper nhỏ isolated) với phạm vi ≤ 2 file và ≤ ~20 dòng (không tính file/code test), không chạm DB/API/business flow (tiêu chí đầy đủ: [`shared/light-change.md`](../../shared/light-change.md)). AI sửa thẳng, không tạo file tài liệu, rồi chạy lint/test liên quan và báo lại thay đổi.

### Quy trình chung

1. Gửi prompt với đủ context (mô tả hoặc tài liệu đính kèm)
2. AI tạo draft → bạn review
3. Xác nhận hoặc yêu cầu chỉnh sửa
4. AI tiến sang bước tiếp theo (cổng kiểm duyệt mỗi bước)
5. Lặp lại cho đến khi hoàn thành
6. AI báo kết quả và gợi ý bước tiếp (review ở phiên mới, sinh test case)

**Sửa spec / file plan đã có:** AI sửa tại chỗ, giữ nguyên số requirement; file phía sau bị ảnh hưởng (design, tasks) chuyển về `draft` để bạn duyệt lại, task đã tick bị ảnh hưởng được bỏ tick.

---

## Mẹo sử dụng

- Steering nên làm trước Spec — steering là "hợp đồng" giúp AI nhất quán xuyên suốt dự án
- Thay đổi cực nhỏ (copy/config/rename) → Vibe code, AI sửa thẳng; task nhỏ (bug/CR/tính năng nhỏ) → Quick Flow một file plan
- Có thể yêu cầu AI tạo cả 3 file steering cùng lúc (one-shot draft) rồi review sau
- Templates sẵn trong `templates/` — AI tự dùng, bạn không cần quan tâm
