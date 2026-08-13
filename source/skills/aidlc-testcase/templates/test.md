---
name: test-cases-{tên spec, kebab-case}
version: 1.2.0
description: {Tóm tắt 1 câu spec/feature nào đang được test — không lặp lại nội dung Requirement Summary}
based-on: {Đường dẫn tài liệu requirement / URL, hoặc "user prompt"}
author: {username từ user prompt}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# Test Cases: {Spec Name}

## Requirement Summary
{Tóm tắt requirement 3-6 bullets}

## Live Mockup Observation Summary
{Chỉ khi có URL — pages observed, elements, states, limitations}

## Requirement vs Mockup Gap Analysis
{Chỉ khi có mockup — 5 loại gap}

## Assumptions
{Giả định khi requirement không rõ}

## Clarifications Needed
{Câu hỏi cần user trả lời — hoặc "None"}

## Test Coverage Strategy
{Coverage areas, methods used, priority distribution plan}

## Test Cases

### Navigation
{Cases navigation — hoặc ghi "Not applicable: {lý do}"}

#### {Category Level 1} > {Category Level 2}

##### [P0] TC-XXX-001: {Title}

- **Category:** {Category Level 1} > {Category Level 2}
- **Test Type:** ...
- ...

##### [P1] TC-XXX-002: {Title}

- **Category:** {Category Level 1} > {Category Level 2}
- ...

#### {Category Level 1} > {Category Level 2 khác}

##### [P1] TC-XXX-003: {Title}

- **Category:** {Category Level 1} > {Category Level 2 khác}
- ...

### UI
{Cases UI — nhóm theo Category}

### Response (API)
{Cases API response — nhóm theo Category}

### Data Flow
{Cases data flow — nhóm theo Category}

### Performance
{Cases performance — nhóm theo Category}

### Security
{Cases security — nhóm theo Category}

### Impact
{Cases impact — nhóm theo Category}

## Traceability Matrix

| Requirement ID | Test Case IDs | Coverage |
|---|---|---|
| FR-001 | TC-XXX-001, TC-XXX-002 | ✅ |
| "Payment Spec" > "Checkout Rules" | TC-XXX-003 | ✅ |
| [Prompt] > "Login must support 2FA" | TC-XXX-004, TC-XXX-005 | ✅ |
| [High-level] > "Checkout" > "Validate payment method" | TC-XXX-006 | ✅ |
| "BRD v2" > "Security" > Line 45 | — | ⚠️ Not covered |

## Quality Gate Results

| Criteria | Status |
|----------|--------|
| Coverage ≥ 95% | ✅ 98% |
| P0: 10-15% | ✅ 12% |
| P1: 30-40% | ✅ 35% |
| No placeholders | ✅ |
| Steps = Expected count | ✅ |
| No duplicates | ✅ |
| Category valid & grouped | ✅ |


## Conventions & Terminology

### Design Method

| Ký hiệu | Tên đầy đủ | Ý nghĩa |
|----------|------------|----------|
| **EP** | Equivalence Partitioning | Chia input thành các nhóm giống nhau, chọn 1 giá trị đại diện mỗi nhóm để test |
| **BVA** | Boundary Value Analysis | Test các giá trị sát biên (min, max, min−1, max+1) — nơi hay xảy ra lỗi nhất |
| **ST** | Scenario Testing | Test theo kịch bản sử dụng thực tế từ đầu đến cuối (happy path, nhánh phụ, nhánh lỗi) |
| **EG** | Error Guessing | Đoán chỗ dễ lỗi dựa trên kinh nghiệm (input lạ, thao tác bất thường, dữ liệu cạnh) |

Kết hợp nhiều phương pháp ghi bằng dấu `+`, ví dụ: `EP+BVA`, `ST+EG`.

### Priority

| Mức | Ý nghĩa | Tỷ lệ mục tiêu |
|-----|----------|-----------------|
| **P0** | Blocking — Chức năng cốt lõi, không thể sử dụng = hệ thống ngừng hoạt động | 10–15% |
| **P1** | Critical — Chức năng chính, ảnh hưởng đến luồng nghiệp vụ | 30–40% |
| **P2** | Major — Chức năng phụ, không ảnh hưởng đến luồng chính | 30–40% |
| **P3** | Minor — UX, trường hợp biên, vấn đề giao diện | 10–15% |

### Status

| Giá trị | Ý nghĩa | Khi nào dùng |
|---------|----------|--------------|
| **Not Run** | Chưa thực hiện | Mặc định khi sinh test case |
| **Passed** | Đạt | Actual result khớp expected result |
| **Failed** | Không đạt | Actual result khác expected result |
| **Blocked** | Bị chặn | Không thể execute do dependency/environment chưa sẵn sàng |
| **Skipped** | Bỏ qua | Không cần test lần này (out of scope hoặc deprioritized) |
| **In Progress** | Đang thực hiện | Tester đang test, chưa có kết luận |

## Missing/Unclear Requirements
{Requirements không rõ hoặc thiếu}

## Suggested Improvements
{Đề xuất cải thiện cho requirement/feature}

