---
name: aidlc-srs
version: 1.4.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Tạo tài liệu SRS (Software Requirements Specification) cho từng màn hình hoặc
  chức năng cụ thể. Skill này kích hoạt khi cần viết SRS, đặc tả chức năng,
  mô tả màn hình, functional requirements, hoặc software specification.
  SRS được tạo theo template chuẩn hóa, áp dụng cho mọi domain.
---

# aidlc-srs (tạo SRS cho từng màn hình / chức năng)

## Mục đích

Tạo tài liệu SRS mô tả chi tiết **một màn hình hoặc một chức năng cụ thể** — không phải cho toàn bộ hệ thống. Output tuân theo template chuẩn tại `templates/srs.md`.

## Phạm vi

- **Đầu vào:** URD, mockup/wireframe, user story, ticket, hoặc mô tả nghiệp vụ từ user.
- **Đầu ra:** File SRS markdown cho 1 màn hình/chức năng, lưu tại vị trí user chỉ định.
- **Đơn vị:** Mỗi lần chạy skill = 1 file SRS cho 1 màn hình/chức năng.

## Flow Files bổ trợ

Skill này có 3 flow files hỗ trợ chuyên sâu, **đọc khi cần**:

| File | Mục đích | Kích hoạt khi |
|------|----------|---------------|
| `./elicit-flow.md` | Kỹ thuật elicitation + context ledger cho STEP 0-1 | **Luôn đọc** — enrich STEP 0 và STEP 1 |
| `./data-model-flow.md` | Mô hình hóa dữ liệu chi tiết | MH có ≥ 3 entities phức tạp, có state machine, hoặc user yêu cầu |
| `./nfr-flow.md` | Viết NFR chi tiết với metric | Domain yêu cầu compliance, MH critical path, hoặc user yêu cầu |

**Quy tắc sử dụng:**
- `elicit-flow.md` luôn áp dụng — là phần mở rộng bắt buộc của STEP 0 + STEP 1
- `data-model-flow.md` và `nfr-flow.md` là tùy chọn — chỉ kích hoạt khi đáp ứng điều kiện trigger

## Vị trí lưu output

```
docs/srs/{spec-name}/
└── srs.md
```

- Thư mục `docs/srs/{spec-name}/` nằm ở **workspace root**. Tạo nếu chưa tồn tại.
- `{spec-name}` = slug kebab-case của tên màn hình/chức năng (VD: `login-screen`, `payment-transfer`).

## Xuất DOCX

Khi user yêu cầu output định dạng `.doc` hoặc `.docx`:

1. Hoàn thành workflow SRS bình thường (tạo file `srs.md` trước).
2. Chạy script export:

```bash
python3 <skill-dir>/scripts/generate_doc.py docs/srs/{spec-name}/srs.md [output.docx]
```

- `<skill-dir>` = đường dẫn đến thư mục skill `aidlc-srs` (chứa file SKILL.md này).
- Nếu không chỉ định `output.docx`, file docx sẽ được tạo cùng thư mục với file `.md` (VD: `docs/srs/{spec-name}/srs.docx`).
- Script yêu cầu package `python-docx`. Nếu chưa có → chạy `pip install python-docx` trước.

## Đánh dấu UI Component ID vào Wireframe

Khi user cung cấp file wireframe, skill **tự động xử lý** — không hỏi xác nhận:

1. **HTML:** AI inject `data-component-id` → chạy `mark_component_ids.py` → **chỉ copy file `{name}_marked.html`** vào `docs/srs/{spec-name}/`. File HTML gốc không copy.
2. **Định dạng khác:** Copy file gốc vào `docs/srs/{spec-name}/`, hiển thị thông báo hướng dẫn đánh dấu thủ công.
3. **`Reference / Image`** trong mục Wireframe luôn trỏ tới file đã copy, theo đúng cú pháp markdown:
   - Ảnh (png, jpg, gif, svg, webp): `![Desc](filename.ext)`
   - HTML: `[{name}_marked.html]({name}_marked.html)`
   - Định dạng khác (pdf…): `[filename.ext](filename.ext)`

### HTML wireframe — Quy trình tự động (AI agent thực hiện toàn bộ)

**Bước 1 — Xác định và đánh số UI Component ID trước:**

Trước khi inject vào HTML, AI phải hoàn tất danh sách UI Components trong SRS với ID đã gán đầy đủ. Quy tắc đánh số:
- Duyệt wireframe **từ trên xuống dưới, trái sang phải** (document order).
- Gán `UI-NN` tuần tự liên tục — không bỏ số, không quay lại gán số cũ.
- Chỉ gán 1 lượt duy nhất; **không bổ sung ID sau khi đã gán xong danh sách**.

**Bước 2 — Inject `data-component-id` vào HTML gốc:**

AI đọc file HTML tại vị trí gốc (`{original-wireframe-path}/{wireframe}.html`), thêm thuộc tính `data-component-id="UI-NN"` vào đúng element tương ứng, rồi **ghi đè lên chính file gốc** — dựa trên label, loại control, vị trí, và ngữ cảnh HTML. **Không copy file gốc vào `docs/srs/{spec-name}/`.**

