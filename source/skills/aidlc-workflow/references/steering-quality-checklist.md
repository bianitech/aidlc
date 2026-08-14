# Checklist chất lượng — Steering Flow

## 1. Soạn thảo Steering (thao tác chung)

- [ ] Đã discovery repo trước khi soạn hoặc cập nhật.
- [ ] `context/steering/` chứa `product.md`, `tech.md`, `structure.md`.
- [ ] Các section required đã điền; section optional không áp dụng đã bỏ.
- [ ] Boundary đúng; global rules dùng `GBR-XXX`.
- [ ] Không chứa endpoint/DTO/schema/acceptance criteria EARS hoặc rule chỉ của feature.
- [ ] Không còn placeholder hoặc comment template.
- [ ] Cổng chất lượng cross-model đã áp dụng (nếu complexity yêu cầu).
- [ ] Người dùng xác nhận trước khi sang file tiếp theo.

## 2. Bảo trì Steering (thao tác chung)

- [ ] Phạm vi thay đổi đã phân loại (nhỏ vs. lớn).
- [ ] Chỉ cập nhật sections liên quan; dialect hiện có được giữ.
- [ ] Người dùng xác nhận trước khi xóa nội dung steering.
- [ ] Tính nhất quán đã kiểm tra giữa `product.md`, `tech.md`, `structure.md`.
- [ ] Cổng chất lượng đã áp dụng cho thay đổi lớn.

## 3. Checklist riêng — product.md

- [ ] Bảng thuật ngữ (Section 3) là chuẩn duy nhất, không mâu thuẫn nội bộ
- [ ] Entity map (Section 5) chỉ có tên/state/relationship — không có attribute chi tiết
- [ ] Global business rule (Section 6) áp dụng ≥ 2 feature, có ID GBR-XXX ổn định

## 4. Checklist riêng — tech.md

- [ ] Mọi ví dụ code là pattern tổng quát, không phải thiết kế 1 feature cụ thể
- [ ] Forbidden patterns không mâu thuẫn với Coding Standards
- [ ] Approved Libraries không trùng lặp nhiều lựa chọn cho cùng 1 mục đích

## 5. Checklist riêng — structure.md

- [ ] Feature scaffolding (Section 10) là placement pattern — không phải implementation plan
- [ ] Dependency Matrix không có vòng tròn (circular dependency)
- [ ] File Placement Rules khớp với Directory Structure (Section 2) đã khai báo
