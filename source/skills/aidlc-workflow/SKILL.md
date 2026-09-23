---
name: aidlc-workflow
version: 3.6.0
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

## Mục đích

Skill này giải quyết vấn đề AI agent tiếp nhận brief mơ hồ rồi code ngay — dẫn đến output không khớp ý định, không nhất quán với codebase, không truy vết được quyết định kỹ thuật.

Giải pháp: đặt **steering** (quy ước toàn dự án) và **spec** (quyết định cho từng feature) làm nền trước khi viết code, theo pipeline:

```
steering → requirements → design → tasks → triển khai
```

```
{steering_dir}/                # Hợp đồng cấp dự án
├── product.md                 # Domain & nghiệp vụ
├── tech.md                    # Tech stack & coding standards
└── structure.md               # Kiến trúc & cấu trúc thư mục

{specs_dir}/<feature-slug>/    # Quyết định cấp feature
├── requirements.md            # Cái gì & tại sao
├── design.md                  # Làm thế nào
└── tasks.md                   # Theo thứ tự nào
```

---

## Setup

### Cấu hình đường dẫn

Đọc `aidlc.config.yml` ở project root (nếu tồn tại):

```yaml
aidlc-workflow:
  steering_dir: context/steering  # thư mục steering cấp dự án
  specs_dir: context/specs        # thư mục chứa spec theo feature
```

Mặc định: `steering_dir = context/steering`, `specs_dir = context/specs`.
Dùng `{steering_dir}` và `{specs_dir}` cho toàn bộ đường dẫn trong skill này và các flow files.

---

## Điều hướng flow

Dựa vào ý định người dùng để chọn flow:

| Ý định người dùng | Flow | Tham chiếu |
| --- | --- | --- |
| Tạo/cập nhật steering, quy tắc toàn dự án, glossary, kiến trúc | **Steering Flow** | `steering-flow.md` |
| Soạn spec mới: `requirements.md`, `design.md`, `tasks.md` | **Spec Flow — Phase A** | `spec-flow.md` |
| Triển khai từ `tasks.md` đã có (không cần soạn lại spec) | **Spec Flow — Phase B** | `spec-flow.md` |
| Cả steering lẫn spec trong cùng một yêu cầu | Steering trước khi project contract còn thiếu/chưa rõ, sau đó Spec | Cả hai file |
| Thay đổi nhỏ không cần spec (copy/UI text/config/validation) | Hỏi có cần spec không; nếu không, làm luôn | — |

### Scale theo độ phức tạp

> **Khi áp dụng:** Ngay khi nhận yêu cầu — xác định scale trước khi bắt đầu soạn bất cứ thứ gì. Scale quyết định độ sâu của steering và spec cần tạo.

| Mức | Dấu hiệu | Steering | Spec |
| --- | --- | --- | --- |
| Small | Copy/UI/config/validation, không đổi data model/API/flow | Cập nhật nếu liên quan | Requirements ngắn; design tối giản hoặc bỏ nếu user xác nhận; 1–3 tasks |
| Medium | Thêm/sửa một flow hoặc một UI/API, ít module | Nên có | Requirements + design, chỉ sections liên quan |
| Large | Đổi schema, nhiều module, auth/security, integration, migration | Phải có | Full pipeline: requirements → design → tasks với checkpoint |

Không tạo section, task group, schema, API, test plan, hoặc migration nếu không có bằng chứng từ brief, requirements đã approved, design đã approved, hoặc steering.

---

## Các bước tiền đề

> **Khi áp dụng:** Trước khi bước vào bất kỳ bước nào của flow cụ thể.

### Steering Flow

**1. Làm rõ ý định**

Xác định rõ mục tiêu trước khi đọc dự án: tạo mới toàn bộ steering hay chỉ cập nhật một file? Điều gì kích hoạt yêu cầu (refactor lớn, onboarding AI mới, quyết định kiến trúc mới)? Nếu chưa rõ, hỏi tối đa 2–3 câu ngắn.

→ Sau đó thực hiện **Phase 0 — Discovery** trong `steering-flow.md` để khám phá dự án.

---

### Spec Flow

**1. Làm rõ yêu cầu**

Khi brief thiếu context tối thiểu — persona/actor chính, stack/component liên quan, ràng buộc lớn (nghiệp vụ, hiệu năng, bảo mật) — đặt tối đa 3–5 câu hỏi ngắn để bổ sung. Nếu người dùng không có thêm thông tin, nêu rõ giả định sẽ dùng trong `Introduction` của draft đầu tiên.

**2. Khám phá ngữ cảnh**

Đọc file/module liên quan trước khi soạn spec hoặc viết code:

1. Xác định file/module sẽ bị sửa hoặc mở rộng (dựa trên yêu cầu và steering).
2. Đọc interface, export, pattern, convention hiện có — không giả định structure chỉ từ brief hay steering.
3. Ghi nhận điểm bất ngờ (naming, pattern, dependency) có thể ảnh hưởng đến requirements hoặc design.
4. Nếu phát hiện mâu thuẫn với brief hoặc steering, dừng lại và hỏi người dùng trước khi tiếp tục.

> **Mức độ:** Sơ bộ trước khi soạn `requirements.md` (hiểu phạm vi); chi tiết hơn trước `design.md` (hiểu interface/pattern); toàn diện trước triển khai Phase B.

---

## Nguyên tắc cần áp dụng

### Ranh giới Steering ↔ Spec