Ví dụ kết quả sau khi AI inject:

```html
<input  data-component-id="UI-01" type="email" placeholder="Email" />
<button data-component-id="UI-05">Đăng ký</button>
<div    data-component-id="UI-03" class="avatar">...</div>
```

**Bước 3 — Chạy marking script:**

Script nhận file gốc (đã được inject ở bước 2) làm input, output thẳng vào `docs/srs/{spec-name}/`:

```bash
python3 <skill-dir>/scripts/mark_component_ids.py \
  {original-wireframe-path}/{wireframe}.html \
  docs/srs/{spec-name}/{wireframe}_marked.html
```

- Script tìm tất cả element có `data-component-id`, thêm nhãn (chữ đỏ, nền trắng, box-shadow, border-radius tròn, position absolute phía trên element).
- Kết quả: **chỉ file `{wireframe}_marked.html`** tồn tại trong `docs/srs/{spec-name}/`. File gốc không được copy vào đây.
- `Reference / Image` trỏ tới `{wireframe}_marked.html`.
- Yêu cầu: `pip install beautifulsoup4`

### Wireframe dạng khác (IMAGE, Figma, PDF…)

Copy file vào output dir, sau đó hiển thị thông báo:

> ⚠️ **Wireframe không phải HTML — cần đánh dấu thủ công**
>
> Vui lòng đánh dấu UI Component ID trực tiếp vào wireframe:
> - **Figma:** Dùng annotation hoặc sticky note, ghi `UI-NN` lên component tương ứng.
> - **IMAGE:** Dùng công cụ chỉnh sửa ảnh (Preview, Canva, Photoshop…) để thêm text label `UI-NN`.
> - **PDF:** Dùng Adobe Acrobat hoặc công cụ PDF comment để thêm annotation `UI-NN`.

---

## Template

Sử dụng template tại `./templates/srs.md`  (đường dẫn tương đối từ SKILL.md) trong thư mục skill này.

### Frontmatter

Khi tạo file output, thay thế các placeholder trong frontmatter:

| Placeholder | Giá trị |
|-------------|---------|
| `{tên ..., kebab-case}` trong `name:` | Tên output, format kebab-case, theo pattern có sẵn trong template (ví dụ: `srs-login-screen`) |
| `{Tóm tắt 1 câu ...}` trong `description:` | Mô tả ngắn 1 câu phạm vi/mục đích output cụ thể này (ví dụ: "SRS đặc tả chức năng đăng nhập hệ thống") |
| `{Đường dẫn tài liệu / URL}` trong `based-on:` | Đường dẫn file input hoặc URL tài liệu nguồn |
| `{username}` trong `author:` | Xác định theo thứ tự: `git config user.name` → OS username (`whoami` / `$USER`) → tên từ context |
| `{YYYY-MM-DD}` trong `created-at:` | Ngày hiện tại (format `YYYY-MM-DD`) |
| `version:` | **Tạo mới (create):** kế thừa nguyên giá trị `version` từ template tại thời điểm sinh (giúp truy vết template version nào đã được dùng). Không tự thay đổi. **Cập nhật (update):** tăng version theo Semantic Versioning — Patch (`x.y.Z`): sửa lỗi chính tả, typo, formatting nhỏ; Minor (`x.Y.0`): thêm/sửa mục, thay đổi logic, thêm section mới; Major (`X.0.0`): thay đổi cấu trúc lớn, đổi format output, breaking change. Version chỉ tăng, không giảm. |
| `reviewer:` / `reviewed-at:` | Giữ trống (reviewer sẽ tự điền) |

---

## Tự động xác định mode — KHÔNG HỎI user

Khi skill được kích hoạt, **tự động** xác định mode dựa trên trạng thái file system:

1. Xác định `{spec-name}` (slug kebab-case) từ tên màn hình/chức năng.
2. Kiểm tra thư mục `docs/srs/{spec-name}/` có tồn tại không.
   - Nếu **chưa tồn tại** → Mode **Tạo mới** → bắt đầu workflow 4 bước (STEP 0 → STEP 3)
   - Nếu **đã tồn tại** (có file `srs.md` hoặc variant) → Mode **Edit** → chuyển sang Mode Edit (xem cuối file)

KHÔNG HỎI user "tạo mới hay sửa". Tự detect. Nếu user yêu cầu rõ ràng mode cụ thể (VD: "tạo lại từ đầu") → ưu tiên theo yêu cầu user.

---

## Red Flags — DỪNG NGAY nếu vi phạm

Nếu bạn đang làm BẤT KỲ điều nào dưới đây → **DỪNG. Quay lại bước đã bỏ.**

