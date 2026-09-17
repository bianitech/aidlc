# SRS Flow — Workflow tạo và cập nhật SRS

> File này chứa toàn bộ quy trình SRS. Được đọc bởi `SKILL.md` khi routing vào SRS mode.

---

## Nguyên tắc cốt lõi — SRS là đặc tả sản phẩm có luồng đọc

**Invariant xuyên suốt toàn bộ SRS:**

> SRS mô tả WHAT sản phẩm cung cấp cho người dùng và HOW người dùng trải nghiệm nó.
> Source / Technical Appendix mới mô tả WHERE/WHY trong code để phục vụ traceability.

**SRS không phải tập hợp các bảng độc lập.** SRS là một đặc tả sản phẩm có luồng giải thích từ nhu cầu kinh doanh đến trải nghiệm người dùng và hành vi hệ thống. Người đọc phải có thể theo dõi một yêu cầu từ Customer Request → Scope → Product Function → BR → UI → FR mà không cần quay lại nhiều section.

### Luồng đọc chuẩn

SRS tổ chức theo mạch từ tổng quan đến chi tiết, cho phép người đọc trả lời câu hỏi theo thứ tự tự nhiên:

```
Customer Request        ← Khách hàng muốn gì?
      ↓
Scope / Impact          ← Ảnh hưởng đến đâu?
      ↓
Main Product Functions  ← Chức năng chính là gì?
      ↓
Supporting Information  ← Cách truy cập và điều kiện nền?
(Navigation, Auth, Definitions...)
      ↓
Business Rules          ← Quy tắc nghiệp vụ nào chi phối?
      ↓
UI Specification        ← UI thể hiện ra sao?
      ↓
Functional Requirements ← Hệ thống xử lý thế nào?
      ↓
Additional Notes / NFR / Open Questions
```

### Phân vùng nội dung bắt buộc

**User-facing sections** — Rule / Main Flow / Behavior / Value / Desc / Note / Expected Result / Acceptance Criteria / Definitions
→ Chỉ mô tả product behavior, business meaning và thông tin người dùng cần hiểu.

**Traceability sections** — Source / Code Reference / Technical Appendix / Message Catalog / Resource Mapping
→ Có thể chứa code reference, resource key, API name, implementation detail phục vụ developer.

**Quy tắc bắt buộc:** Tham chiếu code chỉ được xuất hiện trong field `Source` và phụ lục kỹ thuật. Mọi field user-facing khác phải sạch khỏi implementation detail.

### Quy tắc chuyển đổi khi reverse-engineering

Khi lấy thông tin từ source code, quy trình nội bộ bắt buộc:

```
implementation → behavior → user-facing requirement
```

Không được copy trực tiếp:

| Implementation detail | Chuyển thành |
|----------------------|--------------|
| Tên class / method / biến / constant | Behavior hoặc kết quả người dùng quan sát |
| Enum / state nội bộ (`ON_AIR`, `ACTIVE`...) | Nhãn/trạng thái hiển thị thực tế trên UI |
| Tên field dữ liệu (`userId`, `roomName`...) | Ý nghĩa dữ liệu (Mã người dùng, Tên phòng) |
| Thuật ngữ kỹ thuật (`debounce`, `FIFO`, `cache`...) | Hành vi quan sát được ("chỉ xử lý sau khi dừng thao tác") |
| Giá trị cấu hình (`afterglowBuffer`, timeout...) | Giá trị thực tế nếu ảnh hưởng behavior ("10 phút") |
| Tên analytics event / API endpoint / config key | Mục đích nghiệp vụ, hoặc bỏ qua |

**8 bước khi viết requirement từ source code:**

1. Đọc implementation → xác định behavior thực tế (không giả định)
2. Xác định điều kiện kích hoạt behavior đó
3. Xác định kết quả người dùng quan sát được
4. Loại bỏ toàn bộ implementation detail
5. Viết requirement bằng ngôn ngữ user-facing
6. Đưa class/method reference vào field `Source`
7. Kiểm tra lại: mọi field ngoài `Source` không còn code terminology
8. Nếu behavior không xác định được từ code → đánh dấu `[PROVISIONAL]` + OQ, không tự bịa

### Kiểm tra "người dùng có hiểu không?"

Trước khi đưa thông tin vào user-facing field, tự hỏi:

> "Một người dùng bình thường có hiểu câu này không?"
> "Người dùng có nhìn thấy, biết đến hoặc có thể suy ra khái niệm này từ sản phẩm không?"

Nếu không → chuyển thành behavior/kết quả người dùng quan sát, hoặc loại bỏ nếu không cần thiết.

---

## Phạm vi

- **Đầu vào:** URD, mockup/wireframe, user story, ticket, hoặc mô tả nghiệp vụ từ user.
- **Đầu ra:** File `docs/specs/{spec-name}/SRS.md` cho 1 màn hình/chức năng.
- **Đơn vị:** Mỗi lần chạy = 1 file SRS cho 1 màn hình/chức năng.

## Flow Files bổ trợ

Skill này có 3 flow files hỗ trợ chuyên sâu, **đọc khi cần**:

| File | Mục đích | Kích hoạt khi |
|------|----------|---------------|
| `./references/srs-extended-flows/elicit-flow.md` | Kỹ thuật elicitation + context ledger cho STEP 0-1 | **Luôn đọc** — enrich STEP 0 và STEP 1 |
| `./references/srs-extended-flows/data-model-flow.md` | Mô hình hóa dữ liệu chi tiết | MH có ≥ 3 entities phức tạp, có state machine, hoặc user yêu cầu |
| `./references/srs-extended-flows/nfr-flow.md` | Viết NFR chi tiết với metric | Domain yêu cầu compliance, MH critical path, hoặc user yêu cầu |

**Quy tắc sử dụng:**
- `elicit-flow.md` luôn áp dụng — là phần mở rộng bắt buộc của STEP 0 + STEP 1
- `data-model-flow.md` và `nfr-flow.md` là tùy chọn — chỉ kích hoạt khi đáp ứng điều kiện trigger

---

## Template

Sử dụng template tại `./templates/SRS.md` (đường dẫn tương đối từ SKILL.md) trong thư mục skill này.

### Frontmatter

Khi tạo file output, thay thế các placeholder trong frontmatter:

