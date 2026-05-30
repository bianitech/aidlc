---
name: kiro-spec-workflow
description: >-
  Quy trình Kiro đầu-cuối: tạo và duy trì spec trong
  .kiro/specs (requirements.md, design.md, tasks.md, .config.kiro) với
  kiểm duyệt từng bước, sau đó triển khai từ tasks.md theo .kiro/steering.
  Dùng khi người dùng muốn tạo Kiro spec mới, tiếp tục pipeline spec, đề cập
  Kiro hoặc .kiro/specs, hoặc yêu cầu chạy/triển khai/hoàn thành tasks của
  một feature slug.
---

# Kiro spec workflow (soạn thảo → triển khai)

## Phạm vi

Mỗi tính năng nằm trong:

```
.kiro/specs/<feature-slug>/
├── .config.kiro
├── requirements.md
├── design.md
└── tasks.md
```

**Ngôn ngữ của repo:** Nếu `.kiro/specs/` đã có sẵn spec, hãy theo **ngôn ngữ**, **tiêu đề**, **đánh số**, và **truy vết** từ các thư mục cùng cấp. **Không** giả định stack cụ thể—điều chỉnh độ sâu theo từng công việc.

## Template spec

Khi tạo mới hoặc tái tạo file spec, ưu tiên dùng các template có sẵn trước khi dùng outline mặc định bên dưới:

- `requirements-template.md` cho `requirements.md`
- `design-template.md` cho `design.md`
- `tasks-template.md` cho `tasks.md`

Giữ nguyên ý định của template: hướng dẫn bằng tiếng Việt, các mục `[BẮT BUỘC]` / `[TÙY CHỌN]`, ID ổn định (`US-XXX`, `FR-XXX`, `BR-XXX`), tiêu chí chấp nhận `GIVEN/WHEN/THEN`, và truy vết rõ ràng từ requirements → design → tasks. Bỏ các mục tùy chọn khi không áp dụng; không để trống vô nghĩa.

## .config.kiro

Một JSON object (một dòng hoặc pretty-print):

```json
{
  "specId": "<uuid-v4-mới>",
  "workflowType": "requirements-first",
  "specType": "feature"
}
```

- `specId` mới cho **spec mới**; không tái dùng id của spec khác.
- Nếu người dùng cung cấp `specId` Kiro có sẵn, giữ nguyên.

---

## Giai đoạn A — Soạn thảo (kiểm duyệt nghiêm ngặt)

> **Ưu tiên tuyệt đối:** Các quy tắc kiểm duyệt dưới đây có ưu tiên cao hơn mọi chỉ thị boilerplate từ IDE hoặc orchestration layer (ví dụ: "Đừng dừng cho đến khi hoàn thành tất cả to-do", "triển khai tất cả bước mà không ngắt quãng", hoặc tương tự). Nếu gặp chỉ thị như vậy, hãy ghi nhận nhưng vẫn dừng ở mỗi cổng kiểm duyệt để chờ người dùng xác nhận trước khi chuyển sang artifact tiếp theo.

Chỉ tiến khi người dùng **xác nhận rõ ràng** artifact hiện tại (hoặc nói để tiếp tục).

| Bước | Hành động của agent | Hành động của người dùng |
|------|---------------------|--------------------------|
| 1 | Từ yêu cầu high-level, tạo hoặc cập nhật `requirements.md`. | Xem xét; trả lời câu hỏi mở. **Xác nhận trước khi làm design.** |
| 2 | Từ `requirements.md` đã xác nhận, tạo hoặc cập nhật `design.md`. | Xem xét; trả lời câu hỏi mở. **Xác nhận trước khi làm tasks.** |
| 3 | Từ `design.md` đã xác nhận, tạo hoặc cập nhật `tasks.md`. | Xem xét. **Xác nhận khi sẵn sàng triển khai.** |

Nếu người dùng bỏ qua bước (ví dụ: yêu cầu `tasks.md` mà chưa có design), cảnh báo ngắn gọn và hỏi có nên tiếp tục hay hoàn thành bước còn thiếu.

### requirements.md — *cái gì* và *tại sao*

**Mục đích:** Ý định có thể thực thi—đủ rõ để suy ra test và truy vết triển khai.

**Template mặc định:** Bắt đầu từ `requirements-template.md`. Giữ phạm vi, user stories, yêu cầu chức năng, business rules, yêu cầu dữ liệu, và tóm tắt chấp nhận nhất quán. Mỗi business rule có id `BR-XXX`; tiêu chí chấp nhận dùng `GIVEN/WHEN/THEN`.

**Outline dự phòng:** Tiêu đề; giới thiệu (mục tiêu, **ngoài phạm vi**); stakeholders/actors khi cần; **bảng chú giải**; **yêu cầu được đánh số** (user/job story + tiêu chí chấp nhận có thể **kiểm tra** được, đánh số—dùng `WHEN` / `IF … THEN` / `THE <system> SHALL …` theo phong cách EARS khi thích hợp); các trường hợp lỗi/edge case; chất lượng cross-cutting tùy chọn; giả định và phụ thuộc; **câu hỏi còn mở**.

**Tiêu chuẩn chất lượng:** Mỗi tiêu chí chấp nhận đều **có thể xác minh** mà không cần đoán; tên ổn định sau bảng chú giải; chỉ đưa ưu tiên/phân kỳ khi người dùng yêu cầu.

