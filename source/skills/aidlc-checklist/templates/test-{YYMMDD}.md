---
name: checklist-test-{tên chức năng, kebab-case}
version: 1.0.0
description: {Tóm tắt 1 câu phạm vi review — test case của tính năng nào đang được checklist này soát xét}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Checklist review Test case cho {tên chức năng}

Checklist này dùng để developer / tester tự kiểm tra trước khi chấp nhận test cases do AI sinh ra.

## I. Checklist bắt buộc (Must-have)

### 1. Requirement Coverage

- [ ] Test case đã map với Requirement/User Story/Acceptance Criteria.
- [ ] Đã cover đầy đủ các luồng nghiệp vụ chính (Happy Path).
- [ ] Đã cover các Alternate/Error Flow theo yêu cầu.
- [ ] Các Edge Case liên quan đã được xem xét

### 2. Test Case Design

- [ ] Tiêu đề mô tả đúng mục đích test.
- [ ] Mỗi test case chỉ xác minh một mục tiêu chính.
- [ ] Test case không bị trùng lặp với test case khác.
- [ ] Test case có thể chạy độc lập, không phụ thuộc vào thứ tự thực thi.

### 3. Test Steps

- [ ] Các bước thực hiện rõ ràng, đầy đủ và đúng thứ tự.
- [ ] Có mô tả đầy đủ điều kiện tiên quyết (Pre-condition) nếu cần.

### 4. Test Data

- [ ] Test data được mô tả rõ ràng và đủ để thực hiện test.
- [ ] Test data phù hợp với mục tiêu của test case.
- [ ] Các trường hợp dữ liệu đặc biệt (nếu có) đã được cover thông qua mục F.

### 5. Expected Result

- [ ] Expected Result rõ ràng, có thể kiểm chứng được.
- [ ] Expected Result phản ánh đúng Requirement.
- [ ] Bao gồm đầy đủ các kết quả cần xác minh (UI/API/DB/Log nếu liên quan).

### 6. Traceability & Priority

- [ ] Test case có liên kết tới Requirement.
- [ ] Priority phản ánh đúng mức độ rủi ro và tầm quan trọng của nghiệp vụ.


## II. Checklist mở rộng (Review sâu hoặc Critical Feature)

### 7. Edge Case Coverage

Reviewer cần xác nhận rằng các trường hợp dưới đây **đã được cân nhắc**, không nhất thiết tất cả đều phải có test case.

#### Input Validation

- [ ] Đã kiểm tra giá trị biên (Boundary Value) nếu có giới hạn dữ liệu.
- [ ] Đã kiểm tra giá trị rỗng (Null/Empty) nếu trường cho phép nhập.
- [ ] Đã kiểm tra dữ liệu không hợp lệ (Invalid Format/Type).
- [ ] Đã kiểm tra độ dài tối thiểu/tối đa (Min/Max Length).
- [ ] Đã kiểm tra dữ liệu trùng lặp (Duplicate Data).
- [ ] Đã kiểm tra ký tự đặc biệt hoặc Unicode nếu hệ thống hỗ trợ.
- [ ] Đã kiểm tra các rule nghiệp vụ đặc biệt (Business Rule Validation).

> **Lưu ý:*- Nếu chức năng không có các case này thì vẫn checked để phản ánh rằng bạn đã đánh giá case này.

### 8. Security Review *(nếu cần)*

- [ ] Đã xem xét kiểm thử SQL Injection nếu có input truy vấn dữ liệu.
- [ ] Đã xem xét kiểm thử XSS nếu có dữ liệu hiển thị trên giao diện.
- [ ] Đã xem xét phân quyền (Role/Permission).
- [ ] Đã xem xét Authentication/Authorization nếu tính năng yêu cầu.


### 9. Non-functional Review *(nếu cần)*

- [ ] Đã xem xét kiểm thử hiệu năng (Performance) cho tính năng này
- [ ] Đã xem xét kiểm thử khả năng xử lý đồng thời (Concurrent User)
- [ ] Đã xem xét kiểm thử khi mạng chậm, mất kết nối hoặc timeout
- [ ] Đã xem xét kiểm thử trên nhiều Browser/OS/Device
- [ ] Đã xem xét kiểm thử Accessibility hoặc Localization