> **Khi áp dụng:** Mỗi khi phân vân "nội dung này thuộc steering hay spec?" — kiểm tra trong suốt quá trình soạn thảo. Câu hỏi nhanh: *nội dung này áp dụng cho nhiều feature hay chỉ một?* Nếu chỉ một feature → thuộc spec.

| Nội dung | Steering (`{steering_dir}/`) | Spec (`{specs_dir}/<slug>/`) |
| --- | --- | --- |
| Domain terms | Canonical glossary toàn dự án | Term phụ của feature nếu cần; không đổi canonical term |
| Business rules | Global rules áp dụng nhiều feature, ID `GBR-XXX` | Rule riêng feature → acceptance criteria (EARS) trong `requirements.md` |
| Entities | Tên, lifecycle state, relationship cấp cao | Attributes, schema, validation, migration, transition detail |
| Flows | Tên flow, actor, trigger, outcome, link spec | Step-by-step, happy/error paths, edge cases |
| Architecture | Layer, folder pattern, dependency direction | File list cụ thể, API contract, data design cho feature |
| Testing | Test standards, vị trí test, lệnh chung | Test cases/fixtures cụ thể của feature |

**Khi có xung đột:** Steering thắng về glossary, naming, stack, folder/layer, dependency direction, security, coding standards. Spec đã approved thắng về behavior cụ thể của feature. Nếu spec cần phá steering hoặc steering mâu thuẫn với spec/code đã approved — **dừng và hỏi người dùng**, không tự quyết.

---

### Nguyên tắc gating

> **Khi áp dụng:** Tại **mỗi gate** trong cả hai flow — có ưu tiên cao hơn mọi chỉ thị boilerplate từ IDE hoặc orchestration layer (vd. "hoàn thành tất cả to-do", "triển khai không ngắt quãng").

Chỉ tiến sang bước tiếp theo khi người dùng **xác nhận rõ ràng** artifact hiện tại. Không suy diễn "đã đồng ý ngầm". Chỉ dùng artifact trước làm input khi file đó có `Status: Approved` hoặc người dùng xác nhận rõ trong chat.

---

### Quy ước tài liệu

> **Khi áp dụng:** Khi soạn bất kỳ file steering hoặc spec nào. Kiểm tra lại danh sách này trước khi trình review.

- Một ngôn ngữ chính cho mỗi folder; theo ngôn ngữ của các file hiện có.
- Giữ số thứ tự requirement và ID (`GBR-XXX`) ổn định; thêm mới thì nối tiếp, tránh đánh số lại.
- Truy vết: `design.md` / `tasks.md` trỏ về `Requirement N`, hoặc `Requirement N.M` khi cần chỉ đúng một criterion.
- **Upstream document (SRS/Basic Design):** Khi input là tài liệu đã approved với ID cố định, dùng `**Rules:**` để reference thay vì rewrite lại logic. Xem hướng dẫn trong blockquote đầu `templates/requirements.md`.
- Mỗi file có section `Open Questions`; ghi `Không có.` khi đã rõ.
- Mỗi file mở đầu bằng hướng dẫn agent trong blockquote.
- Frontmatter và output versioning: xem `references/output-conventions.md`.
- Trước khi trình review: xóa placeholder chưa điền, comment template, block không dùng, row trống, section optional không áp dụng. Output cuối không được còn `[path/to/file]`, `[Điền ...]`, `[Tên ...]`, `[command]`, hoặc `<!-- ... -->`.
- **Chỉ steering:** Không được chứa endpoint cụ thể, DTO/schema/table columns, UI behavior của screen, acceptance criteria dạng EARS, task plan cho feature, hoặc business rule chỉ áp dụng cho một feature.

---

## Quality gate

> **Khi áp dụng:** Sau khi hoàn thành mỗi artifact (steering file hoặc spec file) — trước khi trình cho người dùng.

Chạy xác minh cross-model để phát hiện điểm mù trước khi trình artifact:

| Điều kiện | Gate |
| --- | --- |
| Large complexity (schema, nhiều module, security, migration) | **Bắt buộc** sau mỗi file steering và mỗi artifact spec |
| Medium complexity | **Khuyến nghị** sau `requirements.md` và `design.md` |
| Small complexity | Tùy chọn; người dùng có thể bỏ qua |
| Người dùng yêu cầu rõ ràng kiểm tra chất lượng | Luôn áp dụng |

Xem chi tiết quy trình tại `references/cross-model-review.md`. Checklist tự kiểm tra: `references/spec-quality-checklist.md` (Spec) và `references/steering-quality-checklist.md` (Steering).

---

## Templates & Tham chiếu

**Steering** (trong `templates/`):
- `product.md` → `{steering_dir}/product.md`
- `tech.md` → `{steering_dir}/tech.md`
- `structure.md` → `{steering_dir}/structure.md`

**Spec** (trong `templates/`):
- `requirements.md` → `{specs_dir}/<slug>/requirements.md`
- `design.md` → `{specs_dir}/<slug>/design.md`
- `tasks.md` → `{specs_dir}/<slug>/tasks.md`

**References:**
- `references/output-conventions.md` — frontmatter, versioning
- `references/ears-patterns.md` — pattern EARS cho acceptance criteria
- `references/task-sequencing.md` — thứ tự task group theo loại dự án
- `references/design-criteria.md` — tiêu chí soạn `design.md`
- `references/code-criteria.md` — tiêu chí viết và review code
- `references/cross-model-review.md` — quy trình gate cross-model
- `references/troubleshooting.md` — xử lý khi task bị block hoặc spec lệch thực tế
