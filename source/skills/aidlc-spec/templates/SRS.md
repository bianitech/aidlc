---
name: srs-{tên màn hình / chức năng, kebab-case}
version: 1.0.0
description: {Tóm tắt 1 câu màn hình/chức năng nào được đặc tả — không lặp lại nội dung Section 1.2 Product Functions}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
---

# SRS: {Tên màn hình / chức năng}

## 1. Overview

### 1.1 Product Perspective

<!-- Hệ thống này là gì? Màn hình/chức năng này nằm ở đâu trong tổng thể? Tương tác với những module/hệ thống nào? -->

### 1.2 Product Functions

<!-- Danh sách tên chức năng trong màn hình này. Không đặc tả chi tiết. -->

- 

### 1.3 Definitions

<!-- Thuật ngữ, khái niệm nghiệp vụ và từ chuyên môn sử dụng trong tài liệu -->

- **{Thuật ngữ}:** {Định nghĩa}

### 1.4 Navigation

- **URL:** <!-- Chỉ dành cho web. Bỏ trống nếu không áp dụng -->
- **Menu:** <!-- VD: Left menu > List product. Bỏ trống nếu không có -->
- **Screen Flow:** <!-- Có thể vào được MH này từ đâu? -->

### 1.5 Access Control

- **Authentication:** <!-- Có yêu cầu đăng nhập hay không -->
- **Authorization:** <!-- Quyền hạn / role cần thiết -->

### 1.6 References

<!-- Link đến tài liệu liên quan: URD, mockup, SRS khác... -->

- 

---

## 2. Business Rules

<!-- Mô tả quy tắc nghiệp vụ — yêu cầu quan trọng từ khách hàng. Mỗi rule phải testable với điều kiện cụ thể, đo được. -->

| ID | Rule | Source | Note |
|----|------|--------|------|
| BR-001 | <!-- Điều kiện cụ thể, đo được. VD: Nếu đăng nhập sai 5 lần → Khóa tài khoản 30 phút --> | <!-- Nguồn gốc: URD mục X, ticket #Y, user request, hoặc [ASSUMPTION] --> | |

---

## 3. UI Specification

### Wireframe

<!-- Reference / Image: dùng markdown image cho ảnh `![Mô tả](wireframes/file.ext)`, markdown link cho định dạng khác `[file.ext](wireframes/file.ext)`. HTML: luôn trỏ tới `{name}_marked.html`. -->

| ID | Desc | Version | Format | Reference / Image | Note |
|----|------|---------|--------|-------------------|------|
| WF-01 | | | <!-- HTML / IMAGE / Figma / PDF / ... --> | | |

### UI Components

<!-- Mỗi sub-element có Desc/Format/Behavior riêng → tạo hàng UI-NN riêng. Format chỉ mô tả format dữ liệu, không ghi CSS/visual style. -->

| ID | Desc | Label | Value | Control type | Format | Behavior | Note |
|----|------|-------|-------|--------------|--------|----------|------|
| UI-01 | | | <!-- Ý nghĩa dữ liệu bằng ngôn ngữ nghiệp vụ. VD: "Tên bài hát", "Ngày đặt hàng". KHÔNG dùng tên field kỹ thuật (userId, roomName...) --> | <!-- text, input, checkbox, dropdown, button, date-picker... --> | <!-- Format dữ liệu. VD: YYYY/MM/DD HH:MM, #,###.##. Để trống nếu không có. KHÔNG ghi CSS --> | <!-- Sự kiện gán với element. VD: FR-01 (click → submit form) --> | |

### Validations

| ID | UI Components | Trigger | Condition | Error Message | Note |
|----|---------------|---------|-----------|---------------|------|
| VAL-01 | <!-- Áp dụng cho control nào. VD: UI-01 --> | <!-- Validate khi nào. VD: On blur, On submit --> | <!-- Điều kiện validate. VD: Không được để trống --> | <!-- VD: ERR-001 --> | |

### Error Messages

| ID | Message | Note |
|----|---------|------|
| ERR-001 | | |

---

## 4. Functional Requirements

<!-- Chi tiết từng chức năng. Mô tả luồng xử lý. Tham chiếu BR khi cần. Mô tả WHAT, không HOW. -->

| ID | Trigger | Main Flow | Alternative / Error | Source | Note |
|----|---------|-----------|---------------------|--------|------|
| FR-01 | <!-- Sự kiện/điều kiện kích hoạt. VD: User click nút "Lưu" --> | 1. <br>2. <br>3. | <!-- Luồng thay thế hoặc xử lý lỗi. Ghi "Không có ngoại lệ" nếu không có --> | <!-- Nguồn gốc: URD mục X, ticket #Y, user request, hoặc [ASSUMPTION] --> | <!-- Tech constraint nếu bắt buộc. Main Flow chỉ mô tả WHAT, không HOW --> |

---

## 5. Non-functional Requirements

<!-- Chỉ viết khi có yêu cầu cụ thể. Ẩn category không có nội dung. Mỗi NFR phải có metric cụ thể (ms, %, lần...). -->

### Performance

| ID | Scenario | Requirement | Note |
|----|----------|-------------|------|
| PERF-01 | <!-- VD: Load danh sách 1000 records --> | <!-- Metric cụ thể. VD: Response time ≤ 2s --> | |

### Security

| ID | Category | Requirement | Note |
|----|----------|-------------|------|
| SEC-01 | <!-- VD: Data encryption, Input sanitization --> | | |

### Logging & Auditing

| ID | Event | Data | Retention | Note |
|----|-------|------|-----------|------|
| LOG-01 | <!-- VD: User login, Record updated --> | <!-- Dữ liệu cần log --> | <!-- Thời gian lưu. VD: 90 ngày --> | |

### Monitoring & Alerting

| ID | Metric | Condition | Alert Level | Alert Channel | Scope |
|----|--------|-----------|-------------|---------------|-------|
| MON-01 | <!-- VD: Login failure rate --> | <!-- VD: fail ≥ 5 lần trong 10 phút --> | <!-- Warning / Critical --> | <!-- VD: Email, Slack --> | |

### Availability

| ID | Requirement | Note |
|----|-------------|------|
| AVL-01 | <!-- VD: Uptime ≥ 99.9% --> | |

### Compatibility

| ID | Name | Version | Support | Note |
|----|------|---------|---------|------|
| CMP-01 | <!-- Device, Browser name --> | | <!-- Fully / Partially --> | |

---

## 6. Appendix

<!-- Thông tin bổ sung, ghi chú, tài liệu đính kèm. Luôn có mục này.
     Có thể bổ sung phụ lục kỹ thuật (Technical Appendix): Message Catalog, Resource Key Mapping,
     Code Reference, Traceability Matrix... Đây là nơi được phép chứa implementation detail phục vụ developer.
     Ví dụ: ERR-001 → resource key `MSG_LOGIN_001`; Screen → ViewModel class reference. -->

---

## 7. Open Questions

<!-- Danh sách các câu hỏi chưa được giải đáp và đề xuất cần user xác nhận.
     Mỗi item cần user trả lời/quyết định trước khi SRS được coi là hoàn chỉnh. -->

| ID | Question / Proposal | Related to | Answer |
|----|---------------------|------------|--------|
| OQ-01 | | <!-- BR-xx, FR-xx, UI-xx... --> | <!-- Để trống cho đến khi được giải quyết --> |
