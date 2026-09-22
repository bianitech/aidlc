# Tiêu chí AI Review (Step 1)

> AI sử dụng danh sách này ở Step 1 để tự review code đã triển khai. Nếu dự án
> có `context/steering/`, ưu tiên quy ước trong steering hơn best practice mặc định.
>
> Các tiêu chí được ký hiệu `[NHÓM-NN]` để traceable trong report. Một số tiêu
> chí có nhãn `(áp dụng nếu phù hợp)` — đánh N/A kèm lý do nếu không áp dụng.

---

## Nhóm 1 — Coding Conventions & Cấu trúc (CONV)

**Lý do nhóm này quan trọng:** AI đôi khi tạo file ở sai thư mục, dùng naming
không nhất quán, viết code không đúng code style của tech stack, hoặc để lại
placeholder chưa xóa — những lỗi nhỏ nhưng gây noise lớn khi review.

- **[CONV-01]** Naming convention (biến, hàm, class, file) tuân thủ đúng quy ước đã định trong steering hoặc convention của tech stack.
- **[CONV-02]** Code style và formatting (indentation, line length, dấu cách, newline, trailing whitespace) tuân thủ theo thứ tự ưu tiên: steering → linter/formatter config trong repo → convention đang dùng phổ biến trong code hiện tại → tiêu chuẩn mặc định của ngôn ngữ (PSR-12 cho PHP, PEP 8 cho Python, Google Style cho Java/Go, StandardJS cho JS…).
- **[CONV-03]** File mới được tạo đúng thư mục theo kiến trúc đã có; không tự tạo layer/thư mục mới ngoài thiết kế.
- **[CONV-04]** Import path/module path nhất quán với cấu trúc thư mục thực tế.
- **[CONV-05]** Comment và docstring (nếu có) theo đúng style quy ước dự án (ví dụ: JSDoc, docstring Python, Godoc).
- **[CONV-06]** Không có dead code, `TODO`, `FIXME`, `pass`, hay placeholder chưa được thay thế.

---

## Nhóm 2 — Đúng Phạm Vi Spec (SCOPE)

**Lý do nhóm này quan trọng:** AI có xu hướng "thêm thắt" tính năng ngoài yêu
cầu hoặc sửa file không thuộc scope, gây side-effect khó kiểm soát.

**Điều kiện áp dụng:** Nhóm này chỉ áp dụng khi có ít nhất một nguồn requirements xác định được (theo thứ tự ưu tiên: `tasks.md` → `requirements.md` → PR description → yêu cầu của người dùng trong session). **Nếu không có nguồn nào → đánh toàn bộ nhóm là N/A, ghi lý do "Không có requirements".**

- **[SCOPE-01]** Logic code khớp chính xác với requirements — không thiếu feature, không thêm feature ngoài spec.
- **[SCOPE-02]** Không có file nào bị sửa ngoài phạm vi đã thống nhất.

---

## Nhóm 3 — Clean Code (CLEAN)

**Lý do nhóm này quan trọng:** AI có xu hướng viết code dài, lặp, hoặc thêm
abstraction không cần thiết — đặc biệt khi prompt không ràng buộc rõ phạm vi.

- **[CLEAN-01]** **SRP** (Single Responsibility): mỗi hàm/class làm một việc rõ ràng, không phình trách nhiệm.
- **[CLEAN-02]** **DRY** (Don't Repeat Yourself): không copy-paste logic; phần lặp lại được extract thành hàm/module dùng chung.
- **[CLEAN-03]** **KISS/YAGNI**: chọn giải pháp đơn giản nhất đủ dùng; không thêm abstraction/tham số/nhánh cho tình huống chưa ai yêu cầu.

---

## Nhóm 4 — Correctness (CORR)

**Lý do nhóm này quan trọng:** AI thường viết happy path tốt nhưng hay bỏ sót
error path, edge case, và không xử lý idempotency cho các operation có thể retry.

- **[CORR-01]** Happy path chạy đúng end-to-end theo design.
- **[CORR-02]** Error path trả response đúng format và convention đã định (status code, error message structure).
- **[CORR-03]** Edge case được xử lý: null/empty input, boundary values.
- **[CORR-04]** Concurrent access được xử lý đúng (áp dụng nếu có shared state, race condition, hay lock). _(áp dụng nếu phù hợp)_
- **[CORR-05]** Không hardcode giá trị cấu hình; lấy từ config / env / constants.
- **[CORR-06]** Side-effect an toàn khi retry — idempotency được đảm bảo nếu operation có thể được gọi lại (HTTP retry, queue re-delivery, scheduled job). _(áp dụng nếu phù hợp)_

---

## Nhóm 5 — Logging & Observability (LOG)

**Lý do nhóm này quan trọng:** AI hay quên log hoặc log quá nhiều. Thiếu log
ở điểm quan trọng khiến debug production rất khó; log sensitive data là rủi ro
bảo mật.

- **[LOG-01]** Có log đủ để debug khi xảy ra lỗi production (log input, output, error detail tại các điểm quan trọng).
- **[LOG-02]** Log level phù hợp (info / warn / error) — không verbose quá mức, không thiếu.
- **[LOG-03]** Không log thông tin nhạy cảm (password, token, session, PII).

---

## Nhóm 6 — Security (SEC)

**Lý do nhóm này quan trọng:** AI đôi khi để credential trong code, bỏ qua
validation input, hoặc không filter output — những lỗi bảo mật cơ bản nhưng
nghiêm trọng.

- **[SEC-01]** Không lộ credential, secret, hoặc thông tin nhạy cảm trong code (kể cả trong comment hay string literal).
- **[SEC-02]** Input từ bên ngoài được validate đúng layer theo design (không validate sai tầng, không bỏ qua).
- **[SEC-03]** Không có lỗ hổng phổ biến: SQL injection, path traversal, XSS, mass assignment, insecure deserialization.

---

## Nhóm 7 — Dependency & Integration (DEP)

**Lý do nhóm này quan trọng:** AI hay dùng wildcard version hoặc tích hợp không
đúng interface đã định, gây vỡ contract sau khi dependency update.

- **[DEP-01]** Version của dependency mới được pin cụ thể (không dùng `*`, `latest` — trừ khi đó là convention dự án đã định trong steering).
- **[DEP-02]** Code tích hợp đúng với interface/contract của các module khác trong dự án.
- **[DEP-03]** Không break backward compatibility của shared API/interface trừ khi design đã định rõ migration path.
