# Spec Flow (soạn thảo → triển khai)

> **Paths:** `{steering_dir}`, `{spec_dir}`, `{detail_dir}` — xem `shared/conventions.md` § Cấu trúc thư mục spec.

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
- `{detail}`: `{project}` hoặc `{project}_{subspec}` (`web-admin`, `android-app`, `api_comment`).
- Cách xác định: `shared/conventions.md` § Xác định `{spec}` / § Xác định `{detail}`.
- Spec thay đổi code của nhiều project: một bộ 3 ở detail của project chính, file trỏ ở project khác — `shared/conventions.md` § Tài liệu xuyên project. Danh sách project bị đụng chốt ở `design.md` (field `pointers`, tạo file trỏ trong cùng bước); `tasks.md` gắn nhãn `[{project}]` cho từng subtask.

---

## Phase A — Soạn thảo (kiểm duyệt nghiêm ngặt)

> Mỗi bước dưới đây dừng ở gate theo SKILL.md § Nguyên tắc gating.

| Bước | Hành động của agent | Hành động của người dùng |
|------|---------------------|--------------------------|
| 1 | Từ yêu cầu high-level, tạo hoặc cập nhật `requirements.md`. | Xem xét; trả lời câu hỏi mở. **Xác nhận trước khi làm design.** |
| 2 | Từ `requirements.md` đã xác nhận, tạo hoặc cập nhật `design.md`. | Xem xét; trả lời câu hỏi mở. **Xác nhận trước khi làm tasks.** |
| 3 | Từ `design.md` đã xác nhận, tạo hoặc cập nhật `tasks.md`. | Xem xét. **Xác nhận khi sẵn sàng triển khai.** |

> **Cổng chất lượng (sau mỗi bước):** Chạy self-review theo `references/cross-model-review.md`, truyền `references/spec-quality-checklist.md` làm checklist. Bắt buộc với large complexity; khuyến nghị với medium cho `requirements.md` và `design.md`. Ghi chú issues đã giải quyết trước khi trình người dùng.

**Sau gate `tasks.md`:** hỏi người dùng có bắt đầu triển khai không. Đồng ý → Phase B trong cùng lượt. Chưa → § Thông báo kết quả.

---

### requirements.md — *cái gì* và *tại sao*

**Mục đích:** Ý định có thể thực thi — đủ rõ để suy ra test và truy vết triển khai.

**Perspective:** Ngay trước khi soạn, đọc `{perspective_dir}/spec/requirements.md` (nếu có) — áp dụng theo `shared/conventions.md` § Perspective.

**Góc nhìn và người đọc:** Viết ở góc nhìn BA của project, mô tả hành vi quan sát được. Người đọc chính: dev / AI thực hiện (phụ: QA) — dùng để biết chính xác phải làm gì và tiêu chí chấp nhận. Họ đã đọc steering, chưa biết yêu cầu của feature.

**Template:** `templates/requirements.md` — nguồn sự thật duy nhất cho cấu trúc section, thứ tự field, và hướng dẫn từng mục.

**Đầu vào:** Yêu cầu high-level từ người dùng, hoặc — khi có sẵn — **tài liệu base-on**: `{spec_dir}/SRS.md` / `{spec_dir}/BD.md` (skill `aidlc:spec`) đã approved, hoặc tài liệu requirement khác đã hoàn thiện (tiêu chí ở blockquote đầu `templates/requirements.md`). Không có base-on → soạn đầy đủ từ yêu cầu của user.

**Có base-on → `requirements.md` dạng delta:** chỉ ghi requirement chưa có trong base-on (`Bổ sung`) hoặc khác base-on (`Khác {ID}`). Phần base-on thuộc detail này giữ nguyên thì chỉ liệt kê ID ở scope slice (Section 1) — không viết lại. Base-on dùng chung cho mọi detail nên điểm `Khác` thường là riêng của project; điểm `Khác` có thể áp dụng cho cả spec → ghi Open Questions để dev báo team cập nhật base-on.

**Phạm vi tài liệu:** Chỉ WHAT và WHY. Không chứa schema, endpoint contract, component tree, thuật toán — những nội dung đó thuộc `design.md`.

**Tiêu chuẩn chất lượng:** Mỗi acceptance criterion kiểm tra được mà không cần đoán (nêu rõ điều kiện, component, kết quả quan sát được); kể cả field-level validation trừ khi đã đặc tả đủ ở base-on. Component gọi tên theo Glossary; thuật ngữ theo `product.md`; không duplicate thông tin giữa các section. User Story và acceptance criteria viết theo `references/requirements-criteria.md`.

