---
name: srs-{tên màn hình / chức năng, kebab-case}
version: 1.0.0
description: {Tóm tắt 1 câu màn hình/chức năng nào được đặc tả — không lặp lại nội dung Section 1.4 Product Functions}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# SRS: {Tên màn hình / chức năng}

## 1. Overview

### 1.1 Customer Request

<!-- Nhu cầu hoặc thay đổi cốt lõi mà khách hàng yêu cầu. Dùng ngôn ngữ nghiệp vụ, không phải implementation detail.
     - Mong muốn hoặc vấn đề nghiệp vụ cần giải quyết.
     - Đối tượng hoặc chức năng bị ảnh hưởng.
     Không lặp lại nội dung này ở các section tiếp theo. -->

### 1.2 Scope / Impact

<!-- Phạm vi thay đổi:
     - Màn hình, chức năng hoặc module bị ảnh hưởng.
     - Chức năng hiện có cần điều chỉnh / chức năng mới cần bổ sung.
     - Đối tượng dữ liệu hoặc nhóm người dùng liên quan.
     - Những nội dung nằm ngoài phạm vi (nếu cần làm rõ).
     Chỉ mô tả phạm vi và tác động, không viết chi tiết xử lý. -->

### 1.3 Product Perspective

<!-- Hệ thống này là gì? Màn hình/chức năng này nằm ở đâu trong tổng thể? Tương tác với những module/hệ thống nào? -->

### 1.4 Product Functions

<!-- Tên các chức năng lớn của màn hình/chức năng. Không liệt kê từng case hoặc sub-step. -->

- 

### 1.5 Definitions

<!-- Thuật ngữ, keyword, abbreviation cần giải thích trong tài liệu. Không đưa business logic, FR hay validation vào đây. -->

- **{Thuật ngữ}:** {Định nghĩa}

### 1.6 Navigation

- **URL:** <!-- Chỉ dành cho web. Bỏ trống nếu không áp dụng -->
- **Menu:** <!-- VD: Left menu > List product. Bỏ trống nếu không có -->
- **Screen Flow:** <!-- Navigation giữa các màn hình/page. Không mô tả UI interaction bên trong màn hình. -->

### 1.7 Access Control

- **Authentication:** <!-- Có yêu cầu đăng nhập hay không -->
- **Authorization:** <!-- Quyền hạn / role cần thiết -->

### 1.8 References

<!-- Link đến tài liệu liên quan: URD, mockup, SRS khác... -->

- 

---

## 2. Business Rules

<!-- Quy tắc nghiệp vụ có tính tổng quát — mỗi BR đại diện cho một yêu cầu nghiệp vụ chính (Requirement Group).
     Một BR có thể áp dụng cho nhiều FR/flow. Không tách BR chỉ vì có nhiều option, trạng thái hoặc case. -->

| ID | Rule | Source | Note |
|----|------|--------|------|
| BR-001 | <!-- Nguyên tắc/chính sách/giới hạn nghiệp vụ có tính tổng quát. VD: "Người dùng có thể cấu hình chế độ Public với hai lựa chọn On và Off. Hệ thống áp dụng hành vi tương ứng." — các case On/Off chi tiết xuống FR. --> | <!-- URD mục X, ticket #Y, user request, hoặc [ASSUMPTION] --> | |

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

<!-- Chi tiết từng chức năng. Mô tả luồng xử lý và case cụ thể. Tham chiếu BR khi cần. Mô tả WHAT, không HOW.
     FR làm mịn BR nhưng không tạo ra bản sao của BR. -->

| ID | Trigger | Main Flow | Alternative / Error | Source | Note |
|----|---------|-----------|---------------------|--------|------|
| FR-01 | <!-- Sự kiện/điều kiện kích hoạt. VD: User click nút "Lưu" --> | 1. <br>2. <br>3. | <!-- Luồng thay thế hoặc xử lý lỗi. Ghi "Không có ngoại lệ" nếu không có --> | <!-- URD mục X, ticket #Y, user request, hoặc [ASSUMPTION] --> | <!-- Tech constraint nếu bắt buộc. Main Flow chỉ mô tả WHAT, không HOW --> |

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

<!-- Thông tin bổ sung thực sự cần thiết: supplementary reference, Technical Appendix (Message Catalog, Resource Key Mapping, Code Reference, Traceability Matrix).
     Không lặp lại hay diễn giải lại BR/FR đã đầy đủ trong section chính. Để trống nếu không có. -->

---

## 7. Open Questions

<!-- Danh sách các câu hỏi chưa được giải đáp và đề xuất cần user xác nhận.
     Mỗi item cần user trả lời/quyết định trước khi SRS được coi là hoàn chỉnh. -->

| ID | Question / Proposal | Related to | Answer |
|----|---------------------|------------|--------|
| OQ-01 | | <!-- BR-xx, FR-xx, UI-xx... --> | <!-- Để trống cho đến khi được giải quyết --> |
