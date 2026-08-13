---
name: checklist-spec-{tên chức năng, kebab-case}
version: 1.0.0
description: {Tóm tắt 1 câu phạm vi review — spec của tính năng nào đang được checklist này soát xét}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Checklist review Spec cho {tên chức năng}

Checklist này dùng để developer tự kiểm tra trước khi chấp nhận spec do AI sinh ra.

## 1 `requirements.md`

> Mục tiêu: đảm bảo AI đã hiểu đúng yêu cầu nghiệp vụ từ khách hàng / BRSE trước khi thiết kế.

- [ ] Đã đọc và đối chiếu requirements với tài liệu gốc từ khách hàng / BRSE (ticket, email, meeting note…)
- [ ] Nội dung requirements phản ánh đúng **ý định** của khách hàng, không bị diễn giải lệch
- [ ] Không có yêu cầu nào bị AI tự suy diễn thêm ngoài phạm vi được giao
- [ ] **Scope và ưu tiên** đúng với phase hiện tại (không bị scope creep, không gom thêm feature ngoài MVP / sprint)
- [ ] Tất cả **open questions** đã được trả lời — không còn `?`, `TBD`, `cần xác nhận`
- [ ] Các ràng buộc nghiệp vụ (business rules, constraints) được ghi rõ, không bị bỏ sót
- [ ] Acceptance criteria đủ cụ thể để có thể verify sau khi implement

## 2 `design.md`

> Mục tiêu: đảm bảo giải pháp kỹ thuật phù hợp, tối ưu và không gây ảnh hưởng ngoài ý muốn.

- [ ] Đã đọc và **tự đánh giá** giải pháp — không chỉ chấp nhận vì AI đề xuất
- [ ] Giải pháp là **hiệu quả và tối ưu** cho bài toán này (không over-engineer, không under-engineer)
- [ ] Các phương án thay thế (nếu có) đã được xem xét và lý do chọn giải pháp hiện tại được ghi rõ
- [ ] **Performance / Scalability**: giải pháp phù hợp với data size và traffic dự kiến
- [ ] **Backward compatibility**: API contract, DB schema, message format không bị breaking change trừ khi có kế hoạch migration rõ ràng
- [ ] **Phạm vi ảnh hưởng** (impacted components, modules, APIs, DB schema…) đã được xác định đầy đủ
- [ ] Các module / service bị ảnh hưởng gián tiếp đã được liệt kê và đánh giá rủi ro
- [ ] Tất cả **open questions** đã được trả lời trước khi chuyển sang bước implementation
- [ ] Design không mâu thuẫn với kiến trúc tổng thể đã có của dự án
- [ ] Các edge case và error scenario đã được đề cập trong design

## 3 `tasks.md`

> Mục tiêu: đảm bảo task list đủ rõ, đúng thứ tự và có thể thực thi được.

- [ ] Từng task đủ nhỏ và rõ ràng để thực hiện độc lập
- [ ] Thứ tự task hợp lý, không có dependency ngược (task sau phụ thuộc task trước chưa hoàn thành)
- [ ] Không có task nào bị bỏ sót so với yêu cầu trong `requirements.md` và `design.md`
- [ ] Có task viết test / verification cho các requirement quan trọng
- [ ] Mỗi task có tiêu chí hoàn thành (definition of done) đủ rõ để verify
- [ ] Tổng các task khi hoàn thành sẽ cover toàn bộ phạm vi của feature

## 4. Tổng thể

- [ ] Toàn bộ thay đổi đã được đọc qua ít nhất một lần (không chỉ nhìn summary của AI)
- [ ] Không có file nào bị AI sửa ngoài phạm vi yêu cầu