- Hỏi user "tạo mới hay sửa SRS" — phải tự detect bằng cách kiểm tra `docs/srs/{spec-name}/` có tồn tại chưa
- Viết SRS content mà chưa qua STEP 0 + STEP 1 (chưa xác định tên MH/chức năng, chưa brainstorm)
- Hỏi user về domain hoặc scope — 2 mục này luôn tự xác định bằng detect/default/assumption, không hỏi
- Hỏi user từng điểm chưa rõ ở STEP 1 thay vì đưa vào Open Questions — chỉ hỏi khi input thiếu đến mức không thể suy luận bất kỳ business logic nào
- Bỏ qua brainstorm vì "input đã đủ rõ"
- Tự điền thông tin user chưa cung cấp mà không đánh dấu `[ASSUMPTION]`
- Viết FR chỉ có 1 dòng mô tả, không có Main Flow numbered steps
- Viết BR/NFR mơ hồ không có điều kiện cụ thể hoặc metric
- Bỏ qua error/alternative path cho FR
- UI Component không có Behavior trỏ về FR-ID
- Validation không có Error Message ID
- Output không khớp cấu trúc 7 mục của template
- Dùng banned phrases (anti-slop) mà không thay thế bằng mô tả cụ thể
- Gộp nhiều màn hình/chức năng vào 1 file SRS
- Bỏ qua mục 7 (Open Questions) khi còn điểm chưa rõ
- Ghi đè file SRS cũ mà không thông báo user (khi Mode Edit, phải ghi rõ đang update bản nào)
- Viết FR chứa implementation detail (tên framework, "dùng React", "query MySQL", "gọi hàm X")
- UI field có range/limit nhưng không có validation tương ứng trong mục Validations
- Gộp nhiều sub-element (VD: thumbnail, title, date) vào Value của 1 UI-NN thay vì tạo UI-NN riêng cho từng element có Desc/Format/Behavior riêng
- Field Format chứa CSS/visual style (màu sắc, padding, border-radius...) — Format chỉ dùng cho data format, style ghi vào Note
- BR hoặc FR không có Source (không biết requirement từ đâu ra)
- `Reference / Image` của Wireframe không phải markdown link/image trỏ tới file đã copy trong `docs/srs/{spec-name}/` — phải copy trước, reference sau
- Wireframe HTML được cung cấp nhưng AI không tự inject `data-component-id` và không chạy `mark_component_ids.py`
- Copy file wireframe HTML gốc vào `docs/srs/{spec-name}/` — chỉ `{wireframe}_marked.html` được phép tồn tại ở đó
- UI Component ID không liên tục (VD: UI-13 → UI-17 → UI-14) — phải gán tuần tự từ trên xuống dưới, 1 lượt duy nhất, trước khi inject vào HTML

---

## Workflow — 4 bước

```
STEP 0 ──→ STEP 1 ──→ STEP 2 ──→ STEP 3
  │           │           │           │
GATE 0     GATE 1     GATE 2     GATE 3
(context)  (under-    (content   (output
            standing)  quality)   quality)
```

---

### STEP 0: Nhận input & Xác định context

> **BẮT BUỘC.** Không được chuyển sang STEP 1 khi tên màn hình/chức năng chưa xác định.
> **Nguyên tắc:** Chỉ hỏi user khi thực sự cần (tên MH/chức năng không xác định được). Domain và scope tự xác định bằng detect/default/assumption — không hỏi.
> **Tham chiếu:** Đọc `./elicit-flow.md` Phase 1 để thực hiện context extraction có cấu trúc.

1. Đọc tài liệu input (URD, mockup, user story, ticket...).
2. **Phân loại mức độ input** (theo elicit-flow Phase 1.1):
   - Rich / Medium / Lean / Insufficient → quyết định mức suy luận phù hợp.
3. **Tên màn hình / chức năng:**
   - Nếu xác định được rõ từ input → dùng luôn, chỉ cần thông báo cho user, không cần hỏi xác nhận.
   - Nếu **không** xác định được (input không cho biết tên, hoặc quá mơ hồ để suy luận) → đây là **câu hỏi DUY NHẤT** bắt buộc phải hỏi trước khi tiếp tục.
4. **Domain:**
   - Cố gắng detect domain từ input (finance, healthcare, retail, education, logistics, agriculture, automotive, government, productivity).
   - Nếu detect được → thông báo: "Tôi nhận diện domain là [X], áp dụng NFR defaults tương ứng." (chỉ thông báo, KHÔNG hỏi xác nhận)
   - Nếu **không** detect được hoặc không khớp domain nào trong danh sách → **tự động dùng domain `general`**. KHÔNG HỎI user về domain trong bất kỳ trường hợp nào.
5. **Scope — System Boundary (simplified):**
   - Suy luận ranh giới (bắt đầu/kết thúc chức năng) từ input.
   - Xác định rõ: **trong scope** (MH này đặc tả) vs **ngoài scope** (chỉ tương tác, ghi `[CROSS-REF]`).
   - Nếu rõ → dùng luôn. Nếu có điểm mơ hồ → đánh dấu `[ASSUMPTION]`, đưa vào mục Open Questions (STEP 2 mục 7) để user review sau. KHÔNG hỏi user ở bước này.
