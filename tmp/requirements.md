---
name: requirements-responsive-layout-web
version: 1.2.0
description: Bố cục Workspace cho màn hình hẹp (tablet dọc, điện thoại) theo mockup board 01b.
based-on: doc/mockups/biani-markdown-studio.html (board "01 · App window", "01b · App trên điện thoại (390px)"), doc/specs/markdown-studio/details/web/requirements.md (Requirement 13), user prompt
author: TuyenNV
created-at: 2026-12-05
reviewer:
reviewed-at:
status: draft
---

# requirements.md — Bố cục responsive

> **Agent Instructions:**
>
> - File này chỉ mô tả **WHAT/WHY** của bố cục màn hình hẹp. Hành vi của từng tính năng (Mode, lưu, Export, Outline…) giữ nguyên như `doc/specs/markdown-studio/details/web/requirements.md`; ở đây chỉ ghi phần **khác** khi màn hình hẹp.
> - Thuật ngữ theo `product.md` Mục 3; component riêng của spec này ở Mục 2.
> - Nguồn sự thật về hình ảnh (kích thước, khoảng cách, icon): mockup board "01b · App trên điện thoại (390px)". File này không chép lại số đo, trừ chỗ ảnh hưởng hành vi.

---

## 1. Introduction

Workspace hiện chỉ dựng cho màn hình máy tính: Main menu một hàng nhiều nút, Outline cố định bên trái, raw edit chia đôi editor/Preview. Trên điện thoại các phần này tràn ngang hoặc quá nhỏ để chạm. Spec này đổi bố cục theo hai ngưỡng độ rộng của mockup để cùng một app dùng được trên điện thoại, không thêm tính năng mới (Requirement 13 của spec `markdown-studio`).

**Đã chốt với User:**

- Điện thoại dùng chung Setting Mode khởi đầu với máy tính (GBR-002); **không** làm dòng "Mở trên điện thoại" của mockup.
- Breakpoint lấy theo mockup: ≤ 960px và ≤ 640px.

---

## 2. Glossary

- **Compact_Layout**: Bố cục khi viewport rộng ≤ 960px (tablet dọc, cửa sổ hẹp). Chỉ đổi Outline và phần tên Document trên Main menu.
- **Phone_Layout**: Bố cục khi viewport rộng ≤ 640px (điện thoại). Bao gồm mọi thay đổi của Compact_Layout cộng các thay đổi riêng.
- **Desktop_Layout**: Bố cục hiện tại, khi viewport rộng > 960px.
- **File_Menu**: Nút menu bên trái Main menu ở Phone_Layout, gom các lệnh tạo/mở/lưu/Export.
- **App_Menu**: Nút menu bên phải Main menu ở Phone_Layout, gom sao chép, Share, Settings, Giới thiệu.
- **Raw_View_Switch**: Thanh hai lựa chọn "Markdown | Xem trước" ở raw edit trong Phone_Layout, thay cho việc hiển thị editor và Preview cạnh nhau.

---

## 3. Scope

- Đổi bố cục Main menu, Outline, raw edit, Toolbar, Status bar theo Compact_Layout / Phone_Layout.
- Dialog (Settings, Giới thiệu, mở URL…) và menu thả xuống không tràn ra ngoài màn hình hẹp.
- Bố cục tự đổi khi độ rộng viewport đổi (xoay máy, kéo cửa sổ), không cần tải lại trang.

**Out of scope:**

- Setting Mode khởi đầu riêng cho điện thoại (dòng "Mở trên điện thoại" của mockup).
- Cử chỉ chạm riêng (vuốt mở Outline, vuốt đổi Tab), bàn phím ảo tuỳ biến.
- Bố cục riêng cho chiều cao thấp (điện thoại xoay ngang) ngoài các quy tắc theo độ rộng.

---

## 4. Requirements

### Requirement 1: Chọn bố cục theo độ rộng màn hình

**User Story:** As a User, I want to app tự đổi bố cục theo độ rộng màn hình, so that tôi dùng được trên cả máy tính lẫn điện thoại mà không phải chỉnh gì.

