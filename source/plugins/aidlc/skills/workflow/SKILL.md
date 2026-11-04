---
name: workflow
version: 4.0.0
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

Trước khi tạo/cập nhật steering, `requirements.md`, `design.md`, `tasks.md`, plan, CR hoặc fix bug, đọc file perspective tương ứng theo `shared/config.md` § Perspective.

---

## Điều hướng flow

Dựa vào ý định người dùng để chọn flow:

| Ý định người dùng | Flow | Tham chiếu |
| --- | --- | --- |
| Tạo/cập nhật steering, quy tắc toàn dự án, glossary, kiến trúc | **Steering Flow** | `steering-flow.md` |
| Soạn spec mới: `requirements.md`, `design.md`, `tasks.md` | **Spec Flow — Phase A** | `spec-flow.md` |
| Triển khai từ `tasks.md` đã có (không cần soạn lại spec) | **Spec Flow — Phase B** | `spec-flow.md` |
| Fix bug / CR nhỏ / thêm tính năng nhỏ (một file plan) | **Quick Flow** | `quick-flow.md` |
| Thay đổi cực nhỏ (light change) — xem tiêu chí bên dưới | **Vibe code** (sửa thẳng, không tạo file tài liệu) | — |
| Cả steering lẫn spec trong cùng một yêu cầu | Steering trước khi project contract còn thiếu/chưa rõ, sau đó Spec | Cả hai file |

### Cây quyết định (Vibe code → Quick Flow → Spec Flow)

> **Khi áp dụng:** Ngay khi nhận yêu cầu code/feature/bug/CR (không phải steering). Kiểm tra theo thứ tự từ trên xuống, dừng ở nhánh khớp đầu tiên.
>
> **Trước khi chốt:** Route sơ bộ từ lời người dùng chỉ là tạm thời. Đánh giá tiêu chí Light change và tiêu chí phân loại tính năng mới **cần phạm vi thực tế** — hãy chạy "Các bước tiền đề" (Làm rõ yêu cầu + Khám phá ngữ cảnh) trước rồi mới xác nhận Vibe code / Quick Flow / Spec Flow.

1. **Yêu cầu là steering / quy tắc toàn dự án?** → **Steering Flow** (`steering-flow.md`).
2. **Là light change** (thỏa **toàn bộ** tiêu chí ở mục "Tiêu chí Light change" bên dưới)? → **Vibe code**: sửa thẳng, không tạo file plan/spec. Vẫn tuân steering và `references/code-criteria.md` khi viết code.
3. **Là bug, CR nhỏ, hoặc tính năng mới nhỏ** — không chạm bất kỳ "Tiêu chí phân loại tính năng mới" bên dưới, và CR ≤ ~30% logic chức năng hiện có? → **Quick Flow** (`quick-flow.md`). Chọn luôn sub-flow tại đây:
   - Bug / lỗi / crash / behavior sai → luồng **fixbug** (`templates/fixbug.md`)
   - Thay đổi chức năng đã có, scope thực tế ≤ ~30% → luồng **cr** (`templates/cr.md`)
   - Tính năng mới nhỏ, chưa có spec, không chạm 9 tiêu chí → luồng **plan** (`templates/plan.md`)
4. **Còn lại** (chạm bất kỳ tiêu chí phân loại tính năng mới, hoặc CR > ~30%, hoặc scope lớn) → **Spec Flow** (`spec-flow.md`).

**Nếu không chắc chắn giữa hai nhánh liền kề:** chọn nhánh nặng hơn, hoặc hỏi người dùng một câu ngắn.

> Sub-flow (`fixbug` / `cr` / `plan`) và quyết định escalate lên Spec Flow được chốt tại đây — sau khi đã chạy "Các bước tiền đề" để có phạm vi thực tế. Khi vào `quick-flow.md`, luồng đã được xác định; flow file chỉ lo soạn plan → duyệt → triển khai.

### Tiêu chí Light change (→ Vibe code)

Đánh giá theo bản chất thay đổi và rủi ro thực chất. Chỉ áp dụng Vibe code khi thỏa **cả hai** nhóm dưới đây.

**Bản chất thay đổi** (thay đổi thuộc loại thấp rủi ro):
- Chỉnh sửa text/copy, label, message, string literal không ảnh hưởng logic
- Config đơn lẻ, env var, constant không liên quan đến flow
- Rename thuần túy không thay đổi behavior
- Format/style, import order, linting auto-fix
- Thêm log hoặc comment giải thích, không đổi logic
- Hàm helper nhỏ isolated (< ~20 dòng), không có side effect

