---
name: srs-{tên màn hình / chức năng, kebab-case}
version: 1.0.0
description: {Tóm tắt 1 câu màn hình/chức năng nào được đặc tả — không lặp lại nội dung Section 1.2 Scope / Impact}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# SRS: {Tên màn hình / chức năng}

> **Đối tượng đọc:** BrSE, khách hàng, leader.

## 1. Overview

### 1.1 Customer Request

<!-- Nhu cầu hoặc thay đổi cốt lõi mà khách hàng yêu cầu. Dùng ngôn ngữ nghiệp vụ, không phải implementation detail.
     - Mong muốn hoặc vấn đề nghiệp vụ cần giải quyết.
     - Đối tượng hoặc chức năng bị ảnh hưởng.
     Không lặp lại nội dung này ở các section tiếp theo. -->

### 1.2 Scope / Impact

<!-- Phạm vi thay đổi:
     - Màn hình, chức năng hoặc module bị ảnh hưởng.
     - Chức năng hiện có cần điều chỉnh / chức năng mới cần bổ sung — chỉ ở cấp chức năng lớn, không liệt kê từng case hoặc sub-step.
     - Hệ thống / module liên quan mà màn hình/chức năng phụ thuộc hoặc tương tác (nếu có).
     - Đối tượng dữ liệu hoặc nhóm người dùng liên quan.
     - Những nội dung nằm ngoài phạm vi (nếu cần làm rõ).
     Chỉ mô tả phạm vi và tác động, không viết chi tiết xử lý. -->

### 1.3 Definitions

<!-- Thuật ngữ, keyword, abbreviation cần giải thích trong tài liệu. Không đưa business logic, FR hay validation vào đây. -->

- **{Thuật ngữ}:** {Định nghĩa}

### 1.4 Navigation

- **URL:** <!-- Chỉ dành cho web. Bỏ trống nếu không áp dụng -->
- **Menu:** <!-- VD: Left menu > List product. Bỏ trống nếu không có -->
- **Screen Flow:** <!-- Navigation giữa các màn hình/page. Không mô tả UI interaction bên trong màn hình. -->

### 1.5 Access Control

- **Authentication:** <!-- Có yêu cầu đăng nhập hay không -->
- **Authorization:** <!-- Quyền hạn / role cần thiết -->

### 1.6 References

<!-- Link đến tài liệu liên quan: URD, mockup, SRS khác... -->

- 

---

## 2. Business Rules

<!-- Chính sách / ràng buộc nghiệp vụ: điều gì phải đúng, không phụ thuộc hệ thống. Đây là nơi DUY NHẤT định nghĩa ngưỡng, giới hạn, công thức nghiệp vụ.
     Không mô tả hệ thống/UI làm gì. Không tách BR theo option/case. Không có ràng buộc nghiệp vụ → ghi "Không có". -->

| ID | Rule | Source | Note |
|----|------|--------|------|
| BR-001 | <!-- Rõ scope, điều kiện, boundary (≥ / >), ngoại lệ. VD: "Đơn hàng có tổng giá trị ≥ 10.000.000 VND phải được quản lý phê duyệt trước khi giao hàng." --> | <!-- URD mục X, ticket #Y, user request, hoặc [ASSUMPTION] --> | |

---

## 3. Screen Specification

<!-- Đặc tả theo từng màn hình, mỗi wireframe một sub-section theo thứ tự: Wireframe → UI Components → Functional Requirements của màn hình đó.
     ID đánh liên tục xuyên suốt các màn hình (WF-02 tiếp tục UI-NN, FR-NN sau WF-01), không đánh lại từ 01.
     Không có wireframe → mỗi màn hình vẫn là một sub-section, bỏ bảng Wireframe. FR không gắn màn hình nào (timer, batch, sự kiện hệ thống) → sub-section cuối "Xử lý chung", chỉ có bảng FR. -->

### 3.1 WF-01: {Tên màn hình}

#### Wireframe

<!-- Reference / Image: dùng markdown image cho ảnh `![Mô tả](wireframes/file.ext)`, markdown link cho định dạng khác `[file.ext](wireframes/file.ext)`. HTML: luôn trỏ tới `{name}_marked.html`. -->

| ID | Desc | Version | Format | Reference / Image | Note |
|----|------|---------|--------|-------------------|------|
| WF-01 | | | <!-- HTML / IMAGE / Figma / PDF / ... --> | | |

#### UI Components

<!-- Mỗi sub-element có Desc/Format/Behavior riêng → tạo hàng UI-NN riêng. Format chỉ mô tả format dữ liệu, không ghi CSS/visual style. -->

| ID | Desc | Label | Value | Control type | Format | Validation | Behavior | Note |
|----|------|-------|-------|--------------|--------|------------|----------|------|
| UI-01 | | | <!-- Ý nghĩa dữ liệu bằng ngôn ngữ nghiệp vụ. VD: "Tên bài hát", "Ngày đặt hàng". KHÔNG dùng tên field kỹ thuật (userId, roomName...) --> | <!-- text, input, checkbox, dropdown, button, date-picker... --> | <!-- Format dữ liệu. VD: YYYY/MM/DD HH:MM, #,###.##. Để trống nếu không có. KHÔNG ghi CSS --> | <!-- Mỗi rule một dòng `{Trigger}: {Condition} → ERR-xxx`, nhiều rule ngăn bởi `<br>`. VD: "On blur: Không được để trống → ERR-001<br>On submit: Tối đa 100 ký tự → ERR-002". Để trống nếu control không có ràng buộc nhập liệu --> | <!-- Sự kiện gán với element. VD: FR-01 (click → submit form) --> | |

#### Functional Requirements

<!-- 1 FR = 1 trigger / 1 mục tiêu người dùng. Mô tả WHAT, không HOW. FR đặt dưới màn hình nơi trigger xảy ra.
     Ghi "theo BR-xxx" tại bước áp dụng rule — không chép lại ngưỡng/điều kiện/công thức của BR. -->

| ID | Trigger | Main Flow | Alternative / Error | Source | Note |
|----|---------|-----------|---------------------|--------|------|
| FR-01 | <!-- Sự kiện/điều kiện kích hoạt. VD: User click nút "Lưu" (UI-05) --> | 1. <br>2. <br>3. <!-- Bước cuối là kết quả quan sát được --> | <!-- Hành vi khi điều kiện/BR không thỏa (VD: từ chối, hiển thị ERR-xxx). Ghi "Không có ngoại lệ" nếu không có --> | <!-- URD mục X, ticket #Y, user request, hoặc [ASSUMPTION] --> | <!-- Tech constraint nếu bắt buộc. Main Flow chỉ mô tả WHAT, không HOW --> |

### 3.2 WF-02: {Tên màn hình}

<!-- Lặp lại cấu trúc 3.1 cho từng màn hình. -->

---

## 4. Error Messages

<!-- Danh sách message dùng chung cho mọi màn hình. Cột Validation và FR chỉ tham chiếu ERR-ID, không chép lại nội dung. -->

| ID | Message | Note |
|----|---------|------|
| ERR-001 | | |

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
