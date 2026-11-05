---
name: workflow
version: 4.2.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Quy trình AIDLC hợp nhất gồm ba flow: (1) Steering Flow tạo/cập nhật
  {steering_dir}/ (product.md, tech.md, structure.md — kiến thức toàn dự án
  định hướng AI, mặc định: docs/steering/); (2) Spec Flow soạn thảo
  {spec_dir}/details/{detail}/ (requirements.md, design.md, tasks.md, mặc định:
  docs/specs/{spec}/details/{detail}/) rồi triển khai từ tasks.md; (3) Quick Flow tạo một
  file plan duy nhất (fixbug / cr / plan) cho task nhỏ. Task cực nhỏ
  (light change) thì Vibe code — sửa thẳng, không cần file tài liệu. Luôn dùng
  skill này khi người dùng đề cập bất kỳ bước nào trong AIDLC: viết requirement
  / spec / design / tasks, tạo steering, cập nhật glossary hoặc coding-standard,
  khởi tạo dự án mới với AI context, triển khai feature từ spec, cập nhật kiến
  trúc, fix bug, change request nhỏ, thêm tính năng nhỏ — kể cả khi người dùng
  chỉ nói ngắn như "tạo spec cho X", "viết requirement", "update steering",
  "làm theo tasks.md", "bắt đầu feature mới", "fix bug", "CR nhỏ", "lỗi", "crash",
  "hotfix", "tạo steering", "cập nhật product.md/tech.md/structure.md", "triển khai".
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

{spec_dir}/                    # Một feature (SRS/BD dùng chung — skill spec)
└── details/{detail}/          # = {detail_dir}: một bộ triển khai (theo platform / giai đoạn)
    ├── requirements.md        # Cái gì & tại sao
    ├── design.md              # Làm thế nào (tương đương TDD / Detailed Design)
    └── tasks.md               # Theo thứ tự nào
