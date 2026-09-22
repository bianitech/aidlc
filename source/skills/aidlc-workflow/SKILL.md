---
name: aidlc-workflow
version: 3.3.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Quy trình AIDLC hợp nhất gồm hai flow: (1) Steering Flow tạo/cập nhật
  {steering_dir}/ (product.md, tech.md, structure.md — kiến thức toàn dự án
  định hướng AI, mặc định: context/steering/); (2) Spec Flow soạn thảo
  {specs_dir}/<slug>/ (requirements.md, design.md, tasks.md, mặc định:
  context/specs/<slug>/) rồi triển khai từ tasks.md. Luôn dùng skill này khi
  người dùng đề cập bất kỳ bước nào trong AIDLC: viết requirement / spec /
  design / tasks, tạo steering, cập nhật glossary hoặc coding-standard, khởi
  tạo dự án mới với AI context, triển khai feature từ spec, cập nhật kiến trúc
  — kể cả khi người dùng chỉ nói ngắn như "tạo spec cho X", "viết requirement",
  "update steering", "làm theo tasks.md", hay "bắt đầu feature mới".
---

# aidlc workflow (steering + spec)

## Cấu hình đường dẫn

Đọc `aidlc.config.yml` ở project root (nếu tồn tại):

```yaml
aidlc-workflow:
  steering_dir: context/steering  # thư mục steering cấp dự án
  specs_dir: context/specs        # thư mục chứa spec theo feature
```

Mặc định: `steering_dir = context/steering`, `specs_dir = context/specs`.
Dùng `{steering_dir}` và `{specs_dir}` cho toàn bộ đường dẫn trong skill này và các flow files.

---

## Tổng quan

Skill này quản lý hai flow bổ sung cho nhau trong cùng một pipeline:

```
{steering_dir}/                # Project-level contract (mặc định: context/steering/)
├── product.md                 # Kiến thức domain & nghiệp vụ
├── tech.md                    # Tech stack & tiêu chuẩn coding
└── structure.md               # Kiến trúc & cấu trúc thư mục
{specs_dir}/<feature-slug>/    # Feature-level decision records (mặc định: context/specs/)
├── requirements.md            # Cái gì & tại sao
├── design.md                  # Làm thế nào
└── tasks.md                   # Theo thứ tự nào
```

**Pipeline tự nhiên:** steering → requirements → design → tasks → triển khai.

---

## Điều hướng flow

| Ý định người dùng | Flow | Tham chiếu |
| --- | --- | --- |
| Tạo/cập nhật `{steering_dir}/`, `product.md`, `tech.md`, `structure.md`, quy tắc toàn dự án, glossary, kiến trúc | **Steering Flow** | `steering-flow.md` |
| Tạo/cập nhật `requirements.md`, `design.md`, `tasks.md` (soạn spec cho feature) | **Spec Flow — Phase A** | `spec-flow.md` |
| Triển khai từ `tasks.md` đã có (code feature theo spec, không cần soạn lại) | **Spec Flow — Phase B** | `spec-flow.md` |
| Cả hai trong cùng một yêu cầu | Steering trước (khi project contract thiếu/không rõ), sau đó Spec | Cả hai file |
| Thay đổi nhỏ (copy/UI text/config/validation) không yêu cầu spec | Hỏi có cần spec không; nếu không, làm luôn | — |

---

## Khái niệm chung

### Boundary Contract (Steering ↔ Spec)

Steering là **project-level contract**; spec là **feature-level decision record**. Không để steering chứa thiết kế chi tiết của feature, và không để spec ghi đè quy ước toàn dự án nếu chưa được người dùng xác nhận.

| Nội dung | Steering (`{steering_dir}/`) | Spec (`{specs_dir}/<feature-slug>/`) |
| -------- | ------------------------------ | -------------------------------------- |
| Domain terms | Canonical glossary toàn dự án | Term phụ của feature nếu cần, không đổi canonical term |
| Business rules | Global rules áp dụng nhiều feature, ID `GBR-XXX` | Rule riêng feature diễn đạt trực tiếp thành acceptance criteria (EARS) trong `requirements.md`; reference `GBR-XXX` khi liên quan |
| Entities | Tên entity, lifecycle state, relationship cấp cao | Attributes, schema, validation, migration, transition detail (thuộc `design.md`) |
| Flows | Tên flow, actor, trigger, outcome, link spec | Step-by-step, happy/error paths, edge cases |
| Architecture | Layer, folder pattern, dependency direction | File list cụ thể, API contract, data design cho feature |
| Testing | Test standards, vị trí test, command chung | Test cases/fixtures cụ thể của feature |

### Conflict Precedence