| Placeholder | Giá trị |
|-------------|---------|
| `{tên ..., kebab-case}` trong `name:` | Tên output, format kebab-case, theo pattern có sẵn trong template (ví dụ: `srs-login-screen`) |
| `{Tóm tắt 1 câu ...}` trong `description:` | Mô tả ngắn 1 câu phạm vi/mục đích output cụ thể này |
| `{Đường dẫn tài liệu / URL}` trong `based-on:` | Đường dẫn file input hoặc URL tài liệu nguồn |
| `{username}` trong `author:` | Xác định theo thứ tự: `git config user.name` → OS username (`whoami` / `$USER`) → tên từ context |
| `{YYYY-MM-DD}` trong `created-at:` | Ngày hiện tại (format `YYYY-MM-DD`) |
| `version:` | **Tạo mới:** kế thừa nguyên giá trị `version` từ template. **Cập nhật:** tăng theo Semantic Versioning — Patch: typo/formatting; Minor: thêm/sửa mục; Major: thay đổi cấu trúc lớn. |
| `reviewer:` / `reviewed-at:` | Giữ trống (reviewer sẽ tự điền) |

---

## Tự động xác định mode — KHÔNG HỎI user

Khi SRS mode được kích hoạt, **tự động** xác định create vs edit:

1. Xác định `{spec-name}` (slug kebab-case) từ tên màn hình/chức năng.
2. Kiểm tra thư mục `docs/specs/{spec-name}/` có file `SRS.md` không.
   - Nếu **chưa có** → Mode **Tạo mới** → bắt đầu workflow 5 bước (STEP 0 → STEP 4)
   - Nếu **đã có** → **⚠️ EDIT MODE — DỪNG. Đọc ngay section "Mode Edit — Sửa SRS đã có" ở cuối file. Không tiếp tục workflow 5 bước.**

KHÔNG HỎI user "tạo mới hay sửa". Tự detect. Nếu user yêu cầu rõ ràng (VD: "tạo lại từ đầu") → ưu tiên theo yêu cầu user.

---

## Red Flags — DỪNG NGAY nếu vi phạm

Nếu bạn đang làm BẤT KỲ điều nào dưới đây → **DỪNG. Quay lại bước đã bỏ.**

**A — Quy trình:**
- Hỏi user "tạo mới hay sửa SRS" — phải tự detect bằng cách kiểm tra file system
- Viết SRS content mà chưa qua STEP 0 + STEP 1
- Hỏi user về domain hoặc scope — tự xác định bằng detect/default/assumption
- Hỏi user từng điểm chưa rõ ở STEP 1 thay vì đưa vào Open Questions
- Bỏ qua brainstorm vì "input đã đủ rõ"
- Tạo BR trước khi thực hiện Requirement Consolidation (STEP 1B)
- Bỏ qua STEP 2 — SRS Flow Design — và viết SRS trực tiếp từ STEP 1

**B — Nội dung:**
- Tự điền thông tin user chưa cung cấp mà không đánh dấu `[ASSUMPTION]`
- Viết FR chỉ có 1 dòng mô tả, không có Main Flow numbered steps
- Viết BR/NFR mơ hồ không có điều kiện cụ thể hoặc metric
- Bỏ qua error/alternative path cho FR
- UI Component không có Behavior trỏ về FR-ID
- Validation không có Error Message ID
- Output không khớp cấu trúc 8 mục của template
- Dùng banned phrases (anti-slop) mà không thay thế bằng mô tả cụ thể
- Gộp nhiều màn hình/chức năng vào 1 file SRS
- Bỏ qua mục 7 (Open Questions) khi còn điểm chưa rõ
- Ghi đè file SRS cũ mà không thông báo user
- Viết FR chứa implementation detail (tên framework, "dùng React", "query MySQL", "gọi hàm X")
- UI field có range/limit nhưng không có validation tương ứng trong mục Validations
- Gộp nhiều sub-element (VD: thumbnail, title, date) vào Value của 1 UI-NN thay vì tạo UI-NN riêng cho từng element có Desc/Format/Behavior riêng
- Field Format chứa CSS/visual style (màu sắc, padding, border-radius...) — Format chỉ dùng cho data format
- BR hoặc FR không có Source
- User-facing field (Rule, Behavior, Desc, Value, Note, Main Flow) chứa tên class/method/biến/constant/enum/state nội bộ, tên API/service, config key, hoặc implementation mechanism
- Value mô tả bằng tên field kỹ thuật (`userId`, `roomName`, `artistName`...) thay vì ý nghĩa nghiệp vụ (Mã người dùng, Tên phòng, Tên nghệ sĩ)
- Enum/state nội bộ được dùng như business term trong requirement (VD: state = `ON_AIR`) thay vì nhãn/trạng thái người dùng thực sự thấy (VD: "đang phát sóng")
- Giá trị timeout/threshold/limit ảnh hưởng đến behavior người dùng nhưng mô tả bằng tên biến thay vì giá trị thực tế
- NFR chứa metric nội bộ người dùng không cảm nhận được (VD: "timer chạy mỗi 200ms", "audience count cập nhật mỗi 60 giây")
- Platform difference mô tả cách implementation khác nhau thay vì trải nghiệm người dùng khác nhau
- Code reference xuất hiện trong field ngoài Source (trong Main Flow, Rule, Behavior, Desc, Value...)
- Mô tả kèm theo ID (ERR-NNN, MSG-xxx...) dùng tên internal enum/constant thay vì ngôn ngữ user-facing (VD: `NOT_PREMIUM_USER` thay vì "Tài khoản không đáp ứng yêu cầu Premium")
- Text hiển thị trên UI bị thay bằng tên resource key (VD: `STATUS_ON_AIR` thay vì "NOW ON AIR")
- Security/logging/analytics mô tả bằng implementation mechanism thay vì mục đích nghiệp vụ
- Phần tử có trong wireframe nhưng chưa implement được giải thích bằng implementation gap ("code bị comment-out") thay vì trạng thái thực tế ("không hiển thị ở phase này")
- Biến implementation detail thành requirement mà không có bằng chứng behavior thực tế
- BR gắn chặt với một event/UI/FR/flow đơn lẻ, hoặc tạo ra chỉ để có mã reference
- BR liệt kê toàn bộ case chi tiết hoặc chứa trigger/event cụ thể của FR
- **BR tách thành nhiều BR chỉ vì có nhiều option, trạng thái hoặc case của cùng một yêu cầu nghiệp vụ**
- **Không thực hiện Requirement Grouping (STEP 1B) trước khi tạo BR**
- **Lặp lại một requirement ở nhiều section thay vì đặt vào đúng section và tham chiếu**
- **Đặt thông tin hỗ trợ (navigation, auth, definitions) vào BR hoặc FR**
- **Đặt FR chi tiết vào mục Product Functions thay vì chỉ liệt kê chức năng cấp cao**
- FR chỉ ghi "xử lý theo BR-xxx" mà không mô tả case và hành vi cụ thể
- Definitions chứa business logic, FR, điều kiện xử lý hoặc validation rule thay vì định nghĩa thuật ngữ
- Definitions tự ý thay thế, dịch hoặc đổi tên keyword từ input không có cơ sở rõ ràng
- Screen Flow mô tả UI interaction bên trong màn hình (click button, chọn dropdown, nhập dữ liệu) thay vì navigation giữa screens/pages
- Screen Flow duplicate nội dung thuộc UI > Behavior

