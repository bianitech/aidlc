# Câu hỏi soi code — Code Review

> Dùng ở bước "Soi code" của Code Review. Đây là câu hỏi gợi ý, không phải checklist để chấm đủ: chỉ ghi finding cho điều tìm thấy và đã kiểm chứng. Steering (`{steering_dir}/`) có quy ước riêng → ưu tiên steering hơn best practice mặc định.
>
> Mỗi góc nhìn có một dòng **AI hay sai ở đâu** — chỗ code do AI viết thường lệch, nên soi kỹ hơn.

---

## 1. Đúng spec và phạm vi

**AI hay sai ở đâu:** thêm tính năng ngoài yêu cầu, sửa file ngoài scope, hiểu đúng câu chữ nhưng sai ý định.

Chỉ áp dụng khi có nguồn requirement (`tasks.md` → `requirements.md` → PR description → yêu cầu của user trong session).

- Code làm đủ và chỉ làm những gì requirement yêu cầu? Có tính năng, tham số, nhánh nào không ai yêu cầu?
- Có file nào bị sửa ngoài phạm vi đã thống nhất?
- Chỗ spec mơ hồ, code chọn cách hiểu nào? Có hợp lý với ý định nghiệp vụ không, hay cần dev xác nhận?
- Có `design.md` / BD đã duyệt: code có lệch quyết định thiết kế (luồng, contract, data model) không? Lệch — kể cả khi đúng về kỹ thuật → ❌ Required: sửa code hoặc cập nhật tài liệu design.

## 2. Correctness

**AI hay sai ở đâu:** viết happy path tốt nhưng bỏ sót error path, edge case, và retry.

- Code có làm đúng điều test (hoặc spec) nói nó phải làm?
- Edge case: null/empty, giá trị biên, danh sách rỗng, giá trị trùng?
- Error path: lỗi từ DB/API/IO được xử lý thế nào? Response lỗi có đúng format và convention của dự án?
- Có shared state, race condition, off-by-one, trạng thái không nhất quán khi một bước giữa chừng thất bại?
- Operation có thể bị gọi lại (HTTP retry, queue re-delivery, scheduled job) — gọi lại có an toàn (idempotent)?
- Có hardcode giá trị cấu hình (URL, timeout, limit, key) thay vì lấy từ config/env/constants?

## 3. Readability và đơn giản

**AI hay sai ở đâu:** code dài, lặp, thêm abstraction không cần thiết; đặt tên đúng kỹ thuật nhưng lệch thuật ngữ dự án.

- Tên biến/hàm/class/file theo convention của steering và dùng đúng thuật ngữ dự án đang dùng nhất quán?
- Có làm được với ít code hơn? Abstraction có đáng với độ phức tạp nó thêm vào (chưa tới use case thứ ba thì chưa cần tổng quát hoá)?
- Có copy-paste logic đã có ở chỗ khác, hoặc viết lại helper đã có sẵn?
- Có tự viết điều mà thư viện chuẩn hoặc nền tảng đã làm được?
- Có hàm làm nhiều việc không liên quan, khó đọc hoặc khó test? Tách theo việc, không tách theo số dòng.
- Có nhánh điều kiện mới gắn vào một flow không liên quan?
- Có dead code, `TODO`, `FIXME`, placeholder chưa thay?
- Format/style là việc của linter — chỉ ghi ⚠️ Nit khi repo không có linter/formatter và code lệch rõ với code xung quanh.

## 4. Kiến trúc và tích hợp

**AI hay sai ở đâu:** tạo file sai thư mục, tự thêm layer, tích hợp lệch interface đã định.

- File mới nằm đúng thư mục theo kiến trúc (`structure.md`)? Có tự tạo layer/thư mục ngoài thiết kế?
- Import/dependency đi đúng chiều, không vòng?
- Code gọi module khác có đúng interface/contract đã định?
- Có phá backward compatibility của API/interface dùng chung mà design không có migration path?
- Logic riêng của feature có bị đặt vào module dùng chung?
- Refactor có thật sự giảm độ phức tạp, hay chỉ dời nó sang chỗ khác?

## 5. Security

**AI hay sai ở đâu:** để credential trong code, bỏ qua validation, log dữ liệu nhạy cảm.

- Có credential, secret, token trong code, comment, string literal, hoặc log?
- Input từ bên ngoài được validate ở đúng layer theo design?
- Có SQL injection, path traversal, XSS, mass assignment, insecure deserialization?
- Kiểm tra quyền (authentication/authorization) có ở mọi chỗ cần?
- Log có chứa password, token, session, PII?

## 6. Performance

**AI hay sai ở đâu:** query trong vòng lặp, lấy dữ liệu không giới hạn; code đúng khi một user chạy nhưng sai khi nhiều user/process chạy cùng lúc.

Đánh giá theo dòng **Tải giả định**: chậm hoặc hỏng ở mức tải đó → ❌ Required; chỉ có vấn đề ở mức tải cao hơn → ⚠️ Consider hoặc bỏ.

- Có N+1 query, query trong vòng lặp?
- Có đọc để kiểm tra rồi mới ghi (check-then-write) mà không có lock/transaction/unique constraint — hai request cùng lúc đều qua bước kiểm tra?
- Có việc mà mọi process/replica cùng làm lặp lại (VD: cron chạy trên mọi instance)?
- Có state giữ riêng trong từng process (cache, counter, rate limit trong RAM) nhưng cần dùng chung giữa các instance, hoặc bộ nhớ/list chỉ tăng không giới hạn?
- Có lấy dữ liệu không giới hạn, list endpoint thiếu pagination?
- Có thao tác đồng bộ nặng trong request path đáng lẽ nên async?
- Có tạo object lớn hoặc tính toán lặp lại trong hot path?

## 7. Logging và vận hành

**AI hay sai ở đâu:** quên log ở điểm quan trọng, hoặc log quá nhiều.

- Khi lỗi xảy ra trên production, log có đủ để debug (input, output, error detail ở điểm quan trọng)?
- Log level phù hợp (info / warn / error)?

## 8. Dependency

**AI hay sai ở đâu:** thêm thư viện khi stack hiện có đã làm được, dùng wildcard version.

- Dependency mới có thật sự cần, hay stack hiện có đã làm được?
- Version được pin cụ thể (không `*`, `latest` — trừ khi steering cho phép)?
