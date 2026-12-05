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

- **Bố cục máy tính**: Bố cục hiện tại, khi viewport rộng > 960px.
- **Bố cục hẹp**: Bố cục khi viewport rộng ≤ 960px (tablet dọc, cửa sổ hẹp). Chỉ đổi Outline và phần tên Document trên Main menu.
- **Bố cục điện thoại**: Bố cục khi viewport rộng ≤ 640px. Gồm mọi thay đổi của Bố cục hẹp cộng các thay đổi riêng.
- **Menu Tệp**: Nút menu bên trái Main menu ở Bố cục điện thoại, gom các lệnh tạo/mở/lưu/Export.
- **Menu Ứng dụng**: Nút menu bên phải Main menu ở Bố cục điện thoại, gom sao chép, Share, Settings, Giới thiệu.
- **Thanh chuyển Markdown/Xem trước**: Thanh hai lựa chọn "Markdown | Xem trước" ở raw edit trong Bố cục điện thoại, thay cho việc hiện editor và Preview cạnh nhau.

---

## 3. Scope

- Đổi bố cục Main menu, Outline, raw edit, Toolbar, Status bar theo Bố cục hẹp / Bố cục điện thoại.
- Dialog (Settings, Giới thiệu, mở URL…) và menu thả xuống không tràn ra ngoài màn hình hẹp.
- Bố cục tự đổi khi độ rộng viewport đổi (xoay máy, kéo cửa sổ), không cần tải lại trang.

**Out of scope:**

- Setting Mode khởi đầu riêng cho điện thoại (dòng "Mở trên điện thoại" của mockup).
- Cử chỉ chạm riêng (vuốt mở Outline, vuốt đổi Tab), bàn phím ảo tuỳ biến.
- Bố cục riêng cho chiều cao thấp (điện thoại xoay ngang) ngoài các quy tắc theo độ rộng.

---

## 4. Requirements

### Requirement 1: Chọn bố cục theo độ rộng màn hình

**User Story:** User muốn app tự đổi bố cục theo độ rộng màn hình, để dùng được trên cả máy tính lẫn điện thoại mà không phải chỉnh gì.

#### Acceptance Criteria

1. **TRONG LÚC** viewport rộng > 960px, Workspace hiển thị Bố cục máy tính như hiện tại.
2. **TRONG LÚC** viewport rộng ≤ 960px, Workspace dùng Bố cục hẹp.
3. **TRONG LÚC** viewport rộng ≤ 640px, Workspace dùng Bố cục điện thoại, gồm cả các thay đổi của Bố cục hẹp.
4. **KHI** độ rộng viewport vượt qua một ngưỡng (xoay máy, đổi kích thước cửa sổ), Workspace đổi bố cục ngay và **GIỮ NGUYÊN** các Tab, Mode, Content, lịch sử undo/redo, vị trí con trỏ (GBR-001).
5. Workspace vừa khít chiều ngang màn hình ở mọi bố cục: trang **KHÔNG** có thanh cuộn ngang, **CHỈ** vùng nội dung riêng (Toolbar, Tab bar, bảng, code block) cuộn ngang bên trong.

### Requirement 2: Main menu trên điện thoại

**User Story:** User muốn Main menu gọn trên điện thoại, để chạm đúng nút mà vẫn dùng đủ lệnh.

#### Acceptance Criteria

1. **TRONG LÚC** viewport rộng ≤ 960px, Main menu **ẨN** tên Document, tên app và số phiên bản ở giữa thanh.
2. **TRONG LÚC** viewport rộng ≤ 640px, Main menu **CHỈ** hiển thị ba phần: Menu Tệp ở trái, nhóm chọn Mode ở giữa, Menu Ứng dụng ở phải; các nút còn lại của Bố cục máy tính ẩn.
3. **TRONG LÚC** viewport rộng ≤ 640px, nhóm chọn Mode có nút lớn hơn ở Bố cục máy tính để dễ chạm.
4. **TRONG LÚC** viewport rộng ≤ 640px, nút Fullscreen **ẨN**.
5. **KHI** User mở Menu Tệp, Menu Tệp liệt kê theo thứ tự: Tài liệu mới, Mở tệp, Mở từ URL, (ngăn cách) Lưu, Lưu tất cả, (ngăn cách) nhóm "Xuất dưới dạng" với HTML, PDF, Word, PNG.
6. Các lệnh trong Menu Tệp có cùng điều kiện bật/tắt và kết quả như nút tương ứng ở Bố cục máy tính (Requirement 9.2 của `markdown-studio`).
7. **TRONG LÚC** Tab đang chọn là Blank tab, mục Lưu và nhóm "Xuất dưới dạng" **TẮT**.
8. **TRONG LÚC** có ít hơn hai Tab `dirty`, mục Lưu tất cả **TẮT**.
9. **TRONG LÚC** Tab đang chọn `clean`, mục Lưu hiện chú thích "Đã lưu" bên phải.
10. **KHI** User mở Menu Ứng dụng, Menu Ứng dụng liệt kê: Sao chép Markdown, Share, (ngăn cách) Settings, Giới thiệu kèm số phiên bản.
11. **VỚI** trình duyệt không chia sẻ được file, Menu Ứng dụng **ẨN** mục Share (Requirement 10.4 của `markdown-studio`).
12. **KHI** User chọn một mục, chạm ra ngoài menu hoặc nhấn Esc, menu đang mở đóng lại.