**C — File & ID:**
- `Reference / Image` của Wireframe không phải markdown link/image trỏ tới file đã copy trong `docs/specs/{spec-name}/wireframes/`
- Wireframe HTML được cung cấp nhưng AI không tự inject `data-component-id` và không chạy `mark_component_ids.py`
- Copy file wireframe HTML gốc vào `docs/specs/{spec-name}/wireframes/` — chỉ `{wireframe}_marked.html` được phép tồn tại ở đó
- UI Component ID không liên tục — phải gán tuần tự từ trên xuống dưới, 1 lượt duy nhất
- Xóa requirement/item có ID mà không cập nhật cross-reference trỏ tới ID đó — không để lại ID "mồ côi"

---

## Đánh dấu UI Component ID vào Wireframe

Khi user cung cấp file wireframe, skill **tự động xử lý** — không hỏi xác nhận:

1. **HTML:** AI inject `data-component-id` → chạy `mark_component_ids.py` → **chỉ copy file `{name}_marked.html`** vào `docs/specs/{spec-name}/wireframes/`. File HTML gốc không copy.
2. **Định dạng khác:** Copy file gốc vào `docs/specs/{spec-name}/wireframes/`, hiển thị thông báo hướng dẫn đánh dấu thủ công.
3. **`Reference / Image`** trong mục Wireframe luôn trỏ tới file đã copy, theo đúng cú pháp markdown:
   - Ảnh (png, jpg, gif, svg, webp): `![Desc](wireframes/filename.ext)`
   - HTML: `[{name}_marked.html](wireframes/{name}_marked.html)`
   - Định dạng khác (pdf…): `[filename.ext](wireframes/filename.ext)`

### HTML wireframe — Quy trình tự động

**Bước 1 — Xác định và đánh số UI Component ID trước:**

Trước khi inject vào HTML, AI phải hoàn tất danh sách UI Components trong SRS với ID đã gán đầy đủ. Quy tắc:
- Duyệt wireframe **từ trên xuống dưới, trái sang phải** (document order).
- Gán `UI-NN` tuần tự liên tục — không bỏ số, không quay lại gán số cũ.
- Chỉ gán 1 lượt duy nhất; **không bổ sung ID sau khi đã gán xong danh sách**.

**Bước 2 — Inject `data-component-id` vào HTML gốc:**

AI đọc file HTML tại vị trí gốc, thêm thuộc tính `data-component-id="UI-NN"` vào đúng element tương ứng, rồi **ghi đè lên chính file gốc**. **Không copy file gốc vào `docs/specs/{spec-name}/wireframes/`.**

```html
<input  data-component-id="UI-01" type="email" placeholder="Email" />
<button data-component-id="UI-05">Đăng ký</button>
<div    data-component-id="UI-03" class="avatar">...</div>
```

**Bước 3 — Chạy marking script:**

```bash
python3 <skill-dir>/scripts/mark_component_ids.py \
  {original-wireframe-path}/{wireframe}.html \
  docs/specs/{spec-name}/wireframes/{wireframe}_marked.html
```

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

## Workflow — 5 bước

```
STEP 0 ──→ STEP 1 ──────────────→ STEP 2 ──→ STEP 3 ──→ STEP 4
  │           │                      │           │           │
GATE 0     GATE 1                 GATE 2     GATE 3     GATE 4
(context + (brainstorm +          (outline   (content   (output
 customer    req.consol.)          ready)     quality)   quality)
 req.)
```

---

### STEP 0: Nhận input & Xác định context

> **BẮT BUỘC.** Đọc `./references/srs-extended-flows/elicit-flow.md` Phase 1 để thực hiện context extraction có cấu trúc.

- Đọc và phân loại input (Rich / Medium / Lean / Insufficient — xem elicit-flow Phase 1.1).
- **Tên MH/chức năng:** Suy luận từ input → thông báo cho user. Nếu không xác định được → đây là **câu hỏi DUY NHẤT** được phép hỏi.
- **Domain:** Detect từ input → chỉ thông báo, không hỏi xác nhận. Không detect được → dùng `general`.
- **Scope:** Suy luận ranh giới trong/ngoài scope. Điểm mơ hồ → `[ASSUMPTION]` + OQ. Không hỏi user.
- **Customer Request:** Xác định nhu cầu hoặc thay đổi cốt lõi mà khách hàng yêu cầu. Dùng ngôn ngữ nghiệp vụ — không phải implementation detail.
- **Requirement Candidates:** Tạo danh sách sơ bộ các yêu cầu chính từ input. **Chưa phân loại BR/FR** ở bước này — chỉ liệt kê những gì được yêu cầu.
- **Xung đột nguồn:** Khi source code, wireframe, design và tài liệu mâu thuẫn → xác định source of truth theo context project. Chưa xác định được → ưu tiên behavior có bằng chứng từ nhiều nguồn, đánh dấu `[PROVISIONAL]`, đưa vào OQ. Không tự động ưu tiên source code chỉ vì đang reverse-engineering.
- **Context Ledger:** Khởi tạo bảng trace theo elicit-flow Phase 1.2. Feed vào field `Source` của BR/FR.

**GATE 0:** Tên MH xác định. Domain = detect hoặc `general`. Customer Request rõ. Requirement Candidates có. Scope = suy luận. Ledger khởi tạo.

---

