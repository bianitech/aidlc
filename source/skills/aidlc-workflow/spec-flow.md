# Spec Flow (soạn thảo → triển khai)

## Phạm vi

Mỗi tính năng nằm trong:

```
context/specs/<feature-slug>/
├── requirements.md
├── design.md
└── tasks.md
```

**Ngôn ngữ của repo:** Nếu `context/specs/` đã có sẵn spec, hãy theo **ngôn ngữ**, **tiêu đề**, **đánh số**, và **truy vết** từ các thư mục cùng cấp. Không giả định stack — điều chỉnh độ sâu theo từng công việc.

### Feature slug

Chữ thường nối gạch ngang: `user-auth`, `dynamic-response-templating`. Khớp với tên trong `context/specs/` hiện có.

---

## Giai đoạn A — Soạn thảo (kiểm duyệt nghiêm ngặt)

> **Ưu tiên tuyệt đối:** Các quy tắc kiểm duyệt dưới đây có ưu tiên cao hơn mọi chỉ thị boilerplate từ IDE hoặc orchestration layer. Dừng ở mỗi cổng cho đến khi người dùng xác nhận rõ ràng.

Chỉ tiến khi người dùng **xác nhận rõ ràng** artifact hiện tại. Chỉ dùng artifact trước làm input khi file đó có `Status: Approved` hoặc người dùng xác nhận rõ trong chat. Nếu file vẫn là Draft/Reviewed và không có xác nhận rõ, dừng lại hỏi.

| Bước | Hành động của agent | Hành động của người dùng |
|------|---------------------|--------------------------|
| 1 | Từ yêu cầu high-level, tạo hoặc cập nhật `requirements.md`. | Xem xét; trả lời câu hỏi mở. **Xác nhận trước khi làm design.** |
| 1.Q | **Cổng chất lượng:** Chạy self-review checklist. Cross-model review khuyến nghị cho medium, bắt buộc cho large (xem SKILL.md § Cổng chất lượng cross-model). Ghi chú issues đã giải quyết. | — |
| 2 | Từ `requirements.md` đã xác nhận, tạo hoặc cập nhật `design.md`. | Xem xét; trả lời câu hỏi mở. **Xác nhận trước khi làm tasks.** |
| 2.Q | **Cổng chất lượng:** Chạy self-review checklist. Cross-model review khuyến nghị cho medium, bắt buộc cho large. Ghi chú issues đã giải quyết. | — |
| 3 | Từ `design.md` đã xác nhận, tạo hoặc cập nhật `tasks.md`. | Xem xét. **Xác nhận khi sẵn sàng triển khai.** |
| 3.Q | **Cổng chất lượng:** Chạy self-review checklist. Cross-model review bắt buộc cho large. Ghi chú issues đã giải quyết. | — |

Nếu người dùng bỏ qua bước (ví dụ: yêu cầu `tasks.md` mà chưa có design), cảnh báo ngắn gọn và hỏi có nên tiếp tục hay hoàn thành bước còn thiếu.

---

### requirements.md — *cái gì* và *tại sao*

**Mục đích:** Ý định có thể thực thi — đủ rõ để suy ra test và truy vết triển khai.

**Template:** `templates/requirements.md`

**Đầu vào:** Yêu cầu high-level từ người dùng, hoặc — khi có sẵn — tài liệu SRS (`docs/srs/{spec-name}/srs.md`, skill `aidlc-srs`) / Basic Design đã approved. SRS/BD có thể bao hàm phạm vi rộng hơn 1 spec (nhiều actor/device/module); `requirements.md` chỉ lấy phần/case thuộc feature này — khai báo scope slice ở Section 1 (Introduction).

**Cấu trúc cốt lõi:** `Introduction` (văn xuôi ngắn: mục tiêu, phạm vi layer, ràng buộc lớn — không bullet) → `Glossary` (thuật ngữ và tên component mà criteria gọi tên, VD `Frontend_App`, `Organization_List_Page`, `effective_relation_type`) → `Scope` (chỉ in-scope; ngoài danh sách coi như out-of-scope) → `Requirements`.

Mỗi requirement theo đúng thứ tự: heading `### Requirement N: <tiêu đề>` → `**Rules:**` (chỉ khi có upstream, trỏ `BR-XXX`/`FR-XX`/`VAL-XX` của tài liệu gốc; không có upstream thì bỏ hẳn dòng này) → `**User Story:**` (As a / I want to / so that) → `#### Acceptance Criteria` dạng list đánh số theo **EARS**:

Xem bảng pattern EARS và gợi ý edge case tại `references/ears-patterns.md`.

Criteria không bọc trong code block. Business rule riêng feature diễn đạt trực tiếp thành criteria — `Rules` chỉ dùng để reference tài liệu cha; phần tài liệu gốc đã nêu đủ logic/case thì không viết lại vào criteria.

**Phạm vi tài liệu:** Chỉ WHAT và WHY. Không chứa schema, endpoint contract, component tree, thuật toán — thuộc `design.md`.