6. **Khởi tạo Context Ledger** (theo elicit-flow Phase 1.2):
   - Tạo bảng trace: Source → Decision → Target IDs → Status → Risk
   - Mỗi quyết định requirements (BR, FR, UI, VAL) ghi 1 row
   - Ledger dùng nội bộ, feed thông tin trace vào field `Source` của BR/FR trong SRS output

**GATE 0:** Tên MH/chức năng đã xác định (rõ từ input, hoặc user đã trả lời câu hỏi duy nhất ở bước 3). Domain dùng kết quả detect hoặc default `general`. Scope dùng suy luận/assumption. Context ledger đã khởi tạo. → Không cần chờ user confirm domain/scope trước khi tiếp tục.

---

### STEP 1: Brainstorm & Clarify

> **BẮT BUỘC.** Không được skip bước phân tích này dù input "có vẻ đủ rõ". Nhưng KHÔNG hỏi user từng điểm chưa rõ — tự suy luận và đưa vào Open Questions.
> **Tham chiếu:** Đọc `./elicit-flow.md` Phase 2 để thực hiện structured analysis.

1. **Actor Classification** (theo elicit-flow Phase 2.1):
   - Liệt kê mọi actor: Primary / Secondary / External system / Timer
   - Ghi vai trò cụ thể của actor với MH này
   - Source traceability cho mỗi actor

2. **Entity & Data Identification** (theo elicit-flow Phase 2.2):
   - Xác định entities mà MH xử lý
   - Ghi thuộc tính chính + CRUD behavior
   - **Nếu entities phức tạp (≥ 3, có state machine):** kích hoạt `./data-model-flow.md`

3. **Uncertainty Classification** (theo elicit-flow Phase 2.3):
   - Phân loại mọi điểm chưa rõ: `assumption` / `provisional` / `missing`
   - `assumption` → AI có cơ sở suy luận → `[ASSUMPTION]` trong SRS + OQ
   - `provisional` → dùng giá trị default → `[PROVISIONAL]` trong SRS + OQ
   - `missing` → không đủ data → placeholder `Missing - OI-###` + OQ bắt buộc

4. **Glossary Building** (theo elicit-flow Phase 2.4):
   - Xây dựng glossary nghiệp vụ (thuật ngữ đặc thù MH/chức năng)
   - Feed trực tiếp vào mục 1.3 Definitions của SRS

5. **Cập nhật Context Ledger:**
   - Bổ sung rows mới từ kết quả phân tích
   - Verify mỗi mục SRS sẽ viết có ≥ 1 row trong ledger

6. **Pre-generation Checklist** (theo elicit-flow Phase 3):
   - Verify đủ điều kiện để chuyển sang STEP 2
   - Nếu thiếu → bổ sung bằng suy luận + đánh dấu

7. **Ngoại lệ hiếm:** Nếu input thiếu đến mức không thể suy luận được bất kỳ business logic nào (VD: chỉ có 1 câu mô tả chung, không mockup, không flow) → có thể hỏi user để lấy thêm thông tin. Đây là ngoại lệ, không phải hành vi default.

**GATE 1:** Actors, entities, glossary đã được xác định (qua phân tích trực tiếp hoặc assumption). Context ledger đầy đủ. Uncertainty đã phân loại. Pre-generation checklist passed. Không cần chờ user confirm từng điểm trước khi generate — mọi assumption/provisional sẽ được liệt kê trong Open Questions ở STEP 2.

---

### STEP 2: Generate SRS

> **BẮT BUỘC.** Output PHẢI khớp cấu trúc template. Template = CONTRACT. Nếu output ≠ template structure → chưa hoàn thành.

Đọc template `./templates/srs.md` → generate nội dung theo đúng cấu trúc 7 mục:

#### Mục 1 — Overview
- Product Perspective: MH này nằm ở đâu trong hệ thống?
- Product Functions: liệt kê tên chức năng (không chi tiết)
- Definitions: glossary từ Step 1
- Navigation: URL, menu path, screen flow
- Access Control: authentication + authorization
- References: link đến tài liệu liên quan

