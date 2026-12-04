# Architecture Review Guide

> Gợi ý **focus point** cho người review: tech lead trên merge request, hoặc dev khi dự án không dùng MR. Đây là góc nhìn **chiến lược và hệ thống** — bổ sung điều dễ bỏ sót khi chỉ nhìn trong phạm vi task, không phải xác nhận lại những gì đã làm ở phần Domain Review.
>
> Người review tick `[x]` và ghi **Action** cho từng mục trong report; feedback cần dev sửa thì comment trên MR (nếu có).

---

## 0. Gate — Kiểm trước khi review code

_Bắt buộc. Nếu chưa đủ, hoàn thiện trước — không review tiếp._

- Thay đổi đã bao gồm đầy đủ deliverable theo quy định team (changelog, migration script, config update, tài liệu liên quan…).
- Dev đã hoàn thành phần Domain Review và CI pass.
- Các bên liên quan đã được thông báo và xác nhận (tham chiếu DEV-A04).

---

## Cách AI sinh gợi ý

AI đọc diff của PR này và chọn **2–4 câu hỏi cụ thể** từ danh sách lenses bên dưới, ưu tiên theo rủi ro thực tế của thay đổi. Không liệt kê đều tất cả nhóm — chỉ nhóm nào thực sự xuất hiện trong diff mới sinh câu hỏi.

**Câu hỏi phải cụ thể và có thể trả lời ngay khi nhìn vào code** — tránh câu hỏi chung chung như "security đã ổn chưa?" mà không chỉ rõ chỗ nào.

**Không lặp lại những gì đã xác nhận ở phần Domain Review.** Nếu phần đó đã xong, người review không cần kiểm lại: test pass (DEV-A01), nghiệp vụ đúng (DEV-A02/A03), thông báo các bên (DEV-A04), DB safety (DEV-B), đặt tên (DEV-C).

---

## Strategic Lenses

### Architecture & Technical Direction

Áp dụng khi diff thay đổi layer/module boundary, introduce pattern mới, hoặc có quyết định thiết kế quan trọng.

- Code có đi đúng boundary/layer đã định trong steering, không vi phạm dependency direction không?
- Pattern được chọn có nhất quán với codebase ở nơi khác, hay tạo ra sự phân kỳ?
- Có technical debt nào được tạo ra mà không có plan tường minh?

### Scalability & Performance

Áp dụng khi diff có query mới, data processing, hoặc I/O-heavy code.

- Query hoặc computation này có scale được khi data volume và traffic tăng đáng kể không?
- Có bottleneck tiềm ẩn nào chỉ xuất hiện khi hệ thống chịu tải thật?
- Caching strategy (nếu có) có tránh được stale data không?

### Security (Independent Review)

Áp dụng khi diff có endpoint mới, auth logic, hoặc xử lý data nhạy cảm.

- Auth/authorization có đúng level — không over-permissive, không under-restrictive?
- API có trả về thông tin nhạy cảm không cần thiết cho client?
- OWASP Top 10 đã được xem xét cho endpoint/flow này chưa?

### API & Contract Stability

Áp dụng khi diff thay đổi interface public, endpoint, hoặc event/message schema.

- Thay đổi có break client nào — internal hay external?
- Nếu breaking: migration path và communication plan đã rõ chưa?

### Cross-team & Cross-service

Áp dụng khi diff chạm vào shared library, code downstream, hoặc API của service khác.

- Team hoặc service nào khác bị ảnh hưởng mà có thể chưa được thông báo?
- Cần phối hợp deploy theo thứ tự hay dùng feature flag không?

### Observability & Production Readiness

Áp dụng khi diff thêm feature mới hoặc thay đổi luồng xử lý quan trọng.

- Có đủ log/metric để phát hiện và điều tra sự cố khi feature này chạy thật?
- Fallback khi dependency fail đã được xử lý?
- Có cần rollback plan cho deployment này?

### Maintainability & Knowledge Transfer

Áp dụng khi diff introduce abstraction mới, pattern mới, hoặc logic phức tạp không hiển nhiên.

- Pattern mới có được document để team có thể follow nhất quán?
- Member mới có thể hiểu và maintain flow này trong thời gian hợp lý không?