**Truy vết:** `design.md` / `tasks.md` trỏ về `Requirement N`, `Requirement N.M` khi cần chỉ đúng một acceptance criterion, hoặc ID base-on trong scope slice.

---

### design.md — *làm thế nào*

**Mục đích:** Bản thiết kế có thể truy vết đến requirements đã approved và steering.

**Perspective:** Ngay trước khi soạn, đọc `{perspective_dir}/spec/design.md` (nếu có) — áp dụng theo `shared/conventions.md` § Perspective.

**Góc nhìn và người đọc:** Viết ở góc nhìn senior dev của project. Người đọc chính: dev / AI implement (phụ: tech lead review) — dùng để implement đúng thiết kế và duyệt hướng kỹ thuật. Họ đã đọc steering và `requirements.md`, biết codebase.

**Template:** `templates/design.md` — nguồn sự thật duy nhất cho cấu trúc section và hướng dẫn từng mục.

**Đầu vào:** `requirements.md` đã approved + phần base-on trong scope slice (nếu có) + steering files. Thứ tự đọc chi tiết xem blockquote đầu `templates/design.md`.

**Tiêu chuẩn chất lượng:** Áp dụng `references/design-criteria.md` khi soạn — mọi quyết định kỹ thuật truy vết đến requirement, interface contract tường minh, chiến lược lỗi/security/logging được định nghĩa rõ trước khi xuống code.

---

### tasks.md — *theo thứ tự nào*

**Mục đích:** Checklist sắp thứ tự công việc gắn với requirements/design.

**Perspective:** Ngay trước khi soạn, đọc `{perspective_dir}/spec/task.md` (nếu có) — áp dụng theo `shared/conventions.md` § Perspective.

**Góc nhìn và người đọc:** Viết ở góc nhìn tech lead giao việc. Người đọc chính: AI agent / dev thực thi — dùng để làm từng task theo thứ tự và biết khi nào xong. Họ không có context của phiên soạn; chỉ có steering, `requirements.md`, `design.md`.

**Template:** `templates/tasks.md` — nguồn sự thật duy nhất cho cấu trúc section và hướng dẫn từng mục. Xem `references/task-sequencing.md` để chọn thứ tự task group phù hợp loại dự án.

**Đầu vào:** `requirements.md` đã approved + `design.md` đã approved. Scale Small đã bỏ design (người dùng xác nhận) → chỉ cần `requirements.md` đã approved; ghi vào Meta của `tasks.md`: `Design: bỏ qua — người dùng xác nhận (Scale Small)`.

**Tiêu chuẩn chất lượng:** Điều kiện tiên quyết rõ ràng; leaf task đủ nhỏ; câu lệnh xác minh khi repo có lệnh chuẩn. Mỗi task truy vết về requirement hoặc section design tương ứng.

---

## Phase B — Triển khai (từ `tasks.md`)

Dùng phase này khi mục tiêu là **thực hiện** checklist, không phải soạn spec.

### B1. Xác định ngữ cảnh

1. Xác định workspace root.
2. Đọc steering theo `shared/conventions.md` § Đọc steering (`overview.md` + `product.md`, rồi các file Bản đồ steering chỉ tới khi khớp — viết code thì luôn đọc `tech.md` và `structure.md`) **trước** khi viết code. Steering là nguồn quyền uy cho stack, layout, và quy ước.
3. Mở `{detail_dir}/`; xác định `{spec}` / `{detail}` theo `shared/conventions.md` nếu thiếu.
4. Nếu spec yêu cầu phá steering, hoặc steering/spec mâu thuẫn, dừng lại và hỏi trước khi sửa code.

### B2. Đọc spec (theo thứ tự)

1. `requirements.md` — ý định, tiêu chí, bảng chú giải. Có base-on → đọc thêm phần base-on trong scope slice; requirement `Khác` thắng base-on.
2. `design.md` — kiến trúc, hợp đồng, truy vết.
3. `tasks.md` — **nguồn sự thật** cho thứ tự và checkbox.

### B3. Thực thi

> **Trước khi viết code:** đọc `references/code-criteria.md` và code theo các tiêu chí đó ngay từ đầu (conventions, đúng phạm vi spec, không hardcode, logging/security theo design) — không code tự do rồi mới sửa ở B4.

