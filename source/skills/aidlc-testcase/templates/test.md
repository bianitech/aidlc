---
version: 1.0.0
artifact: {Đường dẫn tài liệu requirement / URL, hoặc "user prompt"}
author: {username từ user prompt}
created at: {YYYY-MM-DD}
reviewer:
reviewed at:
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

### UI
{Cases UI}

### Response (API)
{Cases API response}

### Data Flow
{Cases data flow}

### Performance
{Cases performance}

### Security
{Cases security}

### Impact
{Cases impact}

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

## Missing/Unclear Requirements
{Requirements không rõ hoặc thiếu}

## Suggested Improvements
{Đề xuất cải thiện cho requirement/feature}
