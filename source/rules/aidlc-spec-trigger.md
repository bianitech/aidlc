---
version: 1.2.0
description: Trigger aidlc-spec skill to create or update SRS and BD documents when user requests software requirements specification, basic design, screen specification, or functional requirements
alwaysApply: true
---

# aidlc Spec — Trigger

> **Paths:** Đọc `aidlc.config.yml` ở project root. `specs_dir` (mặc định: `docs/specs`). Thư mục spec: `{spec_dir}` = `{specs_dir}/<spec>` — chứa `SRS.md`, `BD.md`, `wireframes/`.

## Khi nào kích hoạt

### 1. User yêu cầu tạo SRS

Khi user yêu cầu tạo tài liệu SRS (nhận diện qua keyword: `SRS`, `tạo SRS`, `viết SRS`, `software requirements`, `đặc tả chức năng`, `đặc tả màn hình`, `spec màn hình`, `functional requirements`, `functional spec`, `screen spec`, `requirements specification`):

- **Thực hiện ngay** theo skill `aidlc-spec` — SRS mode
- Xác định tên màn hình/chức năng từ context hoặc input của user

### 2. User yêu cầu tạo BD

Khi user yêu cầu tạo tài liệu Basic Design (nhận diện qua keyword: `BD`, `tạo BD`, `viết BD`, `basic design`, `thiết kế kỹ thuật`, `technical design`, `system design`):

- **Thực hiện ngay** theo skill `aidlc-spec` — BD mode
- Xác định `<spec>` từ yêu cầu user; kiểm tra `{spec_dir}/SRS.md` phải tồn tại

### 3. User yêu cầu sửa/cập nhật SRS hoặc BD

Khi user yêu cầu chỉnh sửa tài liệu đã có (nhận diện qua keyword: `sửa SRS`, `update SRS`, `cập nhật SRS`, `edit SRS`, `sửa BD`, `update BD`, `cập nhật BD`):

- Xác định file target trong `{spec_dir}/SRS.md` hoặc `{spec_dir}/BD.md`
- **Thực hiện ngay** theo skill `aidlc-spec` — Mode Edit tương ứng

### 4. User yêu cầu export DOCX

Khi user yêu cầu tạo file Word/DOCX (nhận diện qua keyword: `docx`, `doc`, `export doc`, `xuất doc`, `xuất word`, `tạo word`, `tạo docx`, `export docx`, `word format`):

- Xác định file nguồn trong `{spec_dir}/` (SRS.md hoặc BD.md)
- Nếu file `.md` là SRS → chạy `scripts/export_doc.py` của skill `aidlc-spec` để convert
- Nếu file `.md` là BD → chạy `scripts/export_doc.py` của skill `aidlc-spec` để convert
- Nếu file `.md` chưa có → tạo SRS/BD trước (theo workflow skill), sau đó export

## Quy tắc thực hiện

- **Trigger 1, 2, 3, 4**: Thực hiện ngay, không cần hỏi xác nhận (user đã yêu cầu rõ).
- Nếu user yêu cầu → **đọc và thực hiện theo skill `aidlc-spec`**.
- Mỗi lần chạy = 1 màn hình/chức năng. Nếu user đề cập nhiều MH → hỏi làm cái nào trước.
- Nếu tên màn hình/chức năng không xác định được từ input → hỏi 1 câu ngắn gọn.

## Áp dụng cho mọi IDE/agent

Rule này áp dụng bất kể IDE/agent nào:
- Output SRS luôn lưu tại `{spec_dir}/SRS.md` (tính từ workspace root)
- Output BD luôn lưu tại `{spec_dir}/BD.md` (cùng thư mục với SRS)
- Output DOCX (nếu yêu cầu) lưu cùng thư mục: `{spec_dir}/SRS.docx` hoặc `BD.docx`