#### Acceptance Criteria

1. WHILE viewport rộng > 960px, THE Workspace SHALL hiển thị Desktop_Layout như hiện tại.
2. WHILE viewport rộng ≤ 960px, THE Workspace SHALL dùng Compact_Layout.
3. WHILE viewport rộng ≤ 640px, THE Workspace SHALL dùng Phone_Layout.
4. WHEN độ rộng viewport vượt qua một ngưỡng (xoay máy, đổi kích thước cửa sổ), THE Workspace SHALL đổi bố cục ngay mà giữ nguyên các Tab, Mode, Content, lịch sử undo/redo và vị trí con trỏ (GBR-001).
5. THE Workspace SHALL vừa khít chiều ngang màn hình ở mọi bố cục: trang không có thanh cuộn ngang; chỉ vùng nội dung riêng (Toolbar, Tab bar, bảng, code block) được cuộn ngang bên trong.

### Requirement 2: Main menu trên điện thoại

**User Story:** As a User, I want to Main menu gọn trên điện thoại, so that tôi chạm đúng nút mà vẫn dùng đủ lệnh.

#### Acceptance Criteria

1. WHILE Compact_Layout, THE Main menu SHALL ẩn tên Document, tên app và số phiên bản ở giữa thanh.
2. WHILE Phone_Layout, THE Main menu SHALL chỉ hiển thị ba phần: File_Menu ở trái, nhóm chọn Mode ở giữa, App_Menu ở phải. Các nút còn lại của Desktop_Layout SHALL ẩn.
3. WHEN User mở File_Menu, THE File_Menu SHALL liệt kê theo thứ tự: Tài liệu mới, Mở tệp, Mở từ URL, (ngăn cách) Lưu, Lưu tất cả, (ngăn cách) nhóm "Xuất dưới dạng" với HTML, PDF, Word, PNG.
4. THE các lệnh trong File_Menu SHALL có cùng điều kiện bật/tắt và kết quả như nút tương ứng ở Desktop_Layout: Lưu và Export tắt khi Tab đang chọn là Blank tab; Lưu tất cả chỉ bật khi có từ hai Tab `dirty` (Requirement 9.2 của `markdown-studio`).
5. WHILE Tab đang chọn `clean`, THE mục Lưu SHALL hiện chú thích "Đã lưu" bên phải.
6. WHEN User mở App_Menu, THE App_Menu SHALL liệt kê: Sao chép Markdown, Share (chỉ khi trình duyệt chia sẻ được file — Requirement 10.4 của `markdown-studio`), (ngăn cách) Settings, Giới thiệu kèm số phiên bản.
7. WHEN User chọn một mục, chạm ra ngoài menu hoặc nhấn Esc, THE menu đang mở SHALL đóng.
8. THE nhóm chọn Mode ở Phone_Layout SHALL nằm giữa thanh và có nút lớn hơn Desktop_Layout để dễ chạm.
9. WHILE Phone_Layout, THE nút Fullscreen SHALL ẩn.

**UI/UX notes:**

- Mỗi mục menu cao tối thiểu 40px; nút File_Menu/App_Menu cao 36px (mockup).
- Nút File_Menu và App_Menu chỉ có icon nên phải có `aria-label` ("Tệp", "Cài đặt và giới thiệu"), `aria-haspopup="menu"`, `aria-expanded`.

### Requirement 3: Outline trên màn hình hẹp

**User Story:** As a User, I want to mở Outline khi cần mà không mất chỗ đọc, so that màn hình hẹp vẫn dành cho nội dung.

#### Acceptance Criteria