**UI/UX notes:**

- Mỗi mục menu cao tối thiểu 40px; nút Menu Tệp/Menu Ứng dụng cao 36px (mockup).
- Nút Menu Tệp và Menu Ứng dụng chỉ có icon nên phải có `aria-label` ("Tệp", "Cài đặt và giới thiệu"), `aria-haspopup="menu"`, `aria-expanded`.

### Requirement 3: Outline trên màn hình hẹp

**User Story:** User muốn mở Outline khi cần mà không mất chỗ đọc, để màn hình hẹp vẫn dành cho nội dung.

#### Acceptance Criteria

1. **TRONG LÚC** viewport rộng ≤ 960px, Outline mặc định **ĐÓNG**.
2. **KHI** User mở Outline **TRONG LÚC** viewport rộng ≤ 960px, Outline nổi đè lên nội dung kèm lớp nền mờ phía sau, vùng Document **KHÔNG** bị đẩy sang bên.
3. **TRONG LÚC** viewport rộng 641–960px, Outline mở ra dạng ngăn kéo sát mép trái.
4. **TRONG LÚC** viewport rộng ≤ 640px, Outline mở ra dạng bảng nổi căn giữa theo chiều ngang, mép trên cách Tab bar 16px, có nút đóng ở đầu bảng.
5. **KHI** User chạm lớp nền mờ, chạm nút đóng hoặc nhấn Esc, Outline đóng.
6. **KHI** User chọn một heading trong Outline **TRONG LÚC** viewport rộng ≤ 960px, Workspace cuộn tới heading đó rồi đóng Outline (Requirement 11.2 của `markdown-studio`).
7. **KHI** viewport rộng ra trên 960px, Outline trở về trạng thái mở/đóng của Bố cục máy tính trước đó.

### Requirement 4: Raw edit trên điện thoại

**User Story:** User muốn chuyển qua lại giữa mã Markdown và bản xem trước khi soạn trên điện thoại, để mỗi phần hiển thị đủ rộng, dễ đọc.

#### Acceptance Criteria

1. **TRONG LÚC** Tab ở raw edit trên viewport rộng ≤ 640px, Workspace hiện Thanh chuyển Markdown/Xem trước phía trên vùng soạn và **CHỈ** hiện một trong hai: editor hoặc Preview, mặc định là editor.
2. **KHI** User chọn "Xem trước" trên Thanh chuyển Markdown/Xem trước, Workspace ẩn editor, hiện Preview đã render theo Content hiện tại và cuộn Preview tới đoạn chứa con trỏ của editor.
3. **KHI** User chọn "Markdown" trên Thanh chuyển Markdown/Xem trước, Workspace hiện lại editor, **GIỮ NGUYÊN** vị trí con trỏ.
4. **TRONG LÚC** viewport rộng ≤ 640px, nút ẩn/hiện Preview và thanh kéo chia tỉ lệ editor/Preview **ẨN**.
5. **KHI** viewport rộng ra trên 640px, Workspace hiển thị raw edit như Bố cục máy tính: editor và Preview cạnh nhau theo trạng thái ẩn/hiện Preview trước đó.

**UI/UX notes:**

- Thanh chuyển Markdown/Xem trước có `role="tablist"`, mỗi lựa chọn là `role="tab"` với `aria-selected`.

### Requirement 5: Toolbar và Status bar trên điện thoại

**User Story:** User muốn Toolbar và Status bar không chiếm nhiều dòng trên điện thoại, để vùng soạn đủ cao.

#### Acceptance Criteria

1. **TRONG LÚC** viewport rộng ≤ 640px, Toolbar nằm trên **MỘT** hàng, cuộn ngang khi không đủ chỗ và **KHÔNG** hiện thanh cuộn.
2. **TRONG LÚC** viewport rộng ≤ 640px, popup của Toolbar (chèn bảng, emoji/ký tự, màu…) nằm trọn trong màn hình.
3. **TRONG LÚC** viewport rộng ≤ 640px, Status bar **CHỈ** hiển thị thời gian đọc, số từ và trạng thái lưu; số ký tự, vị trí con trỏ, Mode, kiểu xuống dòng, encoding ẩn.

### Requirement 6: Dialog trên màn hình hẹp

**User Story:** User muốn dialog vừa màn hình điện thoại, để đọc và bấm được mọi lựa chọn.

#### Acceptance Criteria

1. **TRONG LÚC** viewport hẹp hơn chiều rộng mặc định của dialog, dialog (Settings, Giới thiệu, mở URL, chèn chú thích cuối, hỏi lưu khi đóng Tab) thu hẹp vừa màn hình, nội dung dài cuộn bên trong dialog.
2. **TRONG LÚC** viewport rộng ≤ 640px, dòng Setting có nhãn dài xuống dòng để control (select, switch) **KHÔNG** bị cắt.

---

## 5. Non-Functional Requirements

| Type | Requirement | How to measure | Refs |
| ---- | ----------- | -------------- | ---- |
| Accessibility | Vùng chạm của nút ở Bố cục điện thoại tối thiểu 32×32px (mục menu 40px) | Đo trên E2E viewport 390×844 | Requirement 2, 3 |
| Compatibility | Hiển thị đúng ở viewport 390×844 trên Chromium, Firefox, WebKit, theme sáng và tối | E2E với viewport điện thoại, 3 engine | Requirement 1–6 |

---

## 6. Open Questions

None.