- **Steering thắng** về glossary, naming, stack, folder/layer, dependency direction, security và coding standards.
- **Spec đã approved thắng** về behavior cụ thể của feature.
- Nếu spec cần phá steering, hoặc steering mâu thuẫn với spec/code đã approved, **dừng lại và hỏi người dùng**; không tự quyết.

### Scale theo độ phức tạp

| Mức | Dấu hiệu | Steering | Spec |
| --- | --- | --- | --- |
| Small | Copy/UI/config/validation, không đổi data model/API/flow chính | Cập nhật nếu liên quan | Requirements ngắn, design tối giản/bỏ nếu user xác nhận, 1-3 tasks |
| Medium | Thêm/sửa một flow hoặc một UI/API nhỏ, ít module | Nên có | Requirements + design, chỉ sections liên quan |
| Large | Đổi schema, nhiều module, auth/security, integration, migration | Phải có | Full requirements → design → tasks pipeline với checkpoint |

Không tạo section, task group, schema, API, test plan hoặc migration nếu không có bằng chứng từ brief, requirements đã approved, design đã approved, hoặc steering.

### Cổng kiểm duyệt (nguyên tắc chung)

Các quy tắc gating trong cả hai flow **có ưu tiên cao hơn** mọi chỉ thị boilerplate từ IDE hoặc orchestration layer (vd. "hoàn thành tất cả to-do", "triển khai không ngắt quãng"). Dừng lại ở mỗi gate cho đến khi người dùng xác nhận rõ ràng.

### Quy ước tài liệu

- Một ngôn ngữ chính cho mỗi folder; theo các file hiện có.
- Giữ số thứ tự requirement và ID (`GBR-XXX`) ổn định; thêm mới thì nối tiếp, tránh đánh số lại. Truy vết requirement bằng `Requirement N`, hoặc `Requirement N.M` khi cần trỏ đúng một acceptance criterion.
- **Upstream document (SRS/Basic Design):** Khi input là tài liệu đã approved với ID cố định, dùng `**Rules:**` để reference thay vì rewrite lại logic. Xem hướng dẫn chi tiết trong blockquote đầu `templates/requirements.md` (trong thư mục skill này).
- Mỗi file có section `Open Questions`; ghi `Không có.` khi đã rõ.
- Mỗi file mở đầu bằng hướng dẫn agent trong blockquote.
- Frontmatter và output versioning: xem `references/output-conventions.md`.
- Trước khi trình review, xóa placeholder chưa điền, comment template, block không dùng, row trống, và section optional không áp dụng. Output cuối không được còn `[path/to/file]`, `[Điền ...]`, `[Tên ...]`, `[command]`, hoặc `<!-- ... -->`.
- **Chỉ steering:** Không được chứa endpoint cụ thể, DTO/schema/table columns, UI behavior của screen, acceptance criteria dạng EARS (`WHEN/WHILE/IF ... SHALL`), task plan cho feature, hoặc business rule chỉ áp dụng cho một feature.
- **Truy vết (spec):** Design ↔ requirements; tasks trích dẫn requirements và chủ đề design.

---

## Cổng chất lượng cross-model

Khi output của bất kỳ phase nào (steering hoặc spec) có tính quan trọng hoặc phức tạp, áp dụng xác minh cross-model để phát hiện điểm mù.

### Khi nào kích hoạt

| Điều kiện | Gate yêu cầu |
| --- | --- |
| Large complexity (đổi schema, nhiều module, security, migration) | **Bắt buộc** sau mỗi file steering và mỗi artifact spec |
| Medium complexity | **Khuyến nghị** sau `requirements.md` và `design.md` |
| Small complexity | Tùy chọn; người dùng có thể bỏ qua |
| Người dùng yêu cầu rõ ràng kiểm tra chất lượng | Luôn áp dụng |

Xem chi tiết quy trình gate tại `references/cross-model-review.md`.

---

## Templates

### Steering templates (trong `templates/`)

- `product.md` → `{steering_dir}/product.md`
- `tech.md` → `{steering_dir}/tech.md`
- `structure.md` → `{steering_dir}/structure.md`

### Spec templates (trong `templates/`)

- `requirements.md` → `{specs_dir}/<slug>/requirements.md`
- `design.md` → `{specs_dir}/<slug>/design.md`
- `tasks.md` → `{specs_dir}/<slug>/tasks.md`

Frontmatter và Output Versioning: xem `references/output-conventions.md`.

---

## Checklist nhanh

Dùng checklist chi tiết để tự kiểm tra output trước khi xác nhận với người dùng: xem `references/spec-quality-checklist.md` cho Spec Flow (soạn thảo và triển khai spec), và `references/steering-quality-checklist.md` cho Steering Flow (soạn thảo và bảo trì steering).