1. WHILE Compact_Layout, THE Outline SHALL mặc định đóng và khi mở SHALL nổi đè lên nội dung kèm lớp nền mờ phía sau, không đẩy vùng Document sang bên.
2. WHILE Compact_Layout mà chưa tới Phone_Layout, THE Outline SHALL hiện dạng ngăn kéo sát mép trái.
3. WHILE Phone_Layout, THE Outline SHALL hiện dạng bảng nổi căn giữa theo chiều ngang, mép trên cách Tab bar 16px, có nút đóng ở đầu bảng.
4. WHEN User chạm lớp nền mờ, chạm nút đóng hoặc nhấn Esc, THE Outline SHALL đóng.
5. WHEN User chọn một heading trong Outline ở Compact_Layout, THE Workspace SHALL cuộn tới heading đó (Requirement 11.2 của `markdown-studio`) rồi đóng Outline.
6. WHEN bố cục đổi từ Compact_Layout về Desktop_Layout, THE Outline SHALL về trạng thái mở/đóng của Desktop_Layout trước đó.

### Requirement 4: Raw edit trên điện thoại

**User Story:** As a User, I want to chuyển qua lại giữa mã Markdown và bản xem trước khi soạn trên điện thoại, so that mỗi phần đủ rộng để đọc.

#### Acceptance Criteria

1. WHILE Phone_Layout và Tab ở raw edit, THE Workspace SHALL hiện Raw_View_Switch phía trên vùng soạn và chỉ hiện một trong hai: editor hoặc Preview. Mặc định hiện editor.
2. WHEN User chọn "Xem trước" trên Raw_View_Switch, THE Workspace SHALL ẩn editor, hiện Preview đã render theo Content hiện tại và cuộn Preview tới đoạn chứa con trỏ của editor; WHEN chọn "Markdown", SHALL hiện lại editor với nguyên vị trí con trỏ.
3. WHILE Phone_Layout, THE nút ẩn/hiện Preview, thanh kéo chia tỉ lệ editor/Preview SHALL ẩn.
4. WHEN bố cục rời Phone_Layout, THE Workspace SHALL hiển thị raw edit như Desktop_Layout (editor và Preview cạnh nhau theo trạng thái ẩn/hiện Preview trước đó).

**UI/UX notes:**

- Raw_View_Switch có `role="tablist"`, mỗi lựa chọn là `role="tab"` với `aria-selected`.

### Requirement 5: Toolbar và Status bar trên điện thoại

**User Story:** As a User, I want to Toolbar và Status bar không chiếm nhiều dòng trên điện thoại, so that vùng soạn đủ cao.

#### Acceptance Criteria

1. WHILE Phone_Layout, THE Toolbar SHALL nằm trên một hàng, cuộn ngang khi không đủ chỗ, không hiện thanh cuộn.
2. WHILE Phone_Layout, THE popup của Toolbar (chèn bảng, emoji/ký tự, màu…) SHALL nằm trọn trong màn hình.
3. WHILE Phone_Layout, THE Status bar SHALL chỉ hiển thị thời gian đọc, số từ và trạng thái lưu; ẩn số ký tự, vị trí con trỏ, Mode, kiểu xuống dòng, encoding.

### Requirement 6: Dialog trên màn hình hẹp

**User Story:** As a User, I want to dialog vừa màn hình điện thoại, so that tôi đọc và bấm được mọi lựa chọn.

#### Acceptance Criteria

1. WHILE viewport hẹp hơn chiều rộng mặc định của dialog, THE dialog (Settings, Giới thiệu, mở URL, chèn chú thích cuối, hỏi lưu khi đóng Tab) SHALL thu hẹp vừa màn hình, nội dung dài cuộn bên trong dialog.
2. WHILE Phone_Layout, THE dòng Setting có nhãn dài SHALL xuống dòng để control (select, switch) không bị cắt.

---

## 5. Non-Functional Requirements

| Type | Requirement | How to measure | Refs |
| ---- | ----------- | -------------- | ---- |
| Accessibility | Vùng chạm của nút ở Phone_Layout tối thiểu 32×32px (mục menu 40px) | Đo trên E2E viewport 390×844 | Requirement 2, 3 |
| Compatibility | Hiển thị đúng ở viewport 390×844 trên Chromium, Firefox, WebKit, theme sáng và tối | E2E với viewport điện thoại, 3 engine | Requirement 1–6 |

---

## 6. Open Questions

None.