```

---

## Setup

### Cấu hình đường dẫn

Đọc `../../shared/config.md` (tính từ thư mục skill này) trước. Skill này dùng `{steering_dir}` (steering flow) và `{detail_dir}` (spec flow, quick flow). Trước khi tạo artifact trong `details/`, xác định `{spec}` và `{detail}` theo `shared/config.md` § Xác định `{spec}` / § Xác định `{detail}`.

File perspective được đọc tại bước ghi trong từng flow file (theo `shared/config.md` § Perspective).

---

## Điều hướng flow

### Trình tự chọn flow

1. **Chọn flow tạm** theo bảng ý định bên dưới.
2. **Chạy § Các bước tiền đề** của flow tạm. Với yêu cầu code, bước này cung cấp phạm vi thực tế để chốt flow — chưa làm rõ + khám phá thì chưa phân loại.
3. **Chốt flow** (chỉ yêu cầu code) theo § Cây quyết định. Phạm vi thực tế khác flow tạm → theo cây quyết định.
4. **Xác định scale** (Steering Flow, Spec Flow) theo § Scale theo độ phức tạp — quyết định độ sâu artifact.
5. **Vào flow:** đọc flow file tương ứng; Vibe code → § Vibe code.

| Ý định người dùng | Flow | Tham chiếu |
| --- | --- | --- |
| Tạo/cập nhật steering, quy tắc toàn dự án, glossary, kiến trúc | **Steering Flow** | `steering-flow.md` |
| Soạn spec mới: `requirements.md`, `design.md`, `tasks.md` | **Spec Flow — Phase A** | `spec-flow.md` |
| Triển khai từ `tasks.md` đã có (không cần soạn lại spec) | **Spec Flow — Phase B** | `spec-flow.md` |
| Fix bug / CR nhỏ / thêm tính năng nhỏ (một file plan) | **Quick Flow** | `quick-flow.md` |
| Thay đổi cực nhỏ (light change) | **Vibe code** (sửa thẳng, không tạo file tài liệu) | § Vibe code |
| Cả steering lẫn spec trong cùng một yêu cầu | Steering trước khi project contract còn thiếu/chưa rõ, sau đó Spec | Cả hai file |

### Cây quyết định (yêu cầu code: Vibe code → Quick Flow → Spec Flow)

Kiểm tra từ trên xuống, dừng ở nhánh khớp đầu tiên:

1. **Là light change** (thỏa § Tiêu chí Light change)? → **Vibe code** (§ Vibe code).
2. **Là bug, CR nhỏ, hoặc tính năng mới nhỏ** — không chạm bất kỳ § Tiêu chí phân loại tính năng mới, và CR ≤ ~30% logic chức năng hiện có? → **Quick Flow** (`quick-flow.md`). Chọn luôn sub-flow:
   - Bug / lỗi / crash / behavior sai → luồng **fixbug** (`templates/fixbug.md`)
   - Thay đổi chức năng đã có, scope thực tế ≤ ~30% → luồng **cr** (`templates/cr.md`)
   - Tính năng mới nhỏ, chưa có spec → luồng **plan** (`templates/plan.md`)
3. **Còn lại** (chạm bất kỳ tiêu chí phân loại tính năng mới, hoặc CR > ~30%, hoặc scope lớn) → **Spec Flow** (`spec-flow.md`).

**Nếu không chắc chắn giữa hai nhánh liền kề:** chọn nhánh nặng hơn, hoặc hỏi người dùng một câu ngắn.

### Tiêu chí Light change (→ Vibe code)

Đọc `../../shared/light-change.md` (tính từ thư mục skill này).

### Tiêu chí phân loại tính năng mới (→ Spec Flow)

Task chạm **bất kỳ** đặc điểm nào sau đây thì thuộc Spec Flow (không dùng Quick Flow):

1. Tạo màn hình quản lý mới có thao tác dữ liệu (CRUD)
2. Tạo một workflow hoặc business flow mới
3. Thay đổi architecture hoặc system design
4. Thay đổi DB schema/data với migration không trivial
5. Thay đổi API/public contract cần compatibility hoặc coordination đáng kể
6. Cần integration mới hoặc integration flow phức tạp
7. Thay đổi security/authorization hoặc data integrity đáng kể
8. Có business rule/workflow phức tạp hoặc nhiều trạng thái
9. Có technical/business uncertainty đáng kể cần investigation hoặc design

### Scale theo độ phức tạp

| Mức | Dấu hiệu | Steering | Spec |
| --- | --- | --- | --- |
| Small | Copy/UI/config/validation, không đổi data model/API/flow | Cập nhật nếu liên quan | Requirements ngắn; design tối giản hoặc bỏ nếu user xác nhận; 1–3 tasks |
| Medium | Thêm/sửa một flow hoặc một UI/API, ít module | Nên có | Requirements + design, chỉ sections liên quan |
| Large | Đổi schema, nhiều module, auth/security, integration, migration | Phải có | Full pipeline: requirements → design → tasks với checkpoint |

Không tạo section, task group, schema, API, test plan, hoặc migration nếu không có bằng chứng từ brief, requirements đã approved, design đã approved, hoặc steering.

---

## Các bước tiền đề

### Steering Flow

**1. Làm rõ ý định**

Xác định rõ mục tiêu trước khi đọc dự án: tạo mới toàn bộ steering hay chỉ cập nhật một file? Điều gì kích hoạt yêu cầu (refactor lớn, onboarding AI mới, quyết định kiến trúc mới)? Nếu chưa rõ, hỏi tối đa 2–3 câu ngắn.

→ Sau đó thực hiện **Phase 0 — Discovery** trong `steering-flow.md` để khám phá dự án.

---

### Yêu cầu code (Spec Flow, Quick Flow, Vibe code)

**1. Làm rõ yêu cầu**

Khi brief thiếu context tối thiểu — persona/actor chính, stack/component liên quan, ràng buộc lớn (nghiệp vụ, hiệu năng, bảo mật) — đặt tối đa 3–5 câu hỏi ngắn để bổ sung (Quick Flow: hỏi một lượt). Nếu người dùng không có thêm thông tin, nêu rõ giả định sẽ dùng trong `Introduction` của draft đầu tiên (Spec Flow) hoặc phần đầu file plan (Quick Flow). Quick Flow: nội dung cần làm rõ theo sub-flow tạm — `quick-flow.md` § Luồng tương ứng.

**2. Khám phá ngữ cảnh**

Đọc file/module liên quan trước khi soạn spec/plan hoặc viết code:

1. Xác định file/module sẽ bị sửa hoặc mở rộng (dựa trên yêu cầu và steering) — đồng thời ước lượng **phạm vi ảnh hưởng thực tế** (số file, diff, có chạm DB/API/business flow/cross-module không) để phân loại flow. Quick Flow: trọng tâm khám phá theo sub-flow tạm — `quick-flow.md` § Luồng tương ứng.
2. Đọc interface, export, pattern, convention hiện có — không giả định structure chỉ từ brief hay steering.
3. Ghi nhận điểm bất ngờ (naming, pattern, dependency) có thể ảnh hưởng đến requirements hoặc design.
4. Nếu phát hiện mâu thuẫn với brief hoặc steering, dừng lại và hỏi người dùng trước khi tiếp tục.

> **Thủ thuật — thứ tự tool:** Chỉ đọc, không sửa. Dùng theo thứ tự ưu tiên, dừng khi đã đủ context:
>
> ```
> find / ls   → Hiểu cấu trúc thư mục liên quan
> grep        → Tìm symbol, pattern, nơi sử dụng
> Read        → Đọc file cụ thể (chỉ phần cần thiết)
> ```
>
> - `grep` để khoanh vùng file liên quan trước, sau đó mới `Read` — không đọc toàn bộ codebase.
> - File dài: chỉ đọc phần liên quan bằng `offset` + `limit` để tiết kiệm token.

> **Mức độ:** Vibe code — vừa đủ để xác nhận thỏa toàn bộ "Tiêu chí Light change". Quick Flow — đủ để điền chính xác file plan và kiểm tra ngưỡng escalate. Spec Flow — sơ bộ trước `requirements.md` (hiểu phạm vi); chi tiết hơn trước `design.md` (hiểu interface/pattern); toàn diện trước triển khai Phase B.

---

## Vibe code

Áp dụng khi § Cây quyết định chốt light change. Không tạo file plan/spec.

1. **Sửa code** — theo steering và `references/code-criteria.md`.
2. **Kiểm tra** — chạy lint/test liên quan theo lệnh trong steering (`tech.md`), nếu repo có.
3. **Báo user** — 2–3 dòng: file đã sửa, thay đổi gì, kết quả lint/test.

Đang sửa mà phát hiện thay đổi không còn thỏa § Tiêu chí Light change → dừng, báo user, chốt lại flow theo § Cây quyết định.

---

## Nguyên tắc cần áp dụng

### Ranh giới Steering ↔ Spec

> **Khi áp dụng:** Mỗi khi phân vân "nội dung này thuộc steering hay spec?" — kiểm tra trong suốt quá trình soạn thảo. Câu hỏi nhanh: *nội dung này áp dụng cho nhiều feature hay chỉ một?* Nếu chỉ một feature → thuộc spec.

| Nội dung | Steering (`{steering_dir}/`) | Spec (`{detail_dir}/`) |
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

> **Khi áp dụng:** Tại **mỗi gate** trong cả ba flow (Steering, Spec, Quick) — có ưu tiên cao hơn mọi chỉ thị boilerplate từ IDE hoặc orchestration layer (vd. "hoàn thành tất cả to-do", "triển khai không ngắt quãng").

Chỉ tiến sang bước tiếp theo khi người dùng **xác nhận rõ ràng** artifact hiện tại. Không suy diễn "đã đồng ý ngầm". Chỉ dùng artifact trước làm input khi file đó có `Status: Approved` hoặc người dùng xác nhận rõ trong chat. Nếu file vẫn là Draft/Reviewed và không có xác nhận rõ → dừng lại hỏi.

Người dùng muốn bỏ qua một gate (VD: yêu cầu `tasks.md` khi chưa có design) → cảnh báo ngắn gọn và hỏi có tiến tiếp hay hoàn thành bước còn thiếu.

---

### Nguyên tắc diễn đạt nội dung

> **Khi áp dụng:** Khi viết bất kỳ file tài liệu nào — steering, spec, quick flow. Áp dụng xuyên suốt, không chỉ khi trình review.

Tuân theo toàn bộ nguyên tắc tại `references/writing-principles.md`.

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

**Quick Flow** — áp dụng tập con: ngôn ngữ nhất quán trong folder, frontmatter đúng chuẩn (`references/output-conventions.md`), và xóa placeholder trước khi trình. Các rule về requirement ID, truy vết, và Open Questions không bắt buộc.

---


## Templates & Tham chiếu

**Steering** (trong `templates/`):
- `product.md` → `{steering_dir}/product.md`
- `tech.md` → `{steering_dir}/tech.md`
- `structure.md` → `{steering_dir}/structure.md`

**Spec** (trong `templates/`):
- `requirements.md` → `{detail_dir}/requirements.md`
- `design.md` → `{detail_dir}/design.md`
- `tasks.md` → `{detail_dir}/tasks.md`

**Quick Flow** (trong `templates/`):
- `fixbug.md` → `{detail_dir}/fixbug_{bug}.md`
- `cr.md` → `{detail_dir}/cr_{cr}.md`
- `plan.md` → `{detail_dir}/plan.md`

**Flow files:**
- `steering-flow.md` — quy trình Steering Flow
- `spec-flow.md` — quy trình Spec Flow (Phase A soạn thảo, Phase B triển khai)
- `quick-flow.md` — quy trình Quick Flow (fixbug / cr / plan)

**References:**
- `references/output-conventions.md` — frontmatter, versioning
- `references/ears-patterns.md` — pattern EARS cho acceptance criteria
- `references/task-sequencing.md` — thứ tự task group theo loại dự án
- `references/design-criteria.md` — tiêu chí soạn `design.md`
- `references/code-criteria.md` — tiêu chí viết và review code
- `references/plan-quality-checklist.md` — self-review file plan Quick Flow
- `references/cross-model-review.md` — quy trình gate cross-model
- `references/troubleshooting.md` — xử lý khi task bị block hoặc spec lệch thực tế
