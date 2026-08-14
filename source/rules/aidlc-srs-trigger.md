---
version: 1.0.0
description: Trigger aidlc-srs skill to generate SRS document when user requests software requirements specification, screen specification, or functional requirements
alwaysApply: true
---

# aidlc SRS — Trigger

## Khi nào kích hoạt

### 1. User yêu cầu tạo SRS

Khi user yêu cầu tạo tài liệu SRS (nhận diện qua keyword: `SRS`, `tạo SRS`, `viết SRS`, `software requirements`, `đặc tả chức năng`, `đặc tả màn hình`, `spec màn hình`, `functional requirements`, `functional spec`, `screen spec`, `requirements specification`):

- **Thực hiện ngay** theo skill `aidlc-srs`
- Xác định tên màn hình/chức năng từ context hoặc input của user

### 2. User yêu cầu sửa/cập nhật SRS

Khi user yêu cầu chỉnh sửa SRS đã có (nhận diện qua keyword: `sửa SRS`, `update SRS`, `cập nhật SRS`, `edit SRS`, `thêm vào SRS`, `bổ sung SRS`):

- Xác định file SRS target trong `docs/srs/<spec-name>/srs.md`
- **Thực hiện ngay** theo skill `aidlc-srs` — Mode Edit

### 3. User yêu cầu export DOCX

Khi user yêu cầu tạo file Word/DOCX cho SRS (nhận diện qua keyword: `docx`, `doc`, `export doc`, `xuất doc`, `xuất word`, `tạo word`, `tạo docx`, `export docx`, `word format`):

- Xác định file SRS nguồn trong `docs/srs/<spec-name>/srs.md`
- Nếu file `.md` tồn tại → chạy `scripts/generate_doc.py` của skill `aidlc-srs` để convert
- Nếu file `.md` chưa có → tạo SRS trước (theo workflow skill), sau đó export

## Quy tắc thực hiện

- **Trigger 1, 2, 3**: Thực hiện ngay, không cần hỏi xác nhận (user đã yêu cầu rõ).
- Nếu user yêu cầu → **đọc và thực hiện theo skill `aidlc-srs`**.
- Mỗi lần chạy = 1 màn hình/chức năng. Nếu user đề cập nhiều MH → hỏi làm cái nào trước.
- Nếu tên màn hình/chức năng không xác định được từ input → hỏi 1 câu ngắn gọn.

## Áp dụng cho mọi IDE/agent

Rule này áp dụng bất kể IDE/agent nào:
- Output SRS luôn lưu tại `docs/srs/<spec-name>/srs.md` (workspace root)
- Output DOCX (nếu yêu cầu) lưu cùng thư mục: `docs/srs/<spec-name>/srs.docx`