- Làm theo `tasks.md` từ trên xuống; chỉ sắp xếp lại khi phụ thuộc bắt buộc — nêu lý do.
- Thay đổi tối thiểu, đúng phạm vi; tuân theo `_Requirements:_` / `_Design:_` trên task khi có.
- Đánh dấu `- [x]` khi mỗi leaf task hoàn thành.
- Tại checkpoint, chạy xác minh (từ nội dung task hoặc steering). Dừng và hỏi khi task yêu cầu hoặc requirements không rõ.
- Khi task bị block hoặc spec lệch thực tế lúc triển khai, xem `references/troubleshooting.md`.

### B4. Quality Gate (final check)

> Code đã bám `code-criteria.md` từ B3; đây là lượt rà cuối để bắt sai sót trôi qua giữa chừng, chạy trước khi báo hoàn thành cho người dùng.

1. Rà nhanh code vừa triển khai theo `references/code-criteria.md`. Tiêu chí không áp dụng thì ghi chú ngắn và bỏ qua.
2. Tiêu chí nào không pass: sửa code, verify lại tiêu chí đó — không cần chạy lại toàn bộ danh sách.

### B5. Kết thúc

- Sau các chỉnh sửa thực chất, chạy lint/test thông thường theo steering; sửa lỗi từ thay đổi này.
- Không mở rộng phạm vi ngoài spec trừ khi người dùng yêu cầu.
- → § Thông báo kết quả.

---

## Mode Cập nhật — sửa spec đã có

Dùng khi `requirements.md` / `design.md` / `tasks.md` đã tồn tại và người dùng yêu cầu sửa, bổ sung, hoặc tài liệu base-on đã đổi. Sửa tại chỗ, không sinh lại cả file — `design.md`, `tasks.md` và test case trỏ vào số `Requirement N` hiện có, đánh số lại sẽ làm vỡ truy vết.

1. **Đọc bộ spec hiện tại** — cả ba file, `status` của từng file, các task đã `[x]` trong `tasks.md`.
2. **Xác định thay đổi** — tìm file sớm nhất bị chạm theo thứ tự `requirements.md` → `design.md` → `tasks.md`. Phân loại từng điểm: sửa item có sẵn · thêm mới · bỏ. Điểm chưa rõ → hỏi một lượt, hoặc ghi Open Questions.
3. **Sửa file sớm nhất bị chạm** — perspective và tiêu chuẩn chất lượng như Phase A của file đó.
   - Giữ nguyên số `Requirement N` / `N.M`, `GBR-XXX`; item mới đánh số nối tiếp; item bỏ giữ số, ghi `[REMOVED] — {lý do}`, không đánh số lại item phía sau.
   - Tăng `version` theo `references/output-conventions.md` §2; `status` về `draft`.
4. **Lan sang file phía sau** — phần nào của `design.md` / `tasks.md` trỏ tới item đã đổi → sửa phần đó, file đó cũng tăng version và về `draft`. Task đã `[x]` bị ảnh hưởng → bỏ tick, thêm ghi chú `Cần làm lại — {thay đổi}`. File phía sau không bị chạm → giữ nguyên. Thay đổi làm spec đụng thêm/bớt project → đồng bộ file trỏ (`shared/conventions.md` § Tài liệu xuyên project, bước 5).
5. **Gate** — trình lần lượt từng file đã sửa (chỉ nêu phần thay đổi), dừng ở gate như Phase A; chạy cổng chất lượng Phase A cho phần đã sửa.
6. **Đang ở Phase B** (code dở dang) mà người dùng đổi yêu cầu → dừng code, chạy mode này, qua gate, rồi tiếp Phase B từ task chưa tick đầu tiên.

Kết thúc bằng § Thông báo kết quả.

---

## Thông báo kết quả

Thông báo ngắn, một lần cuối lượt chạy — sau gate cuối của lượt (Phase A, Mode Cập nhật) hoặc sau Phase B — B5:

1. File đã tạo/sửa kèm `status`; file trỏ đã tạo/sửa/xoá (nếu có). Mode Cập nhật: version mới, file phía sau đã chuyển về `draft`, task bị bỏ tick.
2. Phase B: task đã xong / còn lại, kết quả lint/test, điểm lệch khỏi spec (nếu có).
3. Open Questions còn mở.
4. Gợi ý bước tiếp, chỉ nêu bước chưa làm:
   - Xong Phase A → triển khai (Phase B).
   - Xong Phase B → review bằng `aidlc:review` (nếu có trong project) ở **phiên mới** — cùng một session vừa code vừa review khó phát hiện lỗi khách quan; sinh hoặc cập nhật test case bằng `aidlc:testcase`.