**Phạm vi ảnh hưởng** (không có rủi ro lan rộng):
- Không có thay đổi DB (schema, migration, query mới)
- Không có thay đổi API/interface public (endpoint, contract, event)
- Không ảnh hưởng luồng nghiệp vụ hiện có
- Không ảnh hưởng cross-module hoặc cross-service
- Phạm vi thay đổi ≤ 2 file và diff có nghĩa ≤ ~20 dòng (không tính blank line, import, format)

Nếu có bất kỳ điểm nào không thỏa → **không** phải light change → chuyển xuống Quick Flow (hoặc Spec Flow).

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

> **Khi áp dụng:** Ngay khi nhận yêu cầu — xác định scale trước khi bắt đầu soạn bất cứ thứ gì. Scale quyết định độ sâu của steering và spec cần tạo.

| Mức | Dấu hiệu | Steering | Spec |
| --- | --- | --- | --- |
| Small | Copy/UI/config/validation, không đổi data model/API/flow | Cập nhật nếu liên quan | Requirements ngắn; design tối giản hoặc bỏ nếu user xác nhận; 1–3 tasks |
| Medium | Thêm/sửa một flow hoặc một UI/API, ít module | Nên có | Requirements + design, chỉ sections liên quan |
| Large | Đổi schema, nhiều module, auth/security, integration, migration | Phải có | Full pipeline: requirements → design → tasks với checkpoint |

Không tạo section, task group, schema, API, test plan, hoặc migration nếu không có bằng chứng từ brief, requirements đã approved, design đã approved, hoặc steering.

---

## Các bước tiền đề

> **Khi áp dụng:** Trước khi bước vào bất kỳ bước nào của flow cụ thể. Với yêu cầu code/feature/bug/CR, các bước tiền đề dưới đây **chạy trước khi chốt điều hướng** — chúng cung cấp phạm vi thực tế cần để đánh giá "Tiêu chí Light change" và "Tiêu chí phân loại tính năng mới" (SKILL.md § Điều hướng flow). Route tạm thời từ lời người dùng, rồi làm rõ + khám phá để xác nhận Vibe code / Quick Flow / Spec Flow.

### Steering Flow

**1. Làm rõ ý định**

Xác định rõ mục tiêu trước khi đọc dự án: tạo mới toàn bộ steering hay chỉ cập nhật một file? Điều gì kích hoạt yêu cầu (refactor lớn, onboarding AI mới, quyết định kiến trúc mới)? Nếu chưa rõ, hỏi tối đa 2–3 câu ngắn.

→ Sau đó thực hiện **Phase 0 — Discovery** trong `steering-flow.md` để khám phá dự án.

---

### Spec Flow & Quick Flow

> Áp dụng cho cả ba nhánh code cấp feature/task: **Spec Flow**, **Quick Flow**, và **Vibe code**. Hai bước dưới đây là điều kiện để chốt điều hướng — chưa làm rõ + khám phá thì chưa đủ thông tin phân loại. Vibe code yêu cầu mức tối thiểu (đủ để xác nhận đúng là light change); Quick Flow chạy hai bước này ngay sau Bước 0 (trước khi xác nhận luồng — xem `quick-flow.md`); Spec Flow đi sâu hơn theo từng artifact.

**1. Làm rõ yêu cầu**

Khi brief thiếu context tối thiểu — persona/actor chính, stack/component liên quan, ràng buộc lớn (nghiệp vụ, hiệu năng, bảo mật) — đặt tối đa 3–5 câu hỏi ngắn để bổ sung (Quick Flow: hỏi một lượt). Nếu người dùng không có thêm thông tin, nêu rõ giả định sẽ dùng trong `Introduction` của draft đầu tiên (Spec Flow) hoặc phần đầu file plan (Quick Flow).

**2. Khám phá ngữ cảnh**

Đọc file/module liên quan trước khi soạn spec/plan hoặc viết code:

1. Xác định file/module sẽ bị sửa hoặc mở rộng (dựa trên yêu cầu và steering) — đồng thời ước lượng **phạm vi ảnh hưởng thực tế** (số file, diff, có chạm DB/API/business flow/cross-module không) để phân loại flow.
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

Chỉ tiến sang bước tiếp theo khi người dùng **xác nhận rõ ràng** artifact hiện tại. Không suy diễn "đã đồng ý ngầm". Chỉ dùng artifact trước làm input khi file đó có `Status: Approved` hoặc người dùng xác nhận rõ trong chat.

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