### STEP 1: Brainstorm, Clarify & Requirement Consolidation

> **BẮT BUỘC.** Không skip dù input "đủ rõ". Đọc `./references/srs-extended-flows/elicit-flow.md` Phase 2.

#### 1A — Phân tích có cấu trúc

- **Actors** (Phase 2.1): Phân loại Primary / Secondary / External system / Timer + source traceability.
- **Entities & Data** (Phase 2.2): CRUD behavior cho mỗi entity. Nếu ≥ 3 entities có state machine → kích hoạt `./references/srs-extended-flows/data-model-flow.md`.
- **Uncertainty** (Phase 2.3): Phân loại `assumption` / `provisional` / `missing`. Đánh dấu `[ASSUMPTION]`/`[PROVISIONAL]`. `missing` → placeholder `Missing - OI-###` + OQ bắt buộc.
- **Glossary** (Phase 2.4): Feed trực tiếp vào mục 1.5 Definitions. Viết thuật ngữ theo ngôn ngữ của SRS đang tạo; giữ nguyên text thực tế hiển thị trên UI dù khác ngôn ngữ SRS. Không dịch máy móc nếu khiến thuật ngữ khó hiểu hơn. Một khái niệm nghiệp vụ chỉ dùng một tên duy nhất xuyên suốt tài liệu.
- **Pre-generation Checklist** (Phase 3): Verify đủ điều kiện → bổ sung bằng suy luận nếu thiếu.
- **Ngoại lệ hiếm:** Input không đủ để suy luận bất kỳ business logic nào → được hỏi clarification.

#### 1B — Requirement Consolidation

**Bắt buộc thực hiện trước khi viết BR.** Thu thập và gom nhóm toàn bộ requirement candidates từ STEP 0:

1. Thu thập toàn bộ yêu cầu từ user request, URD, ticket, mockup và các nguồn liên quan.
2. Xác định mục tiêu nghiệp vụ hoặc thay đổi chính của từng yêu cầu.
3. Gom các chi tiết cùng phục vụ một mục tiêu vào cùng một requirement group.
4. Xác định option, trạng thái, case và điều kiện thuộc từng requirement group.
5. Xác định những chi tiết nào cần đặc tả ở FR, UI hoặc Validation.
6. Chỉ tạo requirement group riêng khi đó thực sự là một yêu cầu nghiệp vụ độc lập.

**Output nội bộ (không viết vào SRS):**

| Requirement Group | Main Goal | Included Details | Will go to |
|-------------------|-----------|------------------|------------|
| RG-001 | | (option, case, trạng thái) | FR/UI/Val |

**Nguyên tắc:**
- Nhiều yêu cầu cùng phục vụ một mục tiêu → 1 group → 1 BR.
- Nhiều option/trạng thái của cùng một setting → 1 group, chi tiết xuống FR.
- Chỉ tách group khi có mục tiêu nghiệp vụ khác biệt thực sự.

> Thực hiện nội bộ — không trình bày Requirement Group table cho user. Chuyển ngay STEP 2 sau khi groups xác định.

**GATE 1:** Actors, entities, glossary xác định. Uncertainty phân loại. Requirement Groups có. Không có requirement chính nào bị split thành nhiều groups mà không có lý do. Checklist passed.

---

### STEP 2: SRS Flow Design

**Bắt buộc.** Xây dựng outline SRS trước khi viết nội dung. Mục đích: đảm bảo luồng đọc mạch lạc và không có content nào lặp lại giữa các section.

Tạo outline theo luồng chuẩn:

1. **Customer Request** — Nhu cầu hoặc thay đổi cốt lõi (1-3 câu).
2. **Scope / Impact** — Màn hình/module/data bị ảnh hưởng.
3. **Main Product Functions** — Chức năng cấp cao (không phải case chi tiết).
4. **Supporting Information** — Navigation, auth, definitions cần thiết.
5. **Business Rules (sơ bộ)** — Mỗi Requirement Group → 1 BR dự kiến.
6. **UI Specification (scope)** — Những gì cần đặc tả trên giao diện.
7. **Functional Requirements (sơ bộ)** — Case và flow chính cho mỗi BR.
8. **Notes / NFR / OQ** — Điểm chưa rõ và constraints.

Kiểm tra outline trước khi chuyển sang STEP 3:
- Mỗi Requirement Group có đúng 1 BR dự kiến.
- Không có thông tin nào dự kiến xuất hiện ở nhiều section.
- Luồng Customer Request → BR → FR không có lỗ hổng.

> Thực hiện nội bộ — không trình bày outline cho user. Chuyển ngay STEP 3 sau khi outline hoàn chỉnh.

**GATE 2:** Outline hoàn chỉnh. Traceability map Customer Request → BR → FR sơ bộ đã xây dựng.

---

## Quy tắc Business Rules — Grouping

> Đọc section này trước khi viết bất kỳ BR nào trong STEP 3.

### Đơn vị của một BR

**Một BR tương ứng với một yêu cầu nghiệp vụ chính, một mục tiêu thay đổi hoặc một business capability có ý nghĩa độc lập.**

Không tạo BR mới chỉ vì:
- Có nhiều option của cùng một setting.
- Có nhiều giá trị ON/OFF, Yes/No của cùng một thuộc tính.
- Có nhiều trường hợp xử lý thuộc cùng một yêu cầu.
- Có nhiều trạng thái của cùng một chức năng.
- Có nhiều bước UI để hoàn thành một mục tiêu.
- Có nhiều FR triển khai cùng một yêu cầu.
- Có nhiều điều kiện hoặc nhánh xử lý của một business rule duy nhất.

### Chỉ tạo BR riêng khi

Đáp ứng ít nhất một trong các điều kiện:
- Có mục tiêu nghiệp vụ khác biệt.
- Có chính sách hoặc nguyên tắc nghiệp vụ độc lập.
- Có phạm vi áp dụng độc lập.
- Có thể thay đổi hoặc phê duyệt độc lập.
- Việc gộp vào BR khác làm mất ý nghĩa hoặc gây khó khăn cho traceability.

### Phân biệt BR và FR

