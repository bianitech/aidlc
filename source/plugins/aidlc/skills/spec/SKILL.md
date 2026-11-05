---
name: spec
version: 5.2.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Tạo mới hoặc cập nhật tài liệu đặc tả kỹ thuật (SRS và BD) cho từng màn hình
  hoặc chức năng cụ thể. Kích hoạt khi user cần: viết SRS, viết BD, đặc tả chức năng,
  document màn hình, viết functional requirements, viết basic design, viết spec kỹ thuật,
  update/sửa SRS hoặc BD đã có. Cũng kích hoạt khi user cung cấp wireframe, mockup,
  Figma và muốn đặc tả thành SRS có cấu trúc. Output theo template chuẩn hóa, áp dụng
  cho mọi domain và loại ứng dụng. Từ khoá kích hoạt: "SRS", "tạo/viết SRS", "BD",
  "tạo/viết BD", "basic design", "software requirements", "requirements specification",
  "functional spec", "screen spec", "spec màn hình", "đặc tả màn hình", "thiết kế kỹ thuật",
  "technical design", "system design", "sửa/cập nhật SRS/BD", "xuất word", "export docx".
---

# aidlc:spec (SRS + BD cho từng màn hình / chức năng)

## Mục đích

Skill này đảm nhận **hai loại tài liệu đặc tả** trong AIDLC pipeline:

| Tài liệu | Trả lời câu hỏi | Flow file |
|----------|----------------|-----------|
| **SRS** — Software Requirements Specification | Khách hàng muốn gì? | `./srs-flow.md` |
| **BD** — Basic Design | Dev đề xuất giải pháp tổng quan gì? | `./bd-flow.md` |

## Đọc config

Đọc `../../shared/config.md` (tính từ thư mục skill này) trước. Skill này dùng `{spec_dir}` (tầng spec — SRS, BD, wireframes dùng chung cho mọi team), không ghi vào `details/`.

File perspective (`{perspective_dir}/SRS.md`, `{perspective_dir}/BD.md`) được đọc tại bước ghi trong từng flow file — cả khi tạo mới lẫn Mode Edit.

---

## Routing — Tự động xác định loại tài liệu

Khi skill được kích hoạt, **tự động** xác định loại tài liệu:

1. User yêu cầu rõ ràng "viết BD" / "basic design" / "thiết kế" → **BD mode** → đọc `./bd-flow.md`
2. Có sẵn `{spec_dir}/SRS.md` và user yêu cầu "viết BD cho {spec}" → **BD mode**
3. Tất cả trường hợp còn lại (SRS, spec, đặc tả, wireframe...) → **SRS mode** → đọc `./srs-flow.md`

**KHÔNG HỎI user** "bạn muốn SRS hay BD". Tự detect. Nếu user chỉ rõ → ưu tiên theo yêu cầu.

---

## Vị trí lưu output

```
{spec_dir}/
├── SRS.md           ← SRS
├── SRS.docx         ← DOCX export (khi yêu cầu)
├── BD.md            ← BD (cùng thư mục với SRS)
├── BD.docx          ← DOCX export (khi yêu cầu)
└── wireframes/      ← Toàn bộ wireframe (marked HTML, ảnh, PDF...)
    └── {name}_marked.html
```

- `{spec_dir}` = `{specs_dir}/{spec}`, tính từ **workspace root**. Tạo nếu chưa tồn tại.
- `{spec}` = slug kebab-case của tên màn hình/chức năng (VD: `login-screen`, `payment-transfer`). Xác định theo `shared/config.md` § Xác định `{spec}`.
- Thư mục `testcases/` và `details/` trong `{spec_dir}` thuộc skill testcase và workflow — skill này không ghi vào đó.

---

## Xuất DOCX

Khi user yêu cầu output định dạng `.doc` hoặc `.docx`:

1. Hoàn thành workflow SRS/BD bình thường (tạo file `.md` trước).
2. Chạy script export:

```bash
python3 <skill-dir>/scripts/export_doc.py {spec_dir}/SRS.md [output.docx]
python3 <skill-dir>/scripts/export_doc.py  {spec_dir}/BD.md  [output.docx]
```

- `<skill-dir>` = đường dẫn đến thư mục skill `spec` (chứa file SKILL.md này).
- Nếu không chỉ định `output.docx`, file docx sẽ được tạo cùng thư mục với file `.md`.
- Script yêu cầu package `python-docx`. Nếu chưa có → chạy `pip install python-docx` trước.

---

## ID Convention — Dùng chung cho SRS và BD

### SRS IDs

| Loại | Format | Ví dụ |
|------|--------|-------|
| Business Rule | `BR-NNN` | BR-001, BR-002 |
| Wireframe | `WF-NN` | WF-01, WF-02 |
| UI Component | `UI-NN` | UI-01, UI-02 |
| Validation | `VAL-NN` | VAL-01, VAL-02 |
| Error Message | `ERR-NNN` | ERR-001, ERR-002 |
| Functional Requirement | `FR-NN` | FR-01, FR-02 |
| Performance | `PERF-NN` | PERF-01 |
| Security | `SEC-NN` | SEC-01 |
| Logging | `LOG-NN` | LOG-01 |
| Monitoring | `MON-NN` | MON-01 |
| Availability | `AVL-NN` | AVL-01 |
| Compatibility | `CMP-NN` | CMP-01 |

### BD IDs (prefix `BD-`)

| Loại | Format | Ví dụ |
|------|--------|-------|
| Interface | `BD-IF-NN` | BD-IF-01, BD-IF-02 |
| Risk | `BD-RISK-NN` | BD-RISK-01, BD-RISK-02 |
| Open Issue | `BD-OI-NN` | BD-OI-01, BD-OI-02 |

- BD **tham chiếu đến SRS** → dùng nguyên ID SRS (FR-NN, BR-NNN, SEC-NN...).
- BD **tham chiếu đến BD khác** → ghi `[CROSS-REF: {spec}/BD.md]`.

---

## Requirement Language — Dùng chung

| Cách viết | Dùng khi | Ví dụ |
|-----------|----------|-------|
| Câu khẳng định / **phải** / **shall** | Bắt buộc — mặc định của mọi BR, FR, NFR. Không cần lặp "phải" ở từng bước Main Flow. | "Hệ thống hiển thị thông báo lỗi ERR-001" |
| **Người dùng có thể / được** | Mô tả quyền của người dùng | "Chỉ chủ sở hữu được đổi chế độ hiển thị" |
| **nên** / **có thể** / **dự kiến** với chủ ngữ là hệ thống | Không dùng trong requirement. Chưa chắc chắn → `[ASSUMPTION]` + Open Question (SRS) hoặc Open Issue (BD) | ~~"Hệ thống nên cache kết quả"~~ |

Không dùng từ mơ hồ: "nhanh", "hiệu quả", "thân thiện", "hợp lý", "phù hợp".
