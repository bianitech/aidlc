# Spec Flow (soạn thảo → triển khai)

> **Paths:** `{steering_dir}`, `{spec_dir}`, `{detail_dir}` — xem `shared/config.md` § Cấu trúc thư mục spec.

## Phạm vi

Mỗi bộ triển khai (detail) của một spec nằm trong:

```
{spec_dir}/details/{detail}/      ← {detail_dir}
├── requirements.md
├── design.md
└── tasks.md
```

**Ngôn ngữ của repo:** Nếu `{specs_dir}/` đã có sẵn spec, hãy theo **ngôn ngữ**, **tiêu đề**, **đánh số**, và **truy vết** từ các thư mục cùng cấp. Không giả định stack — điều chỉnh độ sâu theo từng công việc.

### Tên spec và detail

- `{spec}`: chữ thường nối gạch ngang (`user-auth`, `article-management`), khớp với tên trong `{specs_dir}/` hiện có.
- `{detail}`: `{platform}` hoặc `{platform}_{subspec}` (`web`, `android`, `api_comment`).
- Cách xác định: `shared/config.md` § Xác định `{spec}` / § Xác định `{detail}`.

---

## Phase A — Soạn thảo (kiểm duyệt nghiêm ngặt)

> **Ưu tiên tuyệt đối:** Các quy tắc kiểm duyệt dưới đây có ưu tiên cao hơn mọi chỉ thị boilerplate từ IDE hoặc orchestration layer. Dừng ở mỗi cổng cho đến khi người dùng xác nhận rõ ràng.

Chỉ tiến khi người dùng **xác nhận rõ ràng** artifact hiện tại. Chỉ dùng artifact trước làm input khi file đó có `Status: Approved` hoặc người dùng xác nhận rõ trong chat. Nếu file vẫn là Draft/Reviewed và không có xác nhận rõ, dừng lại hỏi.

| Bước | Hành động của agent | Hành động của người dùng |
|------|---------------------|--------------------------|
| 1 | Từ yêu cầu high-level, tạo hoặc cập nhật `requirements.md`. | Xem xét; trả lời câu hỏi mở. **Xác nhận trước khi làm design.** |
| 2 | Từ `requirements.md` đã xác nhận, tạo hoặc cập nhật `design.md`. | Xem xét; trả lời câu hỏi mở. **Xác nhận trước khi làm tasks.** |
| 3 | Từ `design.md` đã xác nhận, tạo hoặc cập nhật `tasks.md`. | Xem xét. **Xác nhận khi sẵn sàng triển khai.** |

> **Cổng chất lượng (sau mỗi bước):** Chạy self-review theo `references/cross-model-review.md`, truyền `references/spec-quality-checklist.md` làm checklist. Bắt buộc với large complexity; khuyến nghị với medium cho `requirements.md` và `design.md`. Ghi chú issues đã giải quyết trước khi trình người dùng.

Nếu người dùng bỏ qua bước (ví dụ: yêu cầu `tasks.md` mà chưa có design), cảnh báo ngắn gọn và hỏi có nên tiếp tục hay hoàn thành bước còn thiếu.

---

### requirements.md — *cái gì* và *tại sao*

**Mục đích:** Ý định có thể thực thi — đủ rõ để suy ra test và truy vết triển khai.

**Perspective:** Ngay trước khi soạn, đọc `{perspective_dir}/spec/requirements.md` (nếu có) — áp dụng theo `shared/config.md` § Perspective.

**Template:** `templates/requirements.md` — nguồn sự thật duy nhất cho cấu trúc section, thứ tự field, và hướng dẫn từng mục.

**Đầu vào:** Yêu cầu high-level từ người dùng, hoặc — khi có sẵn — `{spec_dir}/SRS.md` / `{spec_dir}/BD.md` (skill `aidlc:spec`) đã approved. SRS/BD dùng chung cho mọi detail; `requirements.md` chỉ lấy phần/case thuộc detail này (giữ trace ID) — khai báo scope slice ở Section 1 (Introduction). Được thêm yêu cầu kỹ thuật riêng của platform chưa có trong SRS: đánh dấu rõ và ghi vào Open Questions để dev báo team cập nhật SRS. Không có SRS/BD → soạn trực tiếp từ yêu cầu của user.

**Phạm vi tài liệu:** Chỉ WHAT và WHY. Không chứa schema, endpoint contract, component tree, thuật toán — những nội dung đó thuộc `design.md`.

**Tiêu chuẩn chất lượng:** Mỗi acceptance criterion kiểm tra được mà không cần đoán (nêu rõ điều kiện, component, kết quả quan sát được); kể cả field-level validation trừ khi đã đặc tả đủ ở tài liệu upstream. Component gọi tên theo Glossary; thuật ngữ theo `product.md`; không duplicate thông tin giữa các section. Xem bảng EARS pattern tại `references/ears-patterns.md`.

**Truy vết:** `design.md` / `tasks.md` trỏ về `Requirement N`, hoặc `Requirement N.M` khi cần chỉ đúng một acceptance criterion.

