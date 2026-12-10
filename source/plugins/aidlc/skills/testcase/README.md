# aidlc:testcase

Skill sinh test case chuyên nghiệp từ tài liệu yêu cầu (requirements/specs), áp dụng 4 phương pháp thiết kế (EP/BVA/ST/EG) theo flow 8 nhóm có cấu trúc.

---

## Input (Đầu vào)

### Bắt buộc

| Loại | Mô tả |
|------|--------|
| Tên spec/feature | AI tự xác định từ context; nếu không rõ → hỏi lại |
| Nguồn yêu cầu | Ít nhất 1 trong: `requirements.md`, `design.md`, BRD, user story, file markdown/docx/pdf |

### Tuỳ chọn

- `{perspective_dir}/testcase.md` (mặc định `docs/perspectives/testcase.md`) — góc nhìn test chung của dự án
- Ảnh chụp màn hình, wireframe, mockup
- URL prototype

---

## Output (Đầu ra)

File markdown tại: `{specs_dir}/{spec}/testcases/{name}.md` (mặc định `specs_dir` = `docs/specs`)

| Section | Mô tả | Khi nào có |
|---------|--------|-----------|
| Requirement Summary | Tóm tắt 3–6 bullets yêu cầu chính | Luôn có |
| Open Questions | Gap/câu hỏi chưa xác nhận — không sinh TC cho những mục này | Chỉ khi có gap |
| Conventions & Terminology | Bảng Design Method, Priority, Status | Luôn có (static) |
| Test Coverage Strategy | Các nhóm được cover, method sử dụng, phân bổ priority | Luôn có |
| Test Cases | Danh sách TC phân nhóm theo 8 nhóm bên dưới | Luôn có |

**8 nhóm test case:**

| # | Nhóm | Nội dung |
|---|------|----------|
| 1 | Navigation | Điều hướng, entry point, redirect |
| 2 | Permission | Phân quyền truy cập theo role |
| 3 | UI | Hiển thị, validation, responsive |
| 4 | State / Flow | Luồng nghiệp vụ, trạng thái màn hình |
| 5 | Logic | Case invalid, case error, happy case |
| 6 | Performance | Thời gian phản hồi, tải dữ liệu lớn |
| 7 | Security | Xác thực, phân quyền API, injection |
| 8 | Impact | Ảnh hưởng đến module/tính năng liên quan |

Ngoài ra, có thể xuất **Excel (.xlsx)** khi yêu cầu — xem [Xuất Excel](#xuất-excel).

---

## Cách kích hoạt

**Cách 1 — Gọi trực tiếp:**

```text
/aidlc:testcase
Viết test case cho feature đăng nhập, requirement ở: docs/specs/login/details/web/requirements.md
```

**Cách 2 — Trigger tự động** qua rule `aidlc-testcase-trigger` khi prompt chứa từ khoá:
`test case`, `viết test`, `sinh test`, `tạo test`, `QA`, `test plan`, `generate test`

```text
Viết test case cho feature đăng nhập
Tạo test case cho spec user-management
```

---

## Workflow tổng quan

```
0. Xác định mode → 1. Chuẩn bị → 2. Sinh TC → 3. Priority → 4. Loại trùng → 5. Quality Gate → 6. Ghi file → 7. Xuất Excel (nếu yêu cầu) → 8. Thông báo
U. Cập nhật file đã có → 5 → 6 → 7 → 8
```

0. **Xác định mode** — Tạo mới, Cập nhật (file đã có, requirement đổi, trả lời Open Questions, thêm TC cho bug vừa fix), hoặc chỉ xuất Excel
1. **Chuẩn bị** — Đọc requirement theo thứ tự ưu tiên (kèm `fixbug_*.md` / `cr_*.md` / `plan_*.md` khi test cho Quick Flow), xem mockup, áp dụng Gap Policy
2. **Sinh TC** — 8 nhóm với 4 design method (EP/BVA/ST/EG)
3. **Priority** — Gán P0–P3 theo impact và frequency
4. **Loại trùng** — Kiểm tra 5 câu hỏi chất lượng
5. **Quality Gate** — Checklist trước khi ghi file
6. **Ghi file** → 7. **Xuất Excel** (chỉ khi yêu cầu) → 8. **Thông báo kết quả**

---

## Xuất Excel

```bash
# Layout mặc định
python scripts/export_xls.py \
    --input "docs/specs/{spec}/testcases/{name}.md" \
    --output "docs/specs/{spec}/testcases/{name}-{version}.xlsx"

# Theo template tuỳ chỉnh
python scripts/export_xls_with_template.py \
    --input "docs/specs/{spec}/testcases/{name}.md" \
    --template "docs/templates/testcase.xlsx" \
    --output "docs/specs/{spec}/testcases/{name}-{version}.xlsx"
```

Xem hướng dẫn tạo template tại `docs/excel-template-guide.md`.

---

## Mẹo sử dụng

- Gửi kèm **ảnh mockup** để AI phát hiện thêm case từ UI thực tế
- Nếu có gap lớn trong requirement → AI sẽ dừng và hỏi trước khi tiếp tục
- Mỗi phạm vi chỉ có một file markdown, sửa trực tiếp khi cập nhật (version ghi trong frontmatter, lịch sử xem qua git). File Excel xuất ra mang version trong tên để phân biệt bản đã gửi tester
