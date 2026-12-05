# Checklist chất lượng — Spec Flow

## 1. Self-review chung (mọi phase)

- Nội dung có tôn trọng Boundary Contract không?
- Tất cả ID có ổn định và truy vết được không?
- Có giả định không được hỗ trợ (nội dung không có bằng chứng từ brief/steering/code) không?
- Ngôn ngữ có nhất quán với glossary `product.md` không?
- Có placeholder trống hoặc template artifact còn sót không?

## 2. Exit criteria — requirements.md

- [ ] Mỗi acceptance criterion viết theo đúng 1 pattern EARS trong `references/ears-patterns.md`, không bọc code block. Từ khóa đúng ngôn ngữ tài liệu, viết HOA (hoặc in đậm nếu ngôn ngữ không có chữ hoa), khớp bộ từ khóa trong perspective (`references/ears-patterns.md` § 2).
- [ ] Component gọi tên đúng Glossary (Section 2 `requirements.md` hoặc `product.md` Section 3).
- [ ] Không có requirement mâu thuẫn nhau (rà tay qua toàn bộ Section 4).
- [ ] Có tài liệu base-on hoàn thiện: chỉ có requirement chưa có trong base-on hoặc khác base-on, mỗi cái có dòng `Base-on` (`Bổ sung` / `Khác {ID}`) trỏ đúng ID; phần base-on giữ nguyên chỉ liệt kê ID ở scope slice.
- [ ] `requirements.md` không chứa schema/endpoint contract/component tree (thuộc `design.md`).

## 3. Exit criteria — design.md

- [ ] Mọi quyết định kỹ thuật trace được về `Requirement N` / `GBR-XXX` / ID base-on.
- [ ] Không có scope vượt quá `requirements.md` đã approved.
- [ ] Error Handling (Section 6) là nguồn duy nhất cho Error Code — Section 3/4 chỉ reference.
- [ ] Quyết định quan trọng dùng đúng format Bối cảnh/Phương án/Quyết định/Lý do (xem `templates/design.md` Section 1).

## 4. Exit criteria — tasks.md

- [ ] Mỗi task group có Checkpoint; mỗi subtask có Verify — không lặp nội dung giữa 2 tầng.
- [ ] Final Verification Checklist copy đủ acceptance criteria từ `requirements.md`, không tự diễn giải lại; ID base-on trong scope slice mỗi ID một dòng, không chép criteria từ base-on.
- [ ] Task được sắp theo đúng dependency (xem `references/task-sequencing.md`).
- [ ] Không có task ngoài phạm vi `design.md` đã approved.

## 5. Soạn thảo Spec — checklist thao tác

- [ ] Requirements đánh số `Requirement N` và kiểm tra được; mỗi requirement theo đúng thứ tự User Story → Base-on (nếu có) → Acceptance Criteria. Criteria viết theo EARS dạng list đánh số (không bọc code block), component gọi tên theo Glossary. `GBR-XXX` chỉ reference global rules.
- [ ] Có tài liệu base-on hoàn thiện: `requirements.md` chỉ chứa requirement `Bổ sung` / `Khác {ID}`; phần base-on giữ nguyên chỉ có ID ở scope slice, không bị viết lại. Không có base-on thì bỏ hẳn block base-on và dòng `Base-on`.
- [ ] Design truy vết đến requirements/GBR; tasks sắp thứ tự và truy vết.
- [ ] Độ sâu phù hợp complexity; không sinh section/task không có bằng chứng.
- [ ] Không còn placeholder/comment template; output cuối không chứa `[path/to/file]`, `[Điền ...]`, `[Tên ...]`, `[command]`, hoặc `<!-- ... -->`.
- [ ] Cổng chất lượng cross-model đã áp dụng (nếu complexity yêu cầu).
- [ ] Người dùng xác nhận trước mỗi artifact tiếp theo.

## 6. Triển khai Spec — checklist thao tác

- [ ] Đã đọc và tuân theo steering.
- [ ] Đã tham khảo requirements và design; `tasks.md` điều phối thứ tự.
- [ ] Checkbox được cập nhật; xác minh tại checkpoint/cuối đã chạy.
- [ ] **Quality Gate:** Đã tự check code theo `references/code-criteria.md`; mọi mục pass trước khi báo hoàn thành.