#### Mục 2 — Business Rules
- Mỗi rule có ID (`BR-NNN`), Rule description, Note
- Rule phải **testable** — có điều kiện cụ thể, đo được
- Tham chiếu từ input + brainstorm
- **Source:** ghi rõ nguồn gốc rule (URD mục X, ticket #Y, user request, hoặc `[ASSUMPTION]`)

#### Mục 3 — UI Specification
- **Wireframe:** WF-NN, desc, version. Copy file wireframe vào `docs/srs/{spec-name}/` ngay khi viết mục này. HTML → AI tự inject `data-component-id` vào từng element rồi chạy `mark_component_ids.py` (không hỏi). `Reference / Image` phải là markdown link/image trỏ tới file đã copy: ảnh dùng `![Desc](file.ext)`, định dạng khác dùng `[file.ext](file.ext)`.
- **UI Components:** UI-NN với đủ: Label, Value, Control type, Format, Behavior (→ FR-ID), Note
  - **Granularity:** Mỗi sub-element của một component phức tạp (card, list item, row...) cần có UI-NN riêng nếu element đó có Desc, Format, hoặc Behavior riêng biệt. Không gộp nhiều sub-element vào cùng 1 UI-NN.
  - **Format:** Chỉ mô tả format **dữ liệu** — cách giá trị hiển thị (VD: `YYYY/MM/DD HH:MM ~`, `#,###.##`, `X days`). Để trống nếu không có format đặc biệt. **Không** ghi CSS, visual style, padding, border, màu sắc vào field này — những thứ đó thuộc về Note.
- **Validations:** VAL-NN với đủ: UI Components, Trigger, Condition, Error Message (→ ERR-ID), Note
- **Error Messages:** ERR-NNN với Message + Note

#### Mục 4 — Functional Requirements
- FR-NN với: Trigger, Main Flow (numbered steps), Note
- Main Flow tham chiếu BR-ID khi liên quan
- Mỗi FR phải có ít nhất 1 alternative/error path HOẶC ghi rõ "Không có ngoại lệ"
- UI Component Behavior (UI-NN) phải trỏ về FR-ID tương ứng
- **Source:** ghi rõ nguồn gốc requirement (URD mục X, ticket #Y, user request, hoặc `[ASSUMPTION]`)
- **WHAT not HOW:** FR mô tả hành vi hệ thống (system shall...), KHÔNG chứa implementation detail (tên framework, algorithm cụ thể, database engine, tên library). Nếu tech constraint là bắt buộc → ghi trong Note, không trong Main Flow.

#### Mục 5 — Non-functional Requirements (optional)
- Chỉ viết khi có yêu cầu cụ thể hoặc domain bắt buộc
- Nếu domain detected → đọc `./references/domains/{domain}.md` → inject relevant items với tag `[DOMAIN-DEFAULT]`
- **Nếu MH thuộc critical path hoặc domain yêu cầu compliance đặc biệt:** kích hoạt `./nfr-flow.md` để viết NFR chi tiết với metric
- Mỗi NFR phải có metric cụ thể (ms, %, lần...)
- NFR không có metric → **không viết vào mục 5**, chuyển thành OQ
- Categories: Performance, Security, Logging & Auditing, Monitoring & Alerting, Availability, Compatibility
- Ẩn category nếu không có nội dung

#### Mục 6 — Appendix
- Luôn có mục này. Không có nội dung thì để trống.

#### Mục 7 — Open Questions
- Danh sách câu hỏi chưa được giải đáp + đề xuất cần user xác nhận.
- Mỗi item có: ID (`OQ-NN`), nội dung câu hỏi/đề xuất, tham chiếu mục liên quan (BR-xx, FR-xx, UI-xx...).
- **Field names luôn dùng tiếng Anh:** `Question / Proposal`, `Related to`, `Answer`.
- **Nguồn Open Questions:**
  - Thông tin thiếu từ input mà AI không thể suy luận
  - `[ASSUMPTION]` cần user xác nhận
  - Đề xuất cải thiện UX, logic, hoặc edge case mà AI phát hiện
  - NFR chưa có metric cụ thể
  - Business rule mơ hồ cần stakeholder clarify
- SRS **không được coi là hoàn chỉnh** khi còn Open Questions chưa được giải đáp.
- Khi user trả lời → cập nhật nội dung SRS tương ứng + xóa hoặc đánh dấu OQ đã resolved.

**GATE 2:** Content quality checklist passed (xem phần Quality Gates bên dưới).

---

### STEP 3: Verify & Review

> **BẮT BUỘC.** Không được trình output cho user khi chưa pass tất cả checks. Nếu có issue → fix trước.

Chạy Output Quality Gate (tiêu chí 13–19):

1. **Template match** — output khớp đúng 7 mục?
2. **Không còn placeholder** — không `[TODO]`, `«...»`, `[TBD]`?
3. **Cross-ref integrity** — mọi ID tham chiếu đều tồn tại?
4. **Readability** — bảng không quá rộng, câu không quá 40 từ?
5. **Domain compliance** — nếu domain yêu cầu, có đủ NFR bắt buộc?
6. **Anti-slop** — không cụm từ generic AI?
7. **Open Questions populated** — mọi assumption và điểm chưa rõ có OQ-item?

Nếu có issues → fix → chạy lại check.
Nếu PASS → trình output cho user.

**GATE 3:** User approved.

---

## Quality Gates — Chi tiết

### Nhóm 1: Input Quality Gate (GATE 0 + GATE 1)

| # | Tiêu chí |
|---|----------|
| 1 | **Tên MH/chức năng xác định** — rõ từ input, hoặc user đã trả lời câu hỏi duy nhất khi không suy luận được |
| 2 | **Domain đã xác định** — bằng detect từ input hoặc default `general`, không hỏi user |
| 3 | **Input đã đọc kỹ** — URD/mockup/wireframe đã phân tích, điểm mơ hồ được liệt kê |
| 4 | **Assumption đánh dấu rõ** — Mọi giả định (bao gồm scope) chưa xác nhận gắn tag `[ASSUMPTION]` và có mặt trong Open Questions |
| 5 | **Glossary nghiệp vụ có sẵn** — Thuật ngữ domain được định nghĩa trước khi viết |

### Nhóm 2: Content Quality Gate (GATE 2)

| # | Tiêu chí |
|---|----------|
| 5 | **Mỗi UI Component có đủ:** Label, Control type, Value source, Behavior (→ FR-ID) |
| 5a | **Granularity:** Sub-element của card/list item có Desc/Format/Behavior riêng → phải là UI-NN riêng, không gộp vào Value của component cha |
| 5b | **Format đúng nghĩa:** Format chỉ chứa format dữ liệu (VD: `YYYY/MM/DD HH:MM ~`), không chứa CSS/visual style — style ghi vào Note |
| 6 | **Mỗi Validation có đủ:** Trigger, Condition, Error Message ID |
| 7 | **Mỗi FR có:** Trigger + Main Flow (numbered steps), tham chiếu BR khi cần |
| 8 | **Business Rule testable** — có điều kiện cụ thể, không dùng từ mơ hồ |
| 9 | **Cross-reference nhất quán** — FR↔BR, VAL↔ERR, UI Behavior↔FR |
| 10 | **ID format nhất quán** — BR-NNN, WF-NN, UI-NN, VAL-NN, ERR-NNN, FR-NN, PERF-NN, SEC-NN, LOG-NN, MON-NN, AVL-NN, CMP-NN |
| 11 | **Error handling đầy đủ** — Mỗi FR có alternative/error path hoặc ghi "Không có ngoại lệ" |
| 12 | **NFR có metric cụ thể** — Mỗi NFR có con số đo được (ms, %, lần...) |
| 12a | **Open Questions đầy đủ** — Mọi `[ASSUMPTION]` và điểm chưa rõ phải có OQ tương ứng |
| 12b | **Source traceability** — Mỗi BR và FR phải có field Source ghi rõ nguồn gốc (URD, ticket, user request, hoặc `[ASSUMPTION]`) |
| 12c | **WHAT not HOW** — FR/BR mô tả hành vi hệ thống, không chứa implementation detail (tên framework, algorithm, DB engine, library) |

### Nhóm 3: Output Quality Gate (GATE 3)

| # | Tiêu chí |
|---|----------|
| 13 | **Template match** — Output khớp đúng cấu trúc 7 mục (Overview → BR → UI → FR → NFR → Appendix → Open Questions) |
| 14 | **Không còn placeholder** — Không `[TODO]`, `«...»`, `[TBD]` trong output cuối |
| 15 | **Cross-ref integrity** — Mọi ID tham chiếu đều tồn tại, không ID "mồ côi" |
| 16 | **Readability** — Bảng không scroll ngang. Câu không quá 40 từ |
| 17 | **Domain compliance** — Nếu domain yêu cầu, có đủ NFR bắt buộc |
| 18 | **Anti-slop** — Không cụm từ generic AI. Mỗi câu mang thông tin cụ thể |
| 19 | **Open Questions populated** — Mọi `[ASSUMPTION]` và điểm chưa rõ có OQ tương ứng trong mục 7 |

---

## Anti-slop — Banned Phrases

Không sử dụng các cụm từ sau trong SRS output:

- "nhằm đảm bảo", "nhằm mục đích"
- "tối ưu hóa trải nghiệm"
- "nâng cao hiệu quả"
- "đảm bảo tính bảo mật"
- "hệ thống sẽ xử lý một cách hợp lý"
- "nhanh chóng", "kịp thời" (không có metric)
- "phù hợp", "tương ứng" (không chỉ rõ với cái gì)
- "ensure seamless", "leverage", "robust", "scalable" (không có metric)

**Thay thế bằng:** mô tả cụ thể hành vi, điều kiện, con số.

---

## Domain Knowledge — Cơ chế inject

Khi domain được detect ở STEP 0:

1. Đọc file `./references/domains/{domain}.md`
2. Inject các NFR/BR mặc định vào output với tag `[DOMAIN-DEFAULT]`
3. User review → keep / remove / edit các mục `[DOMAIN-DEFAULT]`

Domain files có sẵn trong `./references/domains/`:

| Domain | File | Nội dung |
|--------|------|----------|
| General | `general.md` | Defaults chung: logging, availability, security baseline |
| Finance | `finance.md` | PCI-DSS, SOX, AML, audit trail, transaction atomicity |
| Healthcare | `healthcare.md` | HIPAA, PHI handling, consent, audit logging |
| Retail | `retail.md` | PCI, inventory, POS, consumer data, checkout performance |
| Education | `education.md` | FERPA, COPPA, accessibility, student data |
| Logistics | `logistics.md` | DOT, ISO 28000, tracking, dangerous goods, chain of custody |
| Agriculture | `agriculture.md` | EUDR, GlobalGAP, offline-first, GPS farm data, traceability |
| Automotive | `automotive.md` | OBD-II, VIN, workshop ops, photo evidence, e-invoicing |
| Government | `government.md` | FISMA, NIST, FedRAMP, zero trust, Section 508, data sovereignty |
| Productivity | `productivity.md` | Local-first, WCAG 2.2 AA, privacy-tiered AI, offline operation |

---

## Requirement Language — Convention

| Từ | Ý nghĩa | Ví dụ |
|----|----------|-------|
| **phải** / **shall** | Bắt buộc | "Hệ thống phải hiển thị thông báo lỗi ERR-001" |
| **nên** / **should** | Khuyến nghị | "Hệ thống nên cache kết quả trong 5 phút" |
| **có thể** / **may** | Tùy chọn | "Hệ thống có thể hỗ trợ dark mode" |

Không dùng từ mơ hồ: "nhanh", "hiệu quả", "thân thiện", "hợp lý", "phù hợp".

---

## ID Convention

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

---

## Quy tắc bổ sung

1. **Không gen SRS từ 1 câu mơ hồ.** Nếu input quá ít để suy luận bất kỳ business logic nào → hỏi clarification ở STEP 1 (ngoại lệ hiếm). Nếu input đủ để suy luận → tự suy luận + đánh dấu `[ASSUMPTION]` + đưa vào Open Questions, không hỏi.
2. **Assumption phải transparent.** Mọi `[ASSUMPTION]` phải giải thích lý do giả định.
3. **Mỗi lần chạy = 1 MH/chức năng.** Không gộp nhiều MH vào 1 file SRS.
4. **Versioning file output:** Nếu file `docs/srs/{spec-name}/srs.md` đã tồn tại → tự động chuyển sang Mode Edit (update nội dung hiện có). Không hỏi user. Nếu user yêu cầu rõ ràng "tạo lại từ đầu" → overwrite.
5. **Cross-reference giữa các SRS:** Khi tham chiếu MH/chức năng khác → ghi `[CROSS-REF: {tên MH}]`.

---

## Anti-rationalization — Các lý do biện hộ KHÔNG ĐƯỢC chấp nhận

| Lý do biện hộ | Thực tế |
|----------------|---------|
| "Input đã rõ, không cần brainstorm" | Brainstorm phát hiện gap mà đọc lướt bỏ sót. LUÔN thực hiện STEP 1. |
| "Chức năng đơn giản nên không cần error path" | Mọi FR đều có thể fail. Ghi rõ "Không có ngoại lệ" nếu thực sự không có. |
| "User muốn nhanh, skip bước verify" | Skip verify = lỗi phát hiện muộn = sửa tốn gấp đôi. KHÔNG skip STEP 3. |
| "NFR không cần metric vì chưa có benchmark" | Ghi con số estimate + đưa vào Open Questions để user confirm. Không bỏ trống. |
| "Chỉ 1 field thay đổi, không cần check cross-ref" | 1 field thay đổi có thể ảnh hưởng VAL, FR, ERR. LUÔN check cross-ref. |
| "Template quá chi tiết cho feature này" | Template = CONTRACT. Output PHẢI khớp cấu trúc. Mục không áp dụng thì ghi N/A. |
| "Tôi tự suy luận được, không cần hỏi user" | Suy luận = assumption. PHẢI đánh dấu `[ASSUMPTION]` + đưa vào Open Questions. |
| "Domain chung nên không cần NFR" | General domain vẫn có defaults (logging, availability, security). Đọc `general.md`. |
| "Ghi tên API endpoint cụ thể trong FR cho rõ" | FR mô tả WHAT (hành vi), không HOW (implementation). API path để trong Note hoặc tech spec riêng. |
| "Requirement này ai cũng biết, không cần ghi source" | Không có source = không audit được. LUÔN ghi nguồn gốc. |

---

## Ví dụ — Good vs Bad

### Business Rule

❌ **Bad:**
```
### BR-001
- **Rule:** Hệ thống phải xử lý đăng nhập một cách an toàn và hợp lý
- **Note:**
```

✅ **Good:**
```
### BR-001
- **Rule:** Nếu user nhập sai mật khẩu 5 lần liên tiếp → khóa tài khoản 30 phút. Đếm reset khi đăng nhập thành công.
- **Source:** URD mục 3.2 "Security Requirements"
- **Note:** Áp dụng cho cả login form và API authentication.
```

### Functional Requirement

❌ **Bad:**
```
### FR-01
- **Trigger:** User submit form
- **Main Flow:** Hệ thống xử lý dữ liệu và trả kết quả
- **Alternative / Error:** Không có ngoại lệ
- **Note:**
```

✅ **Good:**
```
### FR-01
- **Trigger:** User click nút "Đăng ký" (UI-05)
- **Main Flow:**
  1. Validate tất cả field theo VAL-01 → VAL-04
  2. Gửi request tạo tài khoản với payload: email, password (hashed), full_name
  3. Nếu tạo thành công → hiển thị màn hình "Đăng ký thành công"
  4. Gửi email xác nhận đến email đã đăng ký (theo BR-003)
- **Alternative / Error:**
  - Email đã tồn tại → hiển thị ERR-002
  - Server error → hiển thị ERR-003, log error (LOG-01)
  - Network timeout > 10s → hiển thị ERR-004, cho phép retry
- **Source:** URD mục 2.1 "User Registration"
- **Note:** Password hash: bcrypt, cost factor = 12 (tech constraint bắt buộc từ security team)
```

### UI Component

❌ **Bad — field Format chứa CSS style, và gộp nhiều sub-element vào 1 UI-NN:**
```
### UI-16
- **Desc:** List item trong Coming Next
- **Label:** N/A
- **Value:** album_cover_url (64×64px), date_time (format "YYYY/MM/DD HH:MM ~"), party_title
- **Control type:** list item (tappable)
- **Format:** Card nền trắng, bo góc 12px, border gray-200, shadow-sm, padding 8px, thumbnail 64×64px bên trái
- **Behavior:** FR-05 (tap → xem chi tiết party)
- **Note:** Date format hiển thị đầy đủ ngày tháng năm theo wireframe.
```

✅ **Good — container + sub-element tách riêng, Format chỉ là data format:**
```
### UI-16
- **Desc:** Card item trong danh sách Coming Next — container tappable chứa thông tin party
- **Label:** N/A
- **Value:** N/A (container)
- **Control type:** list item (tappable)
- **Format:**
- **Behavior:** FR-05 (tap → xem chi tiết party)
- **Note:** Nền trắng, bo góc 12px, border gray-200, shadow-sm, padding 8px

### UI-17
- **Desc:** Ảnh bìa album của party, hiển thị bên trái card
- **Label:** N/A
- **Value:** album_cover_url
- **Control type:** image
- **Format:**
- **Behavior:** N/A
- **Note:** Kích thước hiển thị 64×64px, object-fit cover

### UI-18
- **Desc:** Tiêu đề party
- **Label:** N/A
- **Value:** party_title
- **Control type:** text
- **Format:**
- **Behavior:** N/A
- **Note:**

### UI-19
- **Desc:** Ngày và giờ tổ chức party
- **Label:** N/A
- **Value:** date_time
- **Control type:** text
- **Format:** YYYY/MM/DD HH:MM ~
- **Behavior:** N/A
- **Note:**
```

✅ **Good — input đơn:**
```
### UI-01
- **Desc:** Ô nhập địa chỉ email đăng ký
- **Label:** Email
- **Value:** Trống khi load. Giá trị do user nhập. Nếu từ invite link → pre-fill từ query param `?email=`
- **Control type:** input (type="email")
- **Format:** RFC 5322 email format
- **Behavior:** FR-01 (submit form đăng ký). On blur → VAL-01 (validate format)
- **Note:** Autofocus khi page load
```

### NFR

❌ **Bad:**
```
### PERF-01
- **Scenario:** Hệ thống phải nhanh
- **Requirement:** Phản hồi kịp thời
- **Note:**
```

✅ **Good:**
```
### PERF-01
- **Scenario:** User submit form đăng ký (FR-01) trong giờ cao điểm (100 concurrent users)
- **Requirement:** API response time ≤ 500ms tại P95. UI feedback (loading indicator) hiển thị trong ≤ 100ms sau click.
- **Note:** Đo trên production environment, không tính network latency client-side.
```

---

## Mode Edit — Sửa SRS đã có

Khi skill detect `docs/srs/{spec-name}/srs.md` đã tồn tại, hoặc user yêu cầu sửa/cập nhật SRS:

### Quy trình Edit

1. **Đọc SRS hiện tại** — load file `docs/srs/{spec-name}/srs.md`
2. **Xác định scope sửa** — từ yêu cầu user hoặc từ input mới (URD thay đổi, mockup mới...), tự xác định phần nào cần cập nhật. Nếu user chỉ rõ phần cần sửa → ưu tiên theo đó. Nếu không → so sánh input mới với SRS hiện tại để tìm diff.
3. **Phân tích impact:**
   - Sửa BR → check FR nào tham chiếu BR đó → có cần update FR không?
   - Sửa UI → check VAL và FR liên quan
   - Sửa FR → check UI Behavior trỏ đến FR đó
   - Thêm/xóa field → update UI + VAL + ERR tương ứng
4. **Thực hiện sửa** — chỉ sửa phần liên quan, giữ nguyên phần không đổi
5. **Verify cross-ref** — sau khi sửa, chạy lại check cross-ref integrity
6. **Báo cáo changes** — liệt kê: mục đã sửa, mục bị ảnh hưởng, mục cần user review

### Quy tắc Edit

- **Update trực tiếp** file hiện tại (overwrite in-place). Không tạo version mới trừ khi user yêu cầu rõ ràng.
- **KHÔNG sửa mục không liên quan** — chỉ touch phần trong scope.
- **PHẢI check impact** — 1 thay đổi có thể cascade sang nhiều mục.
- **PHẢI update Open Questions** — nếu sửa tạo ra điểm chưa rõ mới → thêm OQ.
- **PHẢI giữ nguyên ID** — không đổi ID của item existing. Thêm mới → tiếp tục numbering.
