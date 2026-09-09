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

<!-- Mô tả quy tắc nghiệp vụ — yêu cầu quan trọng từ khách hàng. Mỗi rule phải testable. -->

### BR-001

- **Rule:** <!-- Điều kiện cụ thể, đo được. VD: Nếu đăng nhập sai 5 lần → Khóa tài khoản 30 phút -->
- **Source:** <!-- Nguồn gốc: URD mục X, ticket #Y, user request, hoặc [ASSUMPTION] -->
- **Note:**

---

## 3. UI Specification

### Wireframe

#### WF-01

- **Desc:**
- **Version:** <!-- VD: 1.0 -->
- **Format:** <!-- HTML / IMAGE / Figma / PDF / ... -->
- **Reference / Image:** <!-- File được copy vào cùng thư mục với SRS.md. Dùng markdown image cho ảnh: `![Mô tả](file.ext)`; markdown link cho định dạng khác: `[file.ext](file.ext)`. HTML: trỏ tới bản _marked.html đã được đánh dấu component ID. -->
- **Note:**

### UI Components

#### UI-01

- **Desc:**
- **Label:**
- **Value:** <!-- Mô tả ý nghĩa/nguồn dữ liệu bằng ngôn ngữ nghiệp vụ. VD: "Tên bài hát", "Ngày đặt hàng", "Trạng thái tài khoản". KHÔNG dùng tên field kỹ thuật (userId, roomName...) -->
- **Control type:** <!-- text, input, checkbox, dropdown, button, date-picker... -->
- **Format:** <!-- Format hiển thị của dữ liệu. VD: YYYY/MM/DD HH:MM ~, #,###.##, "X days". Để trống nếu không có format đặc biệt. KHÔNG ghi CSS/visual style vào đây — style ghi vào Note -->
- **Behavior:** <!-- Sự kiện gán với element này. VD: FR-01 (click → submit form) -->
- **Note:**

### Validations

#### VAL-01

- **UI Components:** <!-- Áp dụng cho control nào. VD: UI-01 -->
- **Trigger:** <!-- Validate khi nào. VD: On blur, On submit -->
- **Condition:** <!-- Điều kiện validate. VD: Không được để trống -->
- **Error Message:** <!-- VD: ERR-001 -->
- **Note:**

### Error Messages

#### ERR-001

- **Message:**
- **Note:**

---

## 4. Functional Requirements

<!-- Chi tiết từng chức năng. Mô tả luồng xử lý. Tham chiếu BR khi cần. -->

### FR-01

- **Trigger:** <!-- Sự kiện/điều kiện kích hoạt. VD: User click nút "Lưu" -->
- **Main Flow:**
  1. 
  2. 
  3. 
- **Alternative / Error:** <!-- Luồng thay thế hoặc xử lý lỗi. Ghi "Không có ngoại lệ" nếu không có -->
- **Source:** <!-- Nguồn gốc: URD mục X, ticket #Y, user request, hoặc [ASSUMPTION] -->
- **Note:** <!-- Ghi tech constraint ở đây nếu bắt buộc. Main Flow chỉ mô tả WHAT, không HOW -->

---

## 5. Non-functional Requirements

<!-- Chỉ viết khi có yêu cầu cụ thể. Ẩn category không có nội dung. -->

### Performance

#### PERF-01

- **Scenario:** <!-- VD: Load danh sách 1000 records -->
- **Requirement:** <!-- Metric cụ thể. VD: Response time ≤ 2s -->
- **Note:**

### Security

#### SEC-01

- **Category:** <!-- VD: Data encryption, Input sanitization -->
- **Requirement:**
- **Note:**

### Logging & Auditing

#### LOG-01

- **Event:** <!-- VD: User login, Record updated -->
- **Data:** <!-- Dữ liệu cần log -->
- **Retention:** <!-- Thời gian lưu. VD: 90 ngày -->
- **Note:**

### Monitoring & Alerting

#### MON-01

- **Metric:** <!-- VD: Login failure rate -->
- **Condition:** <!-- VD: fail ≥ 5 lần trong 10 phút -->
- **Alert Level:** <!-- VD: Warning, Critical -->
- **Alert Channel:** <!-- VD: Email, Slack -->
- **Scope:**

### Availability

#### AVL-01

- **Requirement:** <!-- VD: Uptime ≥ 99.9% -->
- **Note:**

### Compatibility

#### CMP-01

- **Name:** <!-- Device, Browser name -->
- **Version:**
- **Support:** <!-- Fully / Partially -->
- **Note:**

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

### OQ-01

- **Question / Proposal:**
- **Related to:** <!-- BR-xx, FR-xx, UI-xx... -->
- **Answer:** <!-- Leave empty until resolved -->
