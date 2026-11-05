# Design Criteria (nhúng vào khi soạn design.md)

> Áp dụng khi tạo hoặc cập nhật `design.md`. Mỗi tiêu chí dưới đây phải được phản ánh trong bản thiết kế — không phải để tự chấm điểm, mà để đảm bảo thiết kế đủ chất lượng trước khi xuống tasks.

## 1. Truy vết về requirements

Mọi quyết định kỹ thuật (chọn component, cấu trúc dữ liệu, luồng xử lý) đều phải trỏ về `Requirement N`, `GBR-XXX`, hoặc ID base-on trong scope slice của requirements. Không được thiết kế tính năng ngoài scope requirements đã approved (YAGNI ở tầng thiết kế: không over-engineer, không thêm abstraction/layer chưa ai cần).

## 2. Phân chia trách nhiệm rõ ràng (SRP / SoC)

Mỗi component/module/layer chỉ làm một việc. Nếu một component phải làm nhiều việc, chia nhỏ — hoặc giải thích rõ tại sao không thể. Không trộn business logic với persistence hay presentation.

## 3. Interface và contract tường minh

Mỗi boundary giữa các component phải có contract rõ: input, output, error type. Tránh prose mơ hồ như "component A gọi component B" — ghi rõ signature, payload, hoặc protocol.

## 4. Chiến lược xử lý lỗi, retry & concurrency

Định nghĩa ở mức thiết kế: lỗi nào được propagate lên, lỗi nào xử lý tại chỗ, format response lỗi, HTTP/status code convention. **Khi hệ thống có gọi lại (retry) hoặc xử lý đồng thời:** xác định rõ idempotency và cách tránh race condition — đây là quyết định thiết kế, code phase không tự phát minh. Bỏ qua vế retry/concurrency nếu không áp dụng.

## 5. Bảo mật ở mức kiến trúc

Xác định rõ: validate input ở layer nào, authn/authz ở đâu, dữ liệu nhạy cảm được xử lý thế nào. Không để code phase tự quyết những điều này.

## 6. Logging và observability

Xác định những sự kiện cần log (không cần log cụ thể từng dòng, chỉ cần mức nghiệp vụ): request/response quan trọng, state transition, lỗi critical. Code phase implement theo quyết định này.

## 7. Backward compatibility

Nếu thay đổi shared interface hoặc schema, bản thiết kế phải ghi rõ: migration strategy, rollback plan, hoặc deprecation path. Không để code phase tự suy.
