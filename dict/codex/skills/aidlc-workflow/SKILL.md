---
name: aidlc-workflow
version: 2.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Quy trình aidlc hợp nhất: steering cấp dự án (context/steering/) và spec cấp
  tính năng (context/specs/). Tự động route đến đúng flow dựa trên ý định người
  dùng. Steering tạo product.md, tech.md, structure.md hướng dẫn AI toàn dự án.
  Spec tạo requirements.md, design.md, tasks.md cho triển khai tính năng. Dùng
  khi người dùng muốn tạo/cập nhật steering hoặc spec, khởi tạo dự án, quản lý
  hướng dẫn AI, hoặc triển khai tính năng.
---

# aidlc workflow (steering + spec)

## Tổng quan

Skill này quản lý hai flow bổ sung cho nhau trong cùng một pipeline:

```
context/
├── steering/                  # Project-level contract
│   ├── product.md             # Kiến thức domain & nghiệp vụ
│   ├── tech.md                # Tech stack & tiêu chuẩn coding
│   └── structure.md           # Kiến trúc & cấu trúc thư mục
└── specs/<feature-slug>/      # Feature-level decision records
    ├── requirements.md        # Cái gì & tại sao
    ├── design.md              # Làm thế nào
    └── tasks.md               # Theo thứ tự nào
```

**Pipeline tự nhiên:** steering → requirements → design → tasks → triển khai.

---

## Điều hướng flow

| Ý định người dùng | Flow | Tham chiếu |
| --- | --- | --- |
| Tạo/cập nhật `context/steering/`, `product.md`, `tech.md`, `structure.md`, quy tắc toàn dự án, glossary, kiến trúc | **Steering Flow** | `steering-flow.md` |
| Tạo/cập nhật `context/specs/`, `requirements.md`, `design.md`, `tasks.md`, triển khai feature tasks | **Spec Flow** | `spec-flow.md` |
| Cả hai trong cùng một yêu cầu | Steering trước (khi project contract thiếu/không rõ), sau đó Spec | Cả hai file |
| Thay đổi nhỏ (copy/UI text/config/validation) không yêu cầu spec | Hỏi có cần spec không; nếu không, làm luôn | — |

---

## Khái niệm chung

### Boundary Contract (Steering ↔ Spec)

Steering là **project-level contract**; spec là **feature-level decision record**. Không để steering chứa thiết kế chi tiết của feature, và không để spec ghi đè quy ước toàn dự án nếu chưa được người dùng xác nhận.

