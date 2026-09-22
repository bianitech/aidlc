---
version: 1.2.0
description: Trigger aidlc-testcase skill to generate test cases after spec completion, fix bug, code generation, or user request
alwaysApply: true
---

# aidlc Test Case — Trigger

> **Paths:** Đọc `aidlc.config.yml` ở project root. `aidlc-workflow.specs_dir` (mặc định: `context/specs`), `aidlc-testcase.cases_dir` (mặc định: `docs/test/cases`), `aidlc-testcase.test_dir` (mặc định: `docs/test`) là các biến `{workflow_specs_dir}`, `{cases_dir}`, `{test_dir}` dùng trong rule này.

## Khi nào kích hoạt

### 1. Hoàn thành tasks.md trong spec workflow

Khi vừa tạo xong `tasks.md` trong `{workflow_specs_dir}/<slug>/` (bước cuối của Giai đoạn A — skill `aidlc-workflow`, spec flow):

- Kiểm tra thư mục `{cases_dir}/<slug>/` đã có file test case chưa
- Nếu **chưa có** → hỏi: _"Spec đã hoàn thành. Bạn có muốn tạo test case cho `<slug>` không?"_
- Nếu **đã có** → không hỏi (test case đã tồn tại)

### 2. Fix bug

Khi user yêu cầu fix bug (nhận diện qua keyword: `fix`, `bug`, `hotfix`, `patch`, `lỗi`, `sửa lỗi`, `defect`, `issue`):

- Xác định bug thuộc spec/feature nào
- **Không cần hỏi xác nhận** — tự động dùng skill `aidlc-testcase` để tạo file test case mới cho bug đó

### 3. Hoàn thành code generation

Khi agent vừa implement code xong (thực thi tasks trong `tasks.md`, đánh dấu checkbox hoàn thành):

- Kiểm tra thư mục `{cases_dir}/<slug>/` đã có file test case chưa
- Nếu **chưa có** → hỏi: _"Code đã implement xong. Bạn có muốn tạo test case cho `<slug>` không?"_
- Nếu **đã có** → không hỏi

### 4. User yêu cầu trực tiếp

Khi user yêu cầu tạo test case (nhận diện qua keyword: `test case`, `tạo test`, `gen test`, `viết test case`, `sinh test case`, `test plan`, `QA`):

- **Không cần hỏi xác nhận** — thực hiện ngay theo skill `aidlc-testcase`
- Xác định spec/feature từ context hoặc hỏi nếu không rõ

### 5. User yêu cầu export Excel

Khi user yêu cầu tạo file Excel cho test case (nhận diện qua keyword: `excel`, `export excel`, `xuất excel`, `tạo excel`, `xlsx`):

- Xác định file test case nguồn trong `{cases_dir}/{spec}/{spec}-{version}.md`
- Nếu file `.md` tồn tại:
  - Nếu `{test_dir}/template.xlsx` tồn tại → chạy `scripts/export_xls_with_template.py`
  - Nếu không có template → chạy `scripts/export_xls.py`
- Nếu file `.md` chưa có → hỏi user muốn tạo test case trước hay chỉ cần export file có sẵn

## Quy tắc thực hiện

- **Trigger 1, 3**: Chỉ hỏi 1 lần cho mỗi event — không lặp lại nếu user đã từ chối.
- **Trigger 2, 4, 5**: Thực hiện ngay, không cần hỏi xác nhận.
- Nếu user đồng ý (trigger 1/3) hoặc yêu cầu trực tiếp (trigger 2/4/5) → **đọc và thực hiện theo skill `aidlc-testcase`**.
- Nếu user từ chối → tiếp tục quy trình bình thường, không hỏi lại.
- Không tự động tạo test case mà không hỏi (trừ trigger 4/5 — user đã yêu cầu rõ).
- Hỏi ngắn gọn, 1 câu, không giải thích dài dòng.

## Áp dụng cho mọi IDE/agent

Rule này áp dụng bất kể quy trình spec/code được thực hiện qua skill riêng hay tích hợp sẵn trong IDE:
- Các IDE dùng skill (Claude, Cursor, Codex): `{workflow_specs_dir}/`, `{cases_dir}/{spec}/`
- Kiro (tích hợp sẵn): `.kiro/specs/`, `{cases_dir}/{spec}/`