| Tiêu chí | BR | FR |
|----------|----|----|
| Mục đích | Yêu cầu nghiệp vụ chính hoặc nguyên tắc nghiệp vụ | Đặc tả chi tiết cách hệ thống đáp ứng yêu cầu |
| Đơn vị | Một business requirement độc lập | Một flow, case hoặc behavior cụ thể |
| Mức độ | Tổng quát, có ý nghĩa và kiểm thử được | Chi tiết, có trigger và các bước xử lý |
| Option ON/OFF | Nằm trong cùng BR nếu thuộc một setting | Có thể tách thành các case trong FR |
| Trigger UI | Không phải trọng tâm | Mô tả rõ |
| Error/Alternative | Không liệt kê toàn bộ case | Mô tả các trường hợp tương ứng |
| Số lượng | Không tăng chỉ vì có nhiều case | Có thể có nhiều FR cho một BR |

### Ví dụ — BR Grouping

**Input:** "Thêm setting Public với 2 option On và Off."

**Không được:**

| ID | Rule | Source | Note |
|----|------|--------|------|
| BR-001 | Thêm setting Public | ... | |
| BR-002 | Public On cho phép... | ... | |
| BR-003 | Public Off không cho phép... | ... | |

**Đúng:**

| ID | Rule | Source | Note |
|----|------|--------|------|
| BR-001 | Người dùng có thể cấu hình chế độ Public với hai lựa chọn On và Off. Hệ thống áp dụng hành vi tương ứng với lựa chọn đã cấu hình. | User request | Các trường hợp On/Off được đặc tả trong FR liên quan. |

**FR làm mịn BR-001 (ví dụ):**
- FR-001: Hiển thị và thay đổi setting Public.
- FR-002: Xử lý khi người dùng chọn On.
- FR-003: Xử lý khi người dùng chọn Off.
- FR-004: Lưu hoặc áp dụng cấu hình Public.

Nhiều FR không có nghĩa là phải nhiều BR.

---

### STEP 3: Generate SRS

> **BẮT BUỘC.** Output PHẢI khớp cấu trúc template. Template = CONTRACT.

Đọc template `./templates/SRS.md` → generate nội dung theo đúng cấu trúc 8 mục:

#### Mục 1 — Overview

**1.1 Customer Request:**
- Mong muốn hoặc thay đổi cốt lõi mà khách hàng yêu cầu.
- Vấn đề hoặc mục tiêu nghiệp vụ cần giải quyết.
- Đối tượng hoặc chức năng bị ảnh hưởng.
- Dùng ngôn ngữ nghiệp vụ, dễ hiểu với người không chuyên kỹ thuật.
- Không biến từng chi tiết UI hoặc từng case xử lý thành customer request riêng.
- **Không lặp lại nội dung này ở mọi section tiếp theo** — chỉ tham chiếu khi thực sự cần.

**1.2 Scope / Impact:**
- Màn hình, chức năng hoặc module bị ảnh hưởng.
- Đối tượng dữ liệu hoặc nhóm người dùng liên quan.
- Chức năng hiện có cần điều chỉnh; chức năng mới cần bổ sung.
- Những nội dung nằm ngoài phạm vi, nếu có.
- Chỉ mô tả phạm vi và tác động, không viết chi tiết xử lý.

**1.3 Product Perspective:**
- MH này nằm ở đâu trong hệ thống? Liên kết với module/hệ thống nào?

**1.4 Product Functions:**
- Liệt kê **chức năng lớn, chính** của màn hình/chức năng.
- Không liệt kê từng case, sub-step hay thao tác riêng lẻ — những chi tiết đó thuộc FR, BR, hoặc UI > Behavior.
- Nếu chỉ có 1 chức năng đã mô tả đầy đủ trong Product Perspective → có thể bỏ mục này.

**1.5 Definitions:**
- Chỉ định nghĩa thuật ngữ, keyword, abbreviation cần giải thích.
- Không đưa business logic, FR, điều kiện xử lý hay validation rule vào Definitions.
- Giữ nguyên keyword từ input — không tự ý thay thế, dịch hoặc đổi tên khi không có cơ sở.
- Chỉ tạo entry khi thực sự cần; không tạo cho từ thông dụng.

**1.6 Navigation:**
- URL (nếu web), menu path.
- **Screen Flow:** chỉ mô tả navigation giữa các màn hình/page — không mô tả UI interaction bên trong màn hình.

**1.7 Access Control:**
- Authentication + authorization. Chỉ mô tả điều kiện truy cập, không lặp lại logic nghiệp vụ chi tiết.

**1.8 References:**
- Link đến tài liệu liên quan.

#### Mục 2 — Business Rules

Render dưới dạng **markdown table**: `ID | Rule | Source | Note`

