# Checklist chất lượng — Steering Flow

## 1. Soạn thảo Steering (thao tác chung)

- [ ] Đã discovery repo trước khi soạn hoặc cập nhật.
- [ ] `{steering_dir}/` có `overview.md`; mỗi project trong `overview.md` Section 2 có `{project}/` chứa `product.md`, `tech.md`, `structure.md`.
- [ ] Tên `{project}` kebab-case, không chứa `_`, trùng giữa thư mục steering và bảng Projects.
- [ ] Các section required đã điền; section optional không áp dụng đã bỏ.
- [ ] Boundary đúng; global rules dùng `GBR-XXX`.
- [ ] **Khái quát hóa** (`steering-flow.md` § Khái quát hóa): viết bằng quy luật/pattern, không liệt kê feature, module, màn hình đang có. Phép thử: thêm một feature mới theo đúng steering thì không phải sửa file chính.
- [ ] Case cụ thể nhưng quan trọng và danh mục tăng theo feature nằm ở `details/`; không mâu thuẫn quy luật ở file chính.
- [ ] `product.md` Section 0 (Bản đồ steering) liệt kê đủ `tech.md`, `structure.md` và mọi file `details/`, mỗi file có "Khi nào đọc" cụ thể.
- [ ] Không chứa endpoint/DTO/schema/acceptance criteria EARS hoặc rule chỉ của feature.
- [ ] Đúng tầng: nội dung chỉ của một project nằm trong `{project}/`; nội dung nhiều project dùng chung không bị chép lặp vào nhiều `{project}/`.
- [ ] Không còn placeholder hoặc comment template.
- [ ] Cổng chất lượng cross-model đã áp dụng (nếu complexity yêu cầu).
- [ ] Người dùng xác nhận trước khi sang file tiếp theo.

## 2. Bảo trì Steering (thao tác chung)

- [ ] Phạm vi thay đổi đã phân loại (nhỏ vs. lớn).
- [ ] Chỉ cập nhật sections liên quan; dialect hiện có được giữ.
- [ ] Người dùng xác nhận trước khi xóa nội dung steering.
- [ ] Tính nhất quán đã kiểm tra giữa `product.md`, `tech.md`, `structure.md` của project và với `overview.md`.
- [ ] Cổng chất lượng đã áp dụng cho thay đổi lớn.

## 3. Checklist riêng — overview.md

- [ ] **Dưới 100 dòng** tính cả frontmatter
- [ ] Bảng Projects đủ mọi project, mỗi project có vai trò, stack một dòng, đường dẫn code
- [ ] Không có stack chi tiết, cây thư mục, coding standards, entity map của riêng một project
- [ ] Thuật ngữ / `GBR-XXX` ở đây dùng ở ≥ 2 project; ID `GBR` không trùng với các `{project}/product.md`

## 4. Checklist riêng — product.md

- [ ] Bảng thuật ngữ (Section 3) là chuẩn duy nhất, không mâu thuẫn nội bộ
- [ ] Glossary chỉ có thuật ngữ cốt lõi dùng xuyên nhiều feature
- [ ] Global business rule (Section 5) áp dụng ≥ 2 feature, có ID GBR-XXX ổn định
- [ ] `details/entity-map.md` (nếu có) chỉ có tên/state/relationship — không có attribute chi tiết

## 5. Checklist riêng — tech.md

- [ ] Mọi ví dụ code (kể cả `details/code-examples.md`) là pattern tổng quát, không phải thiết kế 1 feature cụ thể
- [ ] Forbidden patterns không mâu thuẫn với Coding Standards
- [ ] Approved Libraries không trùng lặp nhiều lựa chọn cho cùng 1 mục đích

## 6. Checklist riêng — structure.md

- [ ] Directory Structure, Module Responsibilities, Dependency Matrix mô tả theo loại module / layer / placeholder — không liệt kê từng module, feature đang có
- [ ] Trả lời được "thêm loại thành phần mới (chưa có trong code) thì đặt ở đâu, phụ thuộc gì"
- [ ] Feature scaffolding (Section 10) là placement pattern — không phải implementation plan
- [ ] Dependency Matrix không có vòng tròn (circular dependency)
- [ ] File Placement Rules khớp với Directory Structure (Section 2) đã khai báo