| Nội dung | Steering (`context/steering/`) | Spec (`context/specs/<feature-slug>/`) |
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
- **Upstream document (SRS/Basic Design):** Khi `requirements.md` được tạo từ tài liệu đã approved/ổn định/ID cố định (SRS từ skill `aidlc-srs`, Basic Design), mỗi requirement dùng dòng `**Rules:**` trỏ tới ID tài liệu gốc (VD: `SRS:FR-03`, `SRS:BR-002`, `SRS:VAL-01`). Nội dung đã đặc tả đủ logic/case ở tài liệu gốc thì **không viết lại** vào acceptance criteria — chỉ reference; acceptance criteria chỉ bổ sung phần tài liệu gốc chưa nói. Input dạng ticket/note chưa qua review thì bỏ hẳn dòng `Rules` — viết acceptance criteria đầy đủ như thường. Chi tiết xem blockquote đầu `templates/requirements.md`.
- Mỗi file có section `Open Questions`; ghi `Không có.` khi đã rõ.
- Mỗi file mở đầu bằng hướng dẫn agent trong blockquote.
- Mỗi file phải có **YAML frontmatter** ở đầu file (trước title):

  ```markdown
  ---
  name: {tên output, kebab-case}
  version: {version từ template}
  description: {Tóm tắt 1 câu}
  based-on: {Đường dẫn tài liệu / URL}
  author: {username}
  created-at: {YYYY-MM-DD}
  reviewer:
  reviewed-at:
  ---

  # {Tên file}
  ```

  - **name**: tên output, format kebab-case, theo pattern có sẵn trong template (ví dụ: `requirements-user-auth`, `design-payment-flow`)
  - **version**: xử lý theo case:
    - **Tạo mới (create):** kế thừa nguyên giá trị `version` từ template tại thời điểm sinh (giúp truy vết template version nào đã được dùng). Không tự thay đổi.
    - **Cập nhật (update):** tăng version theo quy tắc semver tại mục [Output Versioning](#output-versioning). Version chỉ tăng, không giảm.
  - **description**: mô tả ngắn 1 câu phạm vi/mục đích output cụ thể này — không lặp lại nội dung section đầu tiên trong file (ví dụ: "Requirements cho chức năng đăng ký tài khoản")
  - **based-on**: đường dẫn đến tài liệu nguồn hoặc URL liên quan. Nếu user viết yêu cầu trực tiếp trong prompt → dùng giá trị `user prompt`
  - **author**: tên user, xác định theo thứ tự ưu tiên:
    1. `git config user.name` (nếu có trong workspace)
    2. OS username (`whoami` / `$USER`)
    3. Tên user từ context/prompt của AI assistant (fallback cuối)
  - **created-at**: ngày tạo file, AI tự điền theo ngày hiện tại (format `YYYY-MM-DD`)
  - **reviewer**: để trống, reviewer sẽ tự điền tên
  - **reviewed-at**: để trống, reviewer sẽ tự điền ngày review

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

### Quy trình gate

Sau khi hoàn thành draft (file steering hoặc artifact spec), trước khi trình người dùng để duyệt:

1. **Self-Review** — Model soạn thảo đọc lại output theo checklist:
   - Nội dung có tôn trọng Boundary Contract không?
   - Tất cả ID có ổn định và truy vết được không?
   - Có giả định không được hỗ trợ (nội dung không có bằng chứng từ brief/steering/code) không?
   - Ngôn ngữ có nhất quán với glossary `product.md` không?
   - Có placeholder trống hoặc template artifact còn sót không?

2. **Cross-Model Review** — Paste draft vào model AI khác (hoặc session mới) với prompt template sau:

   ```text
   Bạn là QA reviewer cho một AIDLC artifact. Hãy review [loại artifact] sau
   so với [steering/requirements/design] được cung cấp.

   Kiểm tra:
   - Mâu thuẫn logic hoặc contradictions
   - Edge case hoặc error path bị thiếu
   - Trôi dạt thuật ngữ so với glossary
   - Over-engineering hoặc under-specification
   - Vi phạm boundary (nội dung feature trong steering, hoặc nội dung project trong spec)
   - Lỗ hổng truy vết (ID không được reference, rule mồ côi)

   Trả về danh sách đánh số các vấn đề với mức độ (BLOCKER / MAJOR / MINOR).
   Nếu không tìm thấy vấn đề, ghi "Không phát hiện vấn đề."

   === ARTIFACT ===
   [paste draft]

   === THAM CHIẾU ===
   [paste steering hoặc upstream spec]
   ```

3. **Giải quyết** — Fix BLOCKER và MAJOR trước khi trình người dùng. MINOR ghi vào `Open Questions` hoặc fix inline.

4. **Công bố** — Khi trình artifact cho người dùng, ghi ngắn:
   - Cross-model review đã được thực hiện hay chưa
   - Số lượng issues tìm thấy và đã giải quyết
   - MINOR issues nào chuyển sang Open Questions

### Gợi ý ghép cặp model

| Model soạn thảo | Model review gợi ý | Ưu điểm |
| --- | --- | --- |
| Claude | GPT-4o / Gemini | Reasoning pattern khác, bắt assumption khác |
| GPT-4o | Claude / Gemini | Mạnh về kiểm tra tính nhất quán logic |
| Gemini | Claude / GPT-4o | Tốt trong phát hiện over-engineering |
| Bất kỳ model | Cùng model, session mới | Loại bỏ context bias từ phiên soạn thảo |

### Phương án nhẹ (single-model)

Nếu cross-model review không khả thi, dùng **session mới** của cùng model với review prompt ở trên. Vẫn loại bỏ được context bias tích lũy trong quá trình soạn thảo.

---

## Templates

### Steering templates (trong `templates/`)

- `product.md` → `context/steering/product.md`
- `tech.md` → `context/steering/tech.md`
- `structure.md` → `context/steering/structure.md`

### Spec templates (trong `templates/`)

- `requirements.md` → `context/specs/<slug>/requirements.md`
- `design.md` → `context/specs/<slug>/design.md`
- `tasks.md` → `context/specs/<slug>/tasks.md`

### Output Versioning

Mỗi file output có trường `version` trong YAML frontmatter, tuân thủ Semantic Versioning (semver):

```
version: MAJOR.MINOR.PATCH
```

**Xử lý `version` theo case:**

- **Tạo mới (create):** kế thừa nguyên giá trị `version` từ template tại thời điểm sinh (giúp truy vết template version nào đã được dùng). Không tự thay đổi.
- **Cập nhật (update) file output đã tồn tại:** tăng `version` trong frontmatter theo mức độ thay đổi nội dung:

| Loại thay đổi | Tăng | Ví dụ |
| --- | --- | --- |
| Sửa lỗi chính tả, typo, formatting nhỏ | **Patch** (`x.y.Z`) | `1.0.0` → `1.0.1` |
| Thêm/sửa section, thay đổi logic hướng dẫn, thêm tính năng mới | **Minor** (`x.Y.0`) | `1.0.1` → `1.1.0` |
| Thay đổi cấu trúc lớn, đổi format output, breaking change khiến file cũ không tương thích | **Major** (`X.0.0`) | `1.1.0` → `2.0.0` |

- Version chỉ tăng, không giảm.

---

## Checklist nhanh

### Soạn thảo Steering

- [ ] Đã discovery repo trước khi soạn hoặc cập nhật.
- [ ] `context/steering/` chứa `product.md`, `tech.md`, `structure.md`.
- [ ] Các section required đã điền; section optional không áp dụng đã bỏ.
- [ ] Boundary đúng; global rules dùng `GBR-XXX`.
- [ ] Không chứa endpoint/DTO/schema/acceptance criteria EARS hoặc rule chỉ của feature.
- [ ] Không còn placeholder hoặc comment template.
- [ ] Cổng chất lượng cross-model đã áp dụng (nếu complexity yêu cầu).
- [ ] Người dùng xác nhận trước khi sang file tiếp theo.

### Bảo trì Steering

- [ ] Phạm vi thay đổi đã phân loại (nhỏ vs. lớn).
- [ ] Chỉ cập nhật sections liên quan; dialect hiện có được giữ.
- [ ] Người dùng xác nhận trước khi xóa nội dung steering.
- [ ] Tính nhất quán đã kiểm tra giữa `product.md`, `tech.md`, `structure.md`.
- [ ] Cổng chất lượng đã áp dụng cho thay đổi lớn.

### Soạn thảo Spec

- [ ] Requirements đánh số `Requirement N` và kiểm tra được; mỗi requirement theo đúng thứ tự Rules (nếu có upstream) → User Story → Acceptance Criteria. Criteria viết theo EARS dạng list đánh số (không bọc code block), component gọi tên theo Glossary. `GBR-XXX` chỉ reference global rules.
- [ ] `requirements.md` không chứa schema/endpoint contract/component tree — những nội dung đó thuộc `design.md`.
- [ ] Nếu có Upstream document (SRS/Basic Design) đã approved: dùng `**Rules:**` trỏ ID tài liệu gốc, không rewrite lại logic/case đã đặc tả đủ ở đó. Không có upstream thì bỏ hẳn dòng `Rules`.
- [ ] Design truy vết đến requirements/GBR; tasks sắp thứ tự và truy vết.
- [ ] Độ sâu phù hợp complexity; không sinh section/task không có bằng chứng.
- [ ] Không còn placeholder/comment template; output cuối không chứa `[path/to/file]`, `[Điền ...]`, `[Tên ...]`, `[command]`, hoặc `<!-- ... -->`.
- [ ] Cổng chất lượng cross-model đã áp dụng (nếu complexity yêu cầu).
- [ ] Người dùng xác nhận trước mỗi artifact tiếp theo.

### Triển khai Spec

- [ ] Đã đọc và tuân theo steering.
- [ ] Đã tham khảo requirements và design; `tasks.md` điều phối thứ tự.
- [ ] Checkbox được cập nhật; xác minh tại checkpoint/cuối đã chạy.
- [ ] **Quality Gate:** Đã tự check code theo `references/code-checklist.md`; mọi mục pass trước khi báo hoàn thành (xem `spec-flow.md` § Quality Gate).