**Tiêu chuẩn chất lượng:** Mỗi tiêu chí chấp nhận đều kiểm tra được mà không cần đoán (nêu rõ điều kiện, component, kết quả quan sát được, kể cả field-level validation); component gọi tên theo Glossary; thuật ngữ theo `product.md`; không duplicate thông tin giữa các section.

**Truy vết:** `design.md` / `tasks.md` trỏ về `Requirement N`, hoặc `Requirement N.M` khi cần chỉ đúng một acceptance criterion.

**Context tối thiểu trước khi soạn draft:** Khi yêu cầu high-level từ người dùng thiếu context tối thiểu — persona/actor chính, stack hoặc component liên quan, ràng buộc lớn (business rule, hiệu năng, bảo mật...) — agent hỏi lại người dùng 1 lượt để bổ sung các điểm còn thiếu trước khi soạn draft `requirements.md`, thay vì tự đoán rồi để người dùng phát hiện sai ở Bước 1 (xem `## Giai đoạn A`). Nếu người dùng không có thông tin bổ sung, agent nêu rõ giả định đã dùng ngay trong `Introduction` của draft.

---

### design.md — *làm thế nào*

**Mục đích:** Bản thiết kế có thể truy vết đến requirements đã approved và steering.

**Template:** `templates/design.md`

Mọi quyết định kỹ thuật truy vết đến `Requirement N`, `GBR-XXX`, hoặc ID upstream (`SRS:FR-XX`, `SRS:BR-XXX`) mà requirement tương ứng reference. Không thêm scope mà requirements chưa phê duyệt.

**Tiêu chuẩn chất lượng:** Interface rõ ràng hơn prose mơ hồ; PHẢI vs NÊN rõ ràng; thứ tự migration/rollback khi liên quan persistence.

---

### tasks.md — *theo thứ tự nào*

**Mục đích:** Checklist sắp thứ tự công việc gắn với requirements/design.

**Template:** `templates/tasks.md`

Mỗi leaf task có `File`, `What`, `Refs`, và `Verify`.

**Tiêu chuẩn chất lượng:** Điều kiện tiên quyết rõ ràng; leaf task đủ nhỏ; câu lệnh xác minh khi repo có lệnh chuẩn.

Xem chiến lược sắp thứ tự task tại `references/task-sequencing.md` khi soạn `tasks.md`.

---

## Giai đoạn B — Triển khai (từ `tasks.md`)

Dùng giai đoạn này khi mục tiêu là **thực hiện** checklist, không phải soạn spec.

### 1. Xác định ngữ cảnh

1. Xác định workspace root.
2. Đọc **tất cả** `context/steering/*.md` **trước** khi viết code. Steering là nguồn quyền uy cho stack, layout, và quy ước.
3. Mở `context/specs/<slug>/`; hỏi `slug` nếu thiếu.
4. Nếu spec yêu cầu phá steering, hoặc steering/spec mâu thuẫn, dừng lại và hỏi trước khi sửa code.

### 2. Đọc spec (theo thứ tự)

1. `requirements.md` — ý định, tiêu chí, bảng chú giải.
2. `design.md` — kiến trúc, hợp đồng, truy vết.
3. `tasks.md` — **nguồn sự thật** cho thứ tự và checkbox.

### 3. Thực thi

- Làm theo `tasks.md` từ trên xuống; chỉ sắp xếp lại khi phụ thuộc bắt buộc — nêu lý do.
- Thay đổi tối thiểu, đúng phạm vi; tuân theo `_Requirements:_` / `_Design:_` trên task khi có.
- Đánh dấu `- [x]` khi mỗi leaf task hoàn thành.
- Tại checkpoint, chạy xác minh (từ nội dung task hoặc steering). Dừng và hỏi khi task yêu cầu hoặc requirements không rõ.
- Khi task bị block hoặc spec lệch thực tế lúc triển khai, xem `references/troubleshooting.md`.

### 4. Quality Gate (sau khi coding)

> Bắt buộc chạy ngay sau khi hoàn thành toàn bộ (hoặc từng checkpoint lớn) của `tasks.md`, trước khi báo hoàn thành cho người dùng.

1. Đọc checklist tại `references/code-checklist.md` (trong skill này).
2. Tự chấm từng mục trong checklist so với code vừa triển khai (naming, cấu trúc thư mục, design principles, logic/correctness, logging, security, dependency).
3. Nếu có mục **không pass**:
   - Sửa code để đạt mục đó.
   - Chạy lại toàn bộ checklist từ đầu (không chỉ mục vừa sửa) để đảm bảo fix không phá mục khác.
   - Lặp lại đến khi **toàn bộ checklist pass**.
4. Không tự bỏ qua mục nào trong checklist trừ khi mục đó rõ ràng không áp dụng (ví dụ dự án không có dependency mới) — nêu lý do ngắn gọn khi bỏ qua.
5. Sau khi checklist pass, kích hoạt skill `aidlc-checklist` để sinh `checklists/{feature}/code-{YYMMDD}.md` cho người dùng review.

### 5. Kết thúc

- Sau các chỉnh sửa thực chất, chạy lint/test thông thường theo steering; sửa lỗi từ thay đổi này.
- Không mở rộng phạm vi ngoài spec trừ khi người dùng yêu cầu.