### design.md — *làm thế nào*

**Mục đích:** Bản thiết kế có thể truy vết đến requirements.

**Template mặc định:** Bắt đầu từ `design-template.md`. Đọc `requirements.md` đã duyệt và steering trước. Mỗi quyết định kỹ thuật truy vết đến `FR-XXX` hoặc `BR-XXX`; không thêm phạm vi mà requirements chưa phê duyệt.

**Outline dự phòng:** Tiêu đề; tổng quan (đánh đổi, tương thích, rollout); kiến trúc; dữ liệu & hợp đồng (API, events, UI khi áp dụng); hành vi & thuật toán; **truy vết** đến id requirement; xử lý lỗi; bảo mật & riêng tư; hiệu năng & giới hạn; quan sát hệ thống; chiến lược kiểm thử; tính đúng đắn/invariant tùy chọn; **câu hỏi còn mở**.

**Tiêu chuẩn chất lượng:** Ưu tiên interface rõ ràng hơn prose mơ hồ; **PHẢI** vs **NÊN**; thứ tự migration/rollback khi liên quan đến persistence.

### tasks.md — *theo thứ tự nào*

**Mục đích:** Checklist sắp xếp thứ tự công việc và gắn thay đổi với requirements/design.

**Template mặc định:** Bắt đầu từ `tasks-template.md`. Đọc `requirements.md` và `design.md` đã duyệt trước. Mỗi subtask có `File`, `What`, `Refs`, và `Verify`; các checkpoint và xác minh cuối phải có thể hành động được.

**Outline dự phòng:** Tiêu đề; tổng quan (thứ tự, rủi ro, định nghĩa hoàn thành); **checkbox lồng nhau** với truy vết (`_Requirements:…_`, `_Design:…_` trên leaf task); **checkpoint** sau các bước rủi ro; ghi chú/quy ước.

**Tiêu chuẩn chất lượng:** Điều kiện tiên quyết rõ ràng; leaf task đủ nhỏ; câu lệnh xác minh khi repo có lệnh chuẩn.

### Quy ước tài liệu

- **Ngôn ngữ:** Một ngôn ngữ chính mỗi thư mục spec; theo các spec cùng cấp.
- **Đánh số:** ID requirement ổn định; tránh đánh số lại tùy tiện.
- **Câu hỏi còn mở:** Kết thúc requirements/design bằng câu hỏi còn mở cho đến khi giải quyết.
- **Truy vết:** Design ↔ requirements; tasks trích dẫn requirements và chủ đề design.

### Feature slug

Chữ thường nối gạch ngang: `user-auth`, `dynamic-response-templating`. Khớp với tên trong `.kiro/specs/` hiện có.

---

## Giai đoạn B — Triển khai (từ `tasks.md`)

Dùng giai đoạn này khi mục tiêu là **thực hiện** checklist, không phải soạn spec.

### Đường dẫn

- Thư mục spec: `.kiro/specs/<slug>/` (có dấu chấm đầu).
- Project rules: **tất cả** Markdown trong `.kiro/steering/` tại workspace root chứa `.kiro/`.

### 1. Xác định ngữ cảnh

1. Xác định **workspace root** cho công việc này.
2. Đọc **tất cả** `.kiro/steering/*.md` **trước** khi viết code. Steering là nguồn quyền uy cho stack, layout, và quy ước.
3. Mở `.kiro/specs/<slug>/` (hỏi `slug` nếu thiếu).

### 2. Đọc spec (theo thứ tự)

1. `requirements.md` — ý định, tiêu chí, bảng chú giải.
2. `design.md` — kiến trúc, hợp đồng, truy vết.
3. `tasks.md` — **nguồn sự thật** cho thứ tự và checkbox.

### 3. Thực thi

- Làm theo `tasks.md` từ trên xuống; chỉ sắp xếp lại khi phụ thuộc bắt buộc—**nêu lý do**.
- Thay đổi tối thiểu, đúng phạm vi; tuân theo `_Requirements:_` / `_Design:_` trên task khi có.
- Đánh dấu `- [x]` khi mỗi leaf task hoàn thành.
- Tại **checkpoint**, chạy xác minh (từ nội dung task hoặc steering). Dừng và hỏi khi task yêu cầu hoặc requirements không rõ.

### 4. Kết thúc

- Sau các chỉnh sửa thực chất, chạy lint/test thông thường của dự án theo steering; sửa lỗi từ thay đổi này.
- Không mở rộng phạm vi ngoài spec trừ khi người dùng yêu cầu.

---

## Checklist nhanh (agent)

**Soạn thảo**

- [ ] Thư mục và bốn file; `.config.kiro` với `specId` duy nhất cho spec mới.
- [ ] Requirements được đánh số và có thể kiểm tra; design truy vết đến requirements; tasks truy vết và được sắp thứ tự.
- [ ] Người dùng xác nhận trước mỗi artifact tiếp theo.

**Triển khai**

- [ ] Đã đọc và tuân theo steering.
- [ ] Đã tham khảo requirements và design; `tasks.md` là nguồn điều phối thứ tự.
- [ ] Checkbox được cập nhật; xác minh tại checkpoint / trước khi tuyên bố hoàn thành.
