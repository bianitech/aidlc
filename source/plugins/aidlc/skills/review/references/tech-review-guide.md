# Tech Review Guide — Tech Lead

> Gợi ý **focus point** cho tech lead khi review merge request. Đây là góc nhìn **chiến lược và hệ thống** — bổ sung điều dev không thể tự thấy được, không phải xác nhận lại những gì dev đã làm.
>
> Feedback nên được comment trực tiếp trên MR, không tick vào file report.

---

## 0. Gate — Kiểm trước khi review code

_Bắt buộc. Nếu chưa đủ, trả lại dev hoàn thiện — không review tiếp._

- MR đã bao gồm đầy đủ deliverable theo quy định team (changelog, migration script, config update, tài liệu liên quan…).
- Dev đã hoàn thành phần Dev Self-Review và CI pass.
- Các bên liên quan đã được thông báo và xác nhận (tham chiếu DEV-A04).

---

## Cách AI sinh gợi ý

AI đọc diff của PR này và chọn **2–4 câu hỏi cụ thể** từ danh sách lenses bên dưới, ưu tiên theo rủi ro thực tế của thay đổi. Không liệt kê đều tất cả nhóm — chỉ nhóm nào thực sự xuất hiện trong diff mới sinh câu hỏi.

**Câu hỏi phải cụ thể và có thể trả lời ngay khi nhìn vào code** — tránh câu hỏi chung chung như "security đã ổn chưa?" mà không chỉ rõ chỗ nào.

**Không lặp lại những gì dev đã xác nhận ở phần Dev Self-Review.** Nếu phần đó đã xong, tech lead không cần kiểm lại: test pass (DEV-A01), nghiệp vụ đúng (DEV-A02/A03), thông báo các bên (DEV-A04), DB safety (DEV-B), đặt tên (DEV-C).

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