Quy tắc viết BR (xem section **Quy tắc Business Rules — Grouping** ngay trên):
- Mỗi BR tương ứng với một Requirement Group đã xác định ở STEP 1B.
- BR mô tả **nguyên tắc nghiệp vụ tổng quát** — có thể áp dụng cho nhiều FR/flow.
- BR không chứa case chi tiết, trigger cụ thể hoặc UI event.
- Một BR có thể bao gồm nhiều option, trạng thái và case — chi tiết thuộc FR.
- Source: ghi rõ nguồn gốc (URD mục X, ticket #Y, user request, hoặc `[ASSUMPTION]`).
- Nếu logic chỉ áp dụng cho 1 FR duy nhất → mô tả trong FR, không tạo BR riêng.

#### Mục 3 — UI Specification

- **Wireframe:** `ID | Desc | Version | Format | Reference / Image | Note`
- **UI Components:** `ID | Desc | Label | Value | Control type | Format | Behavior | Note`
  - Granularity: Sub-element có Desc/Format/Behavior riêng → phải là hàng UI-NN riêng.
  - Format: Chỉ mô tả format **dữ liệu**. Không ghi CSS/visual style.
- **Validations:** `ID | UI Components | Trigger | Condition | Error Message | Note`
- **Error Messages:** `ID | Message | Note`

#### Mục 4 — Functional Requirements

Render dưới dạng **markdown table**: `ID | Trigger | Main Flow | Alternative / Error | Source | Note`

- Cột Main Flow dùng `<br>` giữa các bước numbered.
- Main Flow tham chiếu BR-ID khi liên quan.
- Mỗi FR phải có ít nhất 1 alternative/error path HOẶC ghi rõ "Không có ngoại lệ".
- FR làm mịn BR nhưng **không tạo ra bản sao của BR**.
- WHAT not HOW — không chứa implementation detail.

#### Mục 5 — Non-functional Requirements (optional)

- Chỉ viết khi có yêu cầu cụ thể hoặc domain bắt buộc.
- Nếu domain detected → đọc `./references/domains/{domain}.md` → inject với tag `[DOMAIN-DEFAULT]`.
- Critical path hoặc domain compliance → kích hoạt `./references/srs-extended-flows/nfr-flow.md`.
- Mỗi NFR phải có metric cụ thể (ms, %, lần...). NFR không có metric → đưa vào OQ.
- Render: Performance, Security, Logging & Auditing, Monitoring & Alerting, Availability, Compatibility.

#### Mục 6 — Appendix

- Chỉ chứa thông tin bổ sung thực sự cần thiết: supplementary reference, mapping, Technical Appendix.
- **Không lặp lại, diễn giải lại hay copy BR/FR đã đầy đủ trong section chính.**
- Có thể bỏ trống nếu không có nội dung bổ sung phù hợp.

#### Mục 7 — Open Questions

- Danh sách câu hỏi chưa giải đáp + đề xuất cần user xác nhận.
- Mỗi item: `ID | Question / Proposal | Related to | Answer`
- SRS **không được coi là hoàn chỉnh** khi còn Open Questions chưa giải đáp.

**GATE 3:** Content quality checklist passed (xem Quality Gates).

---

### STEP 4: Verify & Review

> **BẮT BUỘC.** Không được trình output cho user khi chưa pass tất cả checks.

Chạy Output Quality Gate:

1. **Template match** — output khớp đúng 8 mục?
2. **Không còn placeholder** — không `[TODO]`, `«...»`, `[TBD]`?
3. **Cross-ref integrity** — mọi ID tham chiếu đều tồn tại?
4. **Readability** — bảng không quá rộng, câu không quá 40 từ?
5. **Domain compliance** — nếu domain yêu cầu, có đủ NFR bắt buộc?
6. **Anti-slop** — không cụm từ generic AI?
7. **Open Questions populated** — mọi assumption và điểm chưa rõ có OQ-item?
8. **User-facing cleanliness** — không còn implementation terminology trong field ngoài Source?
9. **Requirement Grouping** — không có BR nào bị tách không cần thiết?
10. **Content Ownership** — mỗi nội dung ở đúng section, không lặp lại?
11. **Flow Coherence** — người đọc không chuyên kỹ thuật có thể theo dõi từ Customer Request đến FR?

**Flow Coherence Audit — tự hỏi:**
- Người đọc có hiểu khách hàng muốn gì không?
- Có thấy phạm vi ảnh hưởng trước khi đọc chi tiết không?
- Có hiểu chức năng chính trước khi đi vào BR không?
- Có biết cách truy cập chức năng không?
- Có thể theo dõi từ BR đến UI và FR không?
- Có phải quay lại nhiều section để hiểu một yêu cầu đơn giản không?

Nếu có issues → fix → chạy lại check. Nếu PASS → trình output cho user.

**GATE 4:** User approved.

---

## Phân vùng nội dung — Single Source of Truth

Mỗi thông tin phải có một vị trí chính trong SRS. Các section khác chỉ được tham chiếu hoặc sử dụng thông tin đó khi thực sự cần.

**Trước khi viết một nội dung, xác định:** "Đây là thông tin về mục đích, phạm vi, quy tắc nghiệp vụ, giao diện, xử lý, hay thông tin bổ sung?" → Đặt vào đúng section.

### Ma trận phân vùng

| Nội dung | Vị trí chính | Không đặt lặp lại ở |
|----------|--------------|---------------------|
| Mong muốn của khách hàng | 1.1 Customer Request | Mọi BR, UI, FR |
| Phạm vi ảnh hưởng | 1.2 Scope / Impact | Chi tiết từng FR |
| Chức năng lớn | 1.4 Product Functions | Liệt kê lại toàn bộ case |
| Navigation giữa màn hình | 1.6 Navigation / Screen Flow | UI Behavior |
| Điều kiện đăng nhập, quyền truy cập | 1.7 Access Control | Lặp trong mọi FR nếu không cần |
| Thuật ngữ | 1.5 Definitions | Lặp lại định nghĩa trong từng section |
| Yêu cầu nghiệp vụ chính | 2. Business Rules | Tạo bản sao ở UI và FR |
| Cách thể hiện trên UI | 3. UI Specification | Lặp toàn bộ UI trong BR |
| Luồng xử lý chi tiết | 4. Functional Requirements | Chép nguyên văn vào BR |
| Validation của control | Validations | Lặp lại trong Main Flow nếu không cần |
| Error message | Error Messages | Chép lại nhiều lần thay vì tham chiếu ID |
| Technical mapping | Source / Technical Appendix | User-facing fields |
| Điểm chưa rõ | 7. Open Questions | Rải assumption không có hệ thống |

### Quy tắc tham chiếu

Khi cần kết nối giữa các section, dùng ID rõ ràng:
- BR → FR (BR-ID tham chiếu trong Main Flow FR)
- UI Behavior → FR (FR-ID)
- Validation → UI Component (UI-ID) và Error Message (ERR-ID)
- FR → BR khi áp dụng nguyên tắc nghiệp vụ chung
- OQ → BR, FR hoặc UI liên quan

Tham chiếu không thay thế nội dung bắt buộc của FR. FR vẫn phải mô tả case và hành vi đủ rõ để đọc độc lập.

---

## Quality Gates — Chi tiết

### Nhóm 1: Input Quality Gate (GATE 0 + GATE 1)

| # | Tiêu chí |
|---|----------|
| 1 | **Tên MH/chức năng xác định** — rõ từ input, hoặc user đã trả lời câu hỏi duy nhất khi không suy luận được |
| 2 | **Domain đã xác định** — bằng detect từ input hoặc default `general`, không hỏi user |
| 3 | **Input đã đọc kỹ** — URD/mockup/wireframe đã phân tích, điểm mơ hồ được liệt kê |
| 4 | **Assumption đánh dấu rõ** — Mọi giả định chưa xác nhận gắn tag `[ASSUMPTION]` và có mặt trong Open Questions |
| 5 | **Glossary nghiệp vụ có sẵn** — Thuật ngữ domain được định nghĩa trước khi viết |
| 5a | **Customer Request đã xác định** — Nhu cầu/thay đổi cốt lõi của khách hàng được viết rõ bằng ngôn ngữ nghiệp vụ |
| 5b | **Requirement Consolidation hoàn tất** — Toàn bộ requirement candidates đã gom nhóm; không có BR draft nào bỏ qua STEP 1B |

### Nhóm 2: Outline Quality Gate (GATE 2)

| # | Tiêu chí |
|---|----------|
| G2-01 | **Outline hoàn chỉnh** — 8 phần của outline đã có nội dung sơ bộ |
| G2-02 | **1 group → 1 BR** — Mỗi Requirement Group từ STEP 1B có đúng 1 BR dự kiến |
| G2-03 | **Không nội dung lặp** — Không có thông tin nào dự kiến xuất hiện ở nhiều section |
| G2-04 | **Traceability map** — Customer Request → BR → FR sơ bộ không có lỗ hổng |

### Nhóm 3: Content Quality Gate (GATE 3)

**3A — Artifact Quality**

| # | Tiêu chí |
|---|----------|
| 6 | **Mỗi UI Component có đủ:** Label, Control type, Value source, Behavior (→ FR-ID) |
| 7 | **UI Granularity:** Sub-element có Desc/Format/Behavior riêng → hàng UI-NN riêng |
| 8 | **UI Format đúng nghĩa:** Format chỉ chứa format dữ liệu, không CSS/visual style |
| 9 | **Mỗi Validation có đủ:** Trigger, Condition, Error Message ID |
| 10 | **Mỗi FR có:** Trigger + Main Flow (numbered steps), tham chiếu BR khi cần |
| 11 | **Requirement testable từ UI** — Mọi FR/BR/Behavior có thể kiểm thử bằng hành động và quan sát UI. QA có thể trả lời "tôi làm gì và thấy gì để biết requirement này đúng?" |
| 12 | **Cross-reference nhất quán** — FR↔BR, VAL↔ERR, UI Behavior↔FR |
| 13 | **ID format nhất quán** — BR-NNN, WF-NN, UI-NN, VAL-NN, ERR-NNN, FR-NN, PERF-NN, SEC-NN, LOG-NN, MON-NN, AVL-NN, CMP-NN |
| 14 | **Error handling đầy đủ** — Mỗi FR có alternative/error path hoặc "Không có ngoại lệ" |
| 15 | **NFR có metric cụ thể** — Mỗi NFR có con số đo được (ms, %, lần...) |
| 16 | **Open Questions đầy đủ** — Mọi `[ASSUMPTION]` và điểm chưa rõ phải có OQ tương ứng |
| 17 | **Source traceability** — Mỗi BR và FR phải có field Source ghi rõ nguồn gốc |
| 18 | **WHAT not HOW** — FR/BR mô tả hành vi hệ thống, không chứa implementation detail |
| 18a | **User-facing cleanliness** — Không có tên class/method/biến/enum/state nội bộ trong Rule/Behavior/Value/Desc/Note/Main Flow. Tên field kỹ thuật → ý nghĩa nghiệp vụ. |
| 18b | **Code reference phân vùng đúng** — Tham chiếu code chỉ xuất hiện trong field `Source`. |
| 18c | **Giá trị cấu hình và metric** — Timeout/threshold/limit ảnh hưởng behavior thể hiện bằng giá trị thực tế. NFR chỉ chứa metric người dùng cảm nhận được. |
| 18d | **Product Functions scope** — Chỉ liệt kê chức năng lớn, không liệt kê sub-step hay operation riêng lẻ. |
| 18e | **Definitions purity** — Chỉ chứa định nghĩa thuật ngữ/keyword/abbreviation. Không chứa business logic hay validation rule. |
| 18f | **Screen Flow scope** — Chỉ mô tả navigation giữa screens/pages. Không chứa UI interaction bên trong màn hình. |
| 18g | **BR generality** — Mỗi BR có thể áp dụng cho nhiều FR/flow. Logic chỉ dùng trong 1 FR → nằm trong FR đó. FR đủ rõ để đọc độc lập. |
| 18h | **Appendix non-redundancy** — Appendix không lặp lại hay diễn giải lại FR/BR từ section chính. |

**3B — Requirement Grouping Quality**

| # | Tiêu chí |
|---|----------|
| RG-01 | **Requirement grouping** — Mỗi yêu cầu chính được common hóa thành một requirement group trước khi tạo BR. |
| RG-02 | **BR không bị tách** — Một BR không bị tách thành nhiều BR chỉ vì có nhiều option, trạng thái hoặc case. |
| RG-03 | **BR mục tiêu độc lập** — Mỗi BR có mục tiêu nghiệp vụ độc lập, không chỉ đại diện cho một UI event hoặc FR. |
| RG-04 | **Case chi tiết đúng nơi** — Các case chi tiết của BR nằm ở FR, UI hoặc Validation phù hợp. |
| RG-05 | **SRS có luồng đọc** — SRS có luồng từ Customer Request → Scope → Functions → Supporting Info → BR → UI → FR. |
| RG-06 | **Section ownership rõ** — Mỗi section có ownership rõ ràng; không lặp lại requirement đã đặc tả đầy đủ. |
| RG-07 | **Cross-reference có ý nghĩa** — Các section liên kết thông qua ID và tham chiếu có ý nghĩa. |
| RG-08 | **Low-tech readable** — Người đọc không chuyên kỹ thuật có thể hiểu mục tiêu, phạm vi, chức năng và hành vi sản phẩm. |
| RG-09 | **FR làm mịn BR** — FR làm mịn BR nhưng không tạo ra bản sao của BR. |
| RG-10 | **Không BR trùng ý nghĩa** — Không có BR trùng ý nghĩa hoặc BR được tạo chỉ để đáp ứng số lượng ID. |

### Nhóm 4: Output Quality Gate (GATE 4)

| # | Tiêu chí |
|---|----------|
| 19 | **Template match** — Output khớp đúng cấu trúc 8 mục |
| 20 | **Không còn placeholder** — Không `[TODO]`, `«...»`, `[TBD]` trong output cuối |
| 21 | **Cross-ref integrity** — Mọi ID tham chiếu đều tồn tại, không ID "mồ côi" |
| 22 | **Readability** — Bảng không scroll ngang; cột Main Flow dùng `<br>`. Câu không quá 40 từ |
| 23 | **Domain compliance** — Nếu domain yêu cầu, có đủ NFR bắt buộc |
| 24 | **Anti-slop** — Không cụm từ generic AI. Mỗi câu mang thông tin cụ thể |
| 25 | **Open Questions populated** — Mọi `[ASSUMPTION]` và điểm chưa rõ có OQ trong mục 7 |
| 26 | **User-facing cleanliness audit** — Toàn bộ user-facing field sạch khỏi implementation detail. Code reference chỉ trong `Source`. |
| 27 | **Flow coherence** — Người đọc không chuyên kỹ thuật có thể theo dõi từ Customer Request đến FR mà không cần quay lại nhiều section |
| 28 | **Requirement grouping audit** — Không có BR nào tách không cần thiết từ cùng một yêu cầu nghiệp vụ |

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

## Quy tắc bổ sung

1. **Không gen SRS từ 1 câu mơ hồ.** Input quá ít → hỏi clarification ở STEP 1 (ngoại lệ hiếm). Input đủ → tự suy luận + đánh dấu `[ASSUMPTION]` + đưa vào Open Questions.
2. **Assumption phải transparent.** Mọi `[ASSUMPTION]` phải giải thích lý do giả định.
3. **Mỗi lần chạy = 1 MH/chức năng.** Không gộp nhiều MH vào 1 file SRS.
4. **Versioning file output:** File đã tồn tại → tự động Mode Edit. User yêu cầu "tạo lại từ đầu" → overwrite.
5. **Cross-reference giữa các SRS:** Khi tham chiếu MH/chức năng khác → ghi `[CROSS-REF: {tên MH}]`.

---

## Anti-rationalization — Các lý do biện hộ KHÔNG ĐƯỢC chấp nhận

| Lý do biện hộ | Thực tế |
|----------------|---------|
| "Input đã rõ, không cần brainstorm" | Brainstorm phát hiện gap mà đọc lướt bỏ sót. LUÔN thực hiện STEP 1. |
| "Chức năng đơn giản nên không cần error path" | Mọi FR đều có thể fail. Ghi rõ "Không có ngoại lệ" nếu thực sự không có. |
| "User muốn nhanh, skip bước verify" | Skip verify = lỗi phát hiện muộn = sửa tốn gấp đôi. KHÔNG skip STEP 4. |
| "NFR không cần metric vì chưa có benchmark" | Ghi con số estimate + đưa vào Open Questions để user confirm. Không bỏ trống. |
| "Chỉ 1 field thay đổi, không cần check cross-ref" | 1 field thay đổi có thể ảnh hưởng VAL, FR, ERR. LUÔN check cross-ref. |
| "Template quá chi tiết cho feature này" | Template = CONTRACT. Output PHẢI khớp cấu trúc. Mục không áp dụng thì ghi N/A. |
| "Tôi tự suy luận được, không cần hỏi user" | Suy luận = assumption. PHẢI đánh dấu `[ASSUMPTION]` + đưa vào Open Questions. |
| "Domain chung nên không cần NFR" | General domain vẫn có defaults (logging, availability, security). Đọc `general.md`. |
| "Ghi tên API endpoint cụ thể trong FR cho rõ" | FR mô tả WHAT (hành vi), không HOW (implementation). API path để trong Note hoặc tech spec riêng. |
| "Requirement này ai cũng biết, không cần ghi source" | Không có source = không audit được. LUÔN ghi nguồn gốc. |
| "Tôi chỉ copy tên biến từ code vào Value cho tiện" | Value phải mô tả ý nghĩa dữ liệu bằng ngôn ngữ người dùng hiểu. Tên field kỹ thuật thuộc Source hoặc Technical Appendix. |
| "Enum này ai cũng hiểu, không cần chuyển" | Enum nội bộ không phải ngôn ngữ business. Chuyển sang nhãn/trạng thái người dùng thực sự thấy trên UI. |
| "Ghi metric kỹ thuật vào NFR để developer tham khảo" | NFR là yêu cầu QA kiểm thử từ góc nhìn người dùng — chỉ ghi metric người dùng cảm nhận được. |
| "Platform difference ghi implementation cho chắc" | Platform difference phải trả lời: người dùng trên platform này thấy gì khác? Không phải: code chạy khác nhau thế nào. |
| "Tôi đang reverse-engineering nên phải ghi tên hàm cho rõ" | Reverse-engineering không có nghĩa là copy code vào SRS. Quy trình: implementation → behavior → user-facing. Tên hàm vào Source. |
| "Có 3 option nên phải có 3 BR" | Số lượng BR không tăng theo số option. 3 option của cùng 1 setting = 1 BR + 3 case FR. |
| "Mỗi case xử lý quan trọng, phải có BR riêng" | Case xử lý thuộc FR. BR là nguyên tắc nghiệp vụ, không phải case. |
| "Không cần Customer Request vì ai cũng biết bối cảnh" | Customer Request là section bắt buộc — làm rõ mục đích cho người đọc mới và người không chuyên kỹ thuật. |
| "Có thể lặp lại BR ở FR để tiện đọc" | Single Source of Truth. Lặp lại tạo divergence khi BR bị sửa. Tham chiếu BR-ID thay vì copy. |
| "Outline STEP 2 mất thời gian với feature nhỏ" | Outline 5 phút tiết kiệm 30 phút sửa BR trùng lặp. LUÔN thực hiện STEP 2 — dù ngắn. |

---

## Ví dụ — Good vs Bad

Xem file `./references/srs-examples.md` để xem ví dụ đầy đủ cho BR, FR, UI Component, và NFR.

Đọc khi: cần kiểm tra format output, hoặc khi không chắc về cách viết đúng cho một loại artifact.

---

## Mode Edit — Sửa SRS đã có

Khi skill detect `docs/specs/{spec-name}/SRS.md` đã tồn tại, hoặc user yêu cầu sửa/cập nhật SRS:

### Quy trình Edit

1. **Đọc SRS hiện tại** — load file `docs/specs/{spec-name}/SRS.md`
2. **Xác định scope sửa** — từ yêu cầu user hoặc từ input mới. So sánh input mới với SRS hiện tại để tìm diff.
3. **Phân tích impact:**
   - Sửa BR → check FR nào tham chiếu BR đó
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
- **Xóa item có ID** → xóa toàn bộ cross-reference trỏ tới ID đó và kiểm tra lại traceability. Không để lại ID "mồ côi".