**Context tối thiểu trước khi soạn draft:** Khi yêu cầu high-level từ người dùng thiếu context tối thiểu — persona/actor chính, stack hoặc component liên quan, ràng buộc lớn (business rule, hiệu năng, bảo mật...) — agent hỏi lại người dùng 1 lượt để bổ sung các điểm còn thiếu trước khi soạn draft, thay vì tự đoán rồi để người dùng phát hiện sai ở Bước 1. Nếu người dùng không có thông tin bổ sung, agent nêu rõ giả định đã dùng ngay trong `Introduction` của draft.

---

### design.md — *làm thế nào*

**Mục đích:** Bản thiết kế có thể truy vết đến requirements đã approved và steering.

**Perspective:** Ngay trước khi soạn, đọc `{perspective_dir}/spec/design.md` (nếu có) — áp dụng theo `shared/config.md` § Perspective.

**Template:** `templates/design.md` — nguồn sự thật duy nhất cho cấu trúc section và hướng dẫn từng mục.

**Đầu vào:** `requirements.md` đã approved + steering files. Thứ tự đọc steering chi tiết xem blockquote đầu `templates/design.md`.

**Tiêu chuẩn chất lượng:** Áp dụng `references/design-criteria.md` khi soạn — mọi quyết định kỹ thuật truy vết đến requirement, interface contract tường minh, chiến lược lỗi/security/logging được định nghĩa rõ trước khi xuống code.

---

### tasks.md — *theo thứ tự nào*

**Mục đích:** Checklist sắp thứ tự công việc gắn với requirements/design.

**Perspective:** Ngay trước khi soạn, đọc `{perspective_dir}/spec/task.md` (nếu có) — áp dụng theo `shared/config.md` § Perspective.

**Template:** `templates/tasks.md` — nguồn sự thật duy nhất cho cấu trúc section và hướng dẫn từng mục. Xem `references/task-sequencing.md` để chọn thứ tự task group phù hợp loại dự án.

**Đầu vào:** `requirements.md` đã approved + `design.md` đã approved.

**Tiêu chuẩn chất lượng:** Điều kiện tiên quyết rõ ràng; leaf task đủ nhỏ; câu lệnh xác minh khi repo có lệnh chuẩn. Mỗi task truy vết về requirement hoặc section design tương ứng.

---

## Phase B — Triển khai (từ `tasks.md`)

Dùng phase này khi mục tiêu là **thực hiện** checklist, không phải soạn spec.

### 1. Xác định ngữ cảnh

1. Xác định workspace root.
2. Đọc **tất cả** `{steering_dir}/*.md` **trước** khi viết code. Steering là nguồn quyền uy cho stack, layout, và quy ước.
3. Mở `{detail_dir}/`; xác định `{spec}` / `{detail}` theo `shared/config.md` nếu thiếu.
4. Nếu spec yêu cầu phá steering, hoặc steering/spec mâu thuẫn, dừng lại và hỏi trước khi sửa code.

### 2. Đọc spec (theo thứ tự)

1. `requirements.md` — ý định, tiêu chí, bảng chú giải.
2. `design.md` — kiến trúc, hợp đồng, truy vết.
3. `tasks.md` — **nguồn sự thật** cho thứ tự và checkbox.

### 3. Thực thi

> **Trước khi viết code:** đọc `references/code-criteria.md` và code theo các tiêu chí đó ngay từ đầu (conventions, đúng phạm vi spec, không hardcode, logging/security theo design) — không code tự do rồi mới sửa ở bước 4.

- Làm theo `tasks.md` từ trên xuống; chỉ sắp xếp lại khi phụ thuộc bắt buộc — nêu lý do.
- Thay đổi tối thiểu, đúng phạm vi; tuân theo `_Requirements:_` / `_Design:_` trên task khi có.
- Đánh dấu `- [x]` khi mỗi leaf task hoàn thành.
- Tại checkpoint, chạy xác minh (từ nội dung task hoặc steering). Dừng và hỏi khi task yêu cầu hoặc requirements không rõ.
- Khi task bị block hoặc spec lệch thực tế lúc triển khai, xem `references/troubleshooting.md`.

### 4. Quality Gate (final check)

> Code đã bám `code-criteria.md` từ bước 3; đây là lượt rà cuối để bắt sai sót trôi qua giữa chừng, chạy trước khi báo hoàn thành cho người dùng.

1. Rà nhanh code vừa triển khai theo `references/code-criteria.md`. Tiêu chí không áp dụng thì ghi chú ngắn và bỏ qua.
2. Tiêu chí nào không pass: sửa code, verify lại tiêu chí đó — không cần chạy lại toàn bộ danh sách.

### 5. Kết thúc

- Sau các chỉnh sửa thực chất, chạy lint/test thông thường theo steering; sửa lỗi từ thay đổi này.
- Không mở rộng phạm vi ngoài spec trừ khi người dùng yêu cầu.

---

## Sau khi hoàn thành workflow — Đề xuất review

Khi toàn bộ Phase A và Phase B đã xong (code đã triển khai):

**Nếu skill `aidlc:review` có sẵn trong project** → đề xuất người dùng thực hiện review bằng skill này. Lưu ý quan trọng: nên **mở session mới** để tránh thiên kiến — cùng một session vừa code vừa review sẽ khó phát hiện lỗi khách quan.
