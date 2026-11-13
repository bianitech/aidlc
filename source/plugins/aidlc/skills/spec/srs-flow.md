# SRS Flow — Workflow tạo và cập nhật SRS

> File này chứa toàn bộ quy trình SRS. Được đọc bởi `SKILL.md` khi routing vào SRS mode.
> **Paths:** `{spec_dir}` = `{specs_dir}/{spec}` — xem `shared/conventions.md` § Cấu trúc thư mục spec.

## Tự động xác định mode — KHÔNG HỎI user

Khi SRS mode được kích hoạt, **tự động** xác định create vs edit:

1. Xác định `{spec}` (slug kebab-case) từ tên màn hình/chức năng.
2. Kiểm tra thư mục `{spec_dir}/` có file `SRS.md` không.
   - Nếu **chưa có** → Mode **Tạo mới** → § Workflow — 5 bước (STEP 0 → STEP 4)
   - Nếu **đã có** → **Mode Edit** → § Mode Edit — Sửa SRS đã có. Không chạy workflow 5 bước.

KHÔNG HỎI user "tạo mới hay sửa". Tự detect. Nếu user yêu cầu rõ ràng (VD: "tạo lại từ đầu") → ưu tiên theo yêu cầu user (overwrite, chạy workflow 5 bước).

Các section còn lại (nguyên tắc, Red Flags, phân vùng nội dung, checklist chất lượng…) là quy tắc được các STEP và Mode Edit trỏ tới.

---

## Phạm vi

- **Đầu vào:** URD, mockup/wireframe, user story, ticket, hoặc mô tả nghiệp vụ từ user.
- **Đầu ra:** File `{spec_dir}/SRS.md` cho 1 màn hình/chức năng.
- **Đơn vị:** Mỗi lần chạy = 1 file SRS cho 1 màn hình/chức năng.

---

## Workflow — 5 bước

```
STEP 0 ──→ STEP 1 ──────────────→ STEP 2 ──→ STEP 3 ──→ STEP 4
  │           │                      │           │           │
GATE 0     GATE 1                 GATE 2     GATE 3     GATE 4
(context + (brainstorm +          (outline   (SRS đủ    (checklist
 customer    req.consol.)          ready)     7 mục)     pass +
 req.)                                                    user duyệt)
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
- **Xung đột nguồn:** Khi source code, wireframe, design và tài liệu mâu thuẫn → xác định source of truth theo context project. Chưa xác định được → ưu tiên behavior có bằng chứng từ nhiều nguồn, đánh dấu `[PROVISIONAL]`, đưa vào OQ. Không tự động ưu tiên source code chỉ vì đang reverse-engineering. SRS mô tả behavior hiện tại → phản ánh behavior thực tế; SRS mô tả requirement mục tiêu → phản ánh mục tiêu (ghi rõ trong 1.2 Scope).
- **Context Ledger:** Khởi tạo bảng trace theo elicit-flow Phase 1.2. Feed vào field `Source` của BR/FR.
- **Perspective:** Sau khi đọc input, đọc `{perspective_dir}/SRS.md` (nếu có) và áp dụng cho STEP 1–3 theo `shared/conventions.md` § Perspective. Không lấy perspective làm nguồn BR/FR.
- **Góc nhìn và người đọc:**
  - Viết ở góc nhìn: BA đứng phía người dùng; hệ thống là hộp đen.
  - Người đọc chính: BrSE, khách hàng, leader. Phụ: QA, designer, dev.
  - Dùng để: BrSE chuyển tải và dịch cho khách hàng; khách hàng xác nhận đúng nhu cầu và duyệt; leader nắm phạm vi để ước lượng, chia việc, kiểm soát thay đổi.
  - Đã biết: nghiệp vụ; không rành kỹ thuật (kiểm ở RG-06); chưa biết giải pháp.
  - Viết để dễ dịch: câu ngắn, chủ ngữ rõ, một thuật ngữ cho một khái niệm, không dùng thành ngữ hay cách nói tắt nội bộ.

**GATE 0:** Tên MH xác định. Domain = detect hoặc `general`. Customer Request rõ. Requirement Candidates có. Scope = suy luận. Ledger khởi tạo.

---

### STEP 1: Brainstorm, Clarify & Requirement Consolidation

> **BẮT BUỘC.** Không skip dù input "đủ rõ". Đọc `./references/srs-extended-flows/elicit-flow.md` Phase 2.

#### 1A — Phân tích có cấu trúc

- **Actors** (Phase 2.1): Phân loại Primary / Secondary / External system / Timer + source traceability.
- **Entities & Data** (Phase 2.2): CRUD behavior cho mỗi entity. Nếu ≥ 3 entities có state machine, hoặc user yêu cầu → kích hoạt `./references/srs-extended-flows/data-model-flow.md`.
- **Uncertainty** (Phase 2.3): Phân loại `assumption` / `provisional` / `missing`. Đánh dấu `[ASSUMPTION]`/`[PROVISIONAL]`. `missing` → placeholder `Missing - OI-###` + OQ bắt buộc.
- **Glossary** (Phase 2.4): Feed trực tiếp vào mục 1.3 Definitions. Viết thuật ngữ theo ngôn ngữ của SRS đang tạo; giữ nguyên text thực tế hiển thị trên UI dù khác ngôn ngữ SRS. Không dịch máy móc nếu khiến thuật ngữ khó hiểu hơn. Một khái niệm nghiệp vụ chỉ dùng một tên duy nhất xuyên suốt tài liệu.
- **Pre-generation Checklist** (Phase 3): Verify đủ điều kiện → bổ sung bằng suy luận nếu thiếu.
- **Ngoại lệ hiếm:** Input không đủ để suy luận bất kỳ business logic nào → được hỏi clarification.

#### 1B — Requirement Consolidation

**Bắt buộc thực hiện trước khi viết BR.** Thu thập và gom nhóm toàn bộ requirement candidates từ STEP 0:

1. Thu thập toàn bộ yêu cầu từ user request, URD, ticket, mockup và các nguồn liên quan.
2. Xác định mục tiêu nghiệp vụ hoặc thay đổi chính của từng yêu cầu.
3. Gom các chi tiết cùng phục vụ một mục tiêu vào cùng một requirement group.
4. Xác định option, trạng thái, case và điều kiện thuộc từng requirement group.
5. Tách phần **ràng buộc nghiệp vụ** của group (chính sách, ngưỡng, công thức, ngoại lệ) → BR, theo `./references/br-fr-guidelines.md` §2.
6. Xác định những chi tiết nào cần đặc tả ở FR hoặc UI (kể cả cột Validation), và thuộc màn hình nào.
7. Chỉ tạo requirement group riêng khi đó thực sự là một yêu cầu nghiệp vụ độc lập.

**Output nội bộ (không viết vào SRS):**

| Requirement Group | Main Goal | Business Rules | Included Details | Will go to |
|-------------------|-----------|----------------|------------------|------------|
| RG-001 | | (ràng buộc nghiệp vụ, hoặc "Không có") | (option, case, trạng thái) | FR/UI |

**Nguyên tắc:**
- Nhiều yêu cầu cùng phục vụ một mục tiêu → 1 group → 1 chức năng lớn trong 1.2 Scope / Impact.
- Group có ràng buộc nghiệp vụ → BR; group chỉ là capability → không có BR, đi thẳng vào FR.
- Nhiều option/trạng thái của cùng một setting → 1 group, 1 rule, chi tiết xuống FR.
- Chỉ tách group khi có mục tiêu nghiệp vụ khác biệt thực sự.

> Thực hiện nội bộ — không trình bày Requirement Group table cho user. Chuyển ngay STEP 2 sau khi groups xác định.

**GATE 1:** Actors, entities, glossary xác định. Uncertainty phân loại; mọi `[ASSUMPTION]` có OQ. Requirement Groups có. Không có requirement chính nào bị split thành nhiều groups mà không có lý do. Checklist passed.

---

### STEP 2: SRS Flow Design

**Bắt buộc.** Xây dựng outline SRS trước khi viết nội dung. Mục đích: đảm bảo luồng đọc mạch lạc và không có content nào lặp lại giữa các section.

Tạo outline theo luồng chuẩn:

1. **Customer Request** — Nhu cầu hoặc thay đổi cốt lõi (1-3 câu).
2. **Scope / Impact** — Màn hình/module/data bị ảnh hưởng, chức năng lớn (không phải case chi tiết), hệ thống/module liên quan.
3. **Supporting Information** — Navigation, auth, definitions cần thiết.
4. **Business Rules (sơ bộ)** — Ràng buộc nghiệp vụ đã xác định ở STEP 1B.
5. **Screen Specification (scope)** — Danh sách màn hình (WF); mỗi màn hình: những gì cần đặc tả trên giao diện + FR sơ bộ (trigger, flow chính, BR nào FR thực thi) gắn với màn hình đó.
6. **Error Messages / NFR / OQ** — Message dùng chung, điểm chưa rõ và constraints.

Kiểm tra outline trước khi chuyển sang STEP 3:
- BR không bị tách theo option/case; mỗi BR có ít nhất 1 FR dự kiến thực thi.
- Mỗi giá trị nghiệp vụ (ngưỡng, giới hạn, công thức) có đúng một nơi định nghĩa.
- Luồng Customer Request → chức năng trong Scope → FR (và BR mà FR thực thi) không có lỗ hổng.

> Thực hiện nội bộ — không trình bày outline cho user. Chuyển ngay STEP 3 sau khi outline hoàn chỉnh.

**GATE 2:** Outline hoàn chỉnh. Traceability map Customer Request → chức năng trong Scope → FR (và BR được thực thi) sơ bộ đã xây dựng.

---

### STEP 3: Generate SRS

> **BẮT BUỘC.** Output PHẢI khớp cấu trúc template. Template = CONTRACT.

> Toàn bộ định nghĩa, quy tắc grouping, ví dụ và checklist BR/FR nằm ở `./references/br-fr-guidelines.md`. Đọc file này trước khi viết BR/FR. Không lặp lại nội dung đó trong SRS flow.

Đọc template `./templates/SRS.md` → generate nội dung theo đúng cấu trúc 7 mục:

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
- Chức năng hiện có cần điều chỉnh; chức năng mới cần bổ sung — chỉ ở cấp **chức năng lớn**. Không liệt kê từng case, sub-step hay thao tác riêng lẻ — những chi tiết đó thuộc FR, BR, hoặc UI > Behavior.
- Hệ thống / module liên quan mà màn hình/chức năng phụ thuộc hoặc tương tác (nếu có).
- Những nội dung nằm ngoài phạm vi, nếu có.
- Chỉ mô tả phạm vi và tác động, không viết chi tiết xử lý.

**1.3 Definitions:**
- Chỉ định nghĩa thuật ngữ, keyword, abbreviation cần giải thích.
- Không đưa business logic, FR, điều kiện xử lý hay validation rule vào Definitions.
- Giữ nguyên keyword từ input — không tự ý thay thế, dịch hoặc đổi tên khi không có cơ sở.
- Chỉ tạo entry khi thực sự cần; không tạo cho từ thông dụng.

**1.4 Navigation:**
- URL (nếu web), menu path.
- **Screen Flow:** chỉ mô tả navigation giữa các màn hình/page — không mô tả UI interaction bên trong màn hình.

**1.5 Access Control:**
- Authentication + authorization. Chỉ mô tả điều kiện truy cập, không lặp lại logic nghiệp vụ chi tiết.

**1.6 References:**
- Link đến tài liệu liên quan.

#### Mục 2 — Business Rules

Render dưới dạng **markdown table**: `ID | Rule | Source | Note`

- Viết theo `./references/br-fr-guidelines.md` §2 và §4.
- Source: ghi rõ nguồn gốc (URD mục X, ticket #Y, user request, hoặc `[ASSUMPTION]`).
- Không có ràng buộc nghiệp vụ nào → ghi "Không có", không tạo BR cho đủ mục.

#### Mục 3 — Screen Specification

Đặc tả **theo từng màn hình**: mỗi wireframe một sub-section `### 3.N WF-NN: {Tên màn hình}`, bên trong theo thứ tự **Wireframe → UI Components → Functional Requirements** của màn hình đó. Người đọc xem xong một màn hình (hình → thành phần → xử lý) rồi mới sang màn hình tiếp theo.

- **Wireframe:** `ID | Desc | Version | Format | Reference / Image | Note` — một hàng cho WF của sub-section.
  - User cung cấp file wireframe (HTML, Excalidraw, ảnh, Figma, PDF) → chạy `./references/srs-extended-flows/wireframe-marking-flow.md` ngay sau khi gán WF-ID, **trước khi** lập bảng UI Components — UI-NN trong bảng phải khớp thứ tự đã gán trên wireframe.
- **UI Components:** `ID | Desc | Label | Value | Control type | Format | Validation | Behavior | Note`
  - Granularity: Sub-element có Desc/Format/Behavior riêng → phải là hàng UI-NN riêng.
  - Format: Chỉ mô tả format **dữ liệu**. Không ghi CSS/visual style.
  - Validation: ràng buộc nhập liệu của control, mỗi rule một dòng `{Trigger}: {Condition} → ERR-xxx`, ngăn bởi `<br>`. Control không có ràng buộc → để trống.
- **Functional Requirements:** `ID | Trigger | Main Flow | Alternative / Error | Source | Note`
  - Viết theo `./references/br-fr-guidelines.md` §3 và §4.
  - Cột Main Flow dùng `<br>` giữa các bước numbered.
  - FR đặt dưới màn hình nơi trigger xảy ra (kể cả khi kết quả chuyển sang màn hình khác).

Quy tắc chung:
- UI-NN và FR-NN đánh **liên tục xuyên suốt các màn hình** — không đánh lại từ 01 ở mỗi WF.
- Không có wireframe → mỗi màn hình vẫn là một sub-section `### 3.N {Tên màn hình}`, bỏ bảng Wireframe.
- FR không gắn màn hình nào (timer, batch, sự kiện hệ thống) → sub-section cuối `### 3.N Xử lý chung`, chỉ có bảng FR.

#### Mục 4 — Error Messages

Render dưới dạng **markdown table**: `ID | Message | Note` — danh sách message dùng chung cho mọi màn hình, đặt sau toàn bộ FR. Cột Validation và FR chỉ tham chiếu ERR-ID.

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

**GATE 3:** SRS đã sinh đủ 7 mục theo template. Kiểm tra chất lượng thực hiện ở STEP 4.

---

### STEP 4: Verify & Review

> **BẮT BUỘC.** Không được trình output cho user khi chưa pass tất cả checks.

Chạy toàn bộ § Checklist chất lượng (Nội dung + Output) cho SRS vừa sinh, kèm Flow Coherence Audit bên dưới.

**Flow Coherence Audit — tự hỏi:**
- Người đọc có hiểu khách hàng muốn gì không?
- Có thấy phạm vi ảnh hưởng trước khi đọc chi tiết không?
- Có hiểu chức năng chính trước khi đi vào BR không?
- Có biết cách truy cập chức năng không?
- Có thể theo dõi từ BR đến UI và FR không?
- Khi một rule thay đổi, tìm BR-ID có ra đủ mọi chỗ cần sửa không?
- Có phải quay lại nhiều section để hiểu một yêu cầu đơn giản không?

Nếu có issues → fix → chạy lại check. Nếu PASS → trình output cho user.

**GATE 4:** User approved.

---

## Nguyên tắc cốt lõi — SRS là đặc tả sản phẩm có luồng đọc

**Invariant xuyên suốt toàn bộ SRS:**

> SRS mô tả WHAT sản phẩm cung cấp cho người dùng và HOW người dùng trải nghiệm nó.
> Source / Technical Appendix mới mô tả WHERE/WHY trong code để phục vụ traceability.

**SRS không phải tập hợp các bảng độc lập.** SRS là một đặc tả sản phẩm có luồng giải thích từ nhu cầu kinh doanh đến trải nghiệm người dùng và hành vi hệ thống. Người đọc phải có thể theo dõi một yêu cầu từ Customer Request → Scope → BR → màn hình (UI → FR) mà không cần quay lại nhiều section.

### Luồng đọc chuẩn

SRS tổ chức theo mạch từ tổng quan đến chi tiết, cho phép người đọc trả lời câu hỏi theo thứ tự tự nhiên:

```
Customer Request        ← Khách hàng muốn gì?
      ↓
Scope / Impact          ← Ảnh hưởng đến đâu? Chức năng chính là gì?
      ↓
Supporting Information  ← Cách truy cập và điều kiện nền?
(Navigation, Auth, Definitions...)
      ↓
Business Rules          ← Quy tắc nghiệp vụ nào chi phối?
      ↓
Screen Specification    ← Từng màn hình: Wireframe → UI Components → FR
      ↓
Error Messages          ← Thông báo hiển thị cho người dùng
      ↓
NFR / Appendix / Open Questions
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
| Thuật ngữ kỹ thuật (`debounce`, `FIFO`, `optimistic update`, `pagination`...) | Hành vi quan sát được ("chỉ xử lý sau khi dừng thao tác", "khi vượt giới hạn, mục cũ nhất bị loại bỏ trước", "thay đổi hiển thị ngay sau khi thao tác", "người dùng có thể tải thêm dữ liệu") |
| Giá trị cấu hình (`afterglowBuffer`, timeout...) | Giá trị thực tế nếu ảnh hưởng behavior ("10 phút"; business/admin chỉnh được → "10 phút (có thể điều chỉnh)") |
| Tên analytics event / API endpoint / config key | Mục đích nghiệp vụ, hoặc bỏ qua |

Chỉ giữ thuật ngữ kỹ thuật khi business thực sự cần biết, khi đó là thuật ngữ phổ biến không thể thay mà vẫn đủ ý, hoặc khi đã định nghĩa trong 1.3 Definitions — không giữ chỉ vì code dùng nó.

**8 bước khi viết requirement từ source code:**

1. Đọc implementation → xác định behavior thực tế (không giả định)
2. Xác định điều kiện kích hoạt behavior đó
3. Xác định kết quả người dùng quan sát được
4. Loại bỏ toàn bộ implementation detail
5. Viết requirement bằng ngôn ngữ user-facing
6. Đưa class/method reference vào field `Source` — chỉ tên class/method/module/file đủ để truy vết, không chép signature hay đoạn code
7. Kiểm tra lại: mọi field ngoài `Source` không còn code terminology
8. Nếu behavior không xác định được từ code → đánh dấu `[PROVISIONAL]` + OQ, không tự bịa

### Kiểm tra "người dùng có hiểu không?"

Trước khi đưa thông tin vào user-facing field, tự hỏi:

> "Một người dùng bình thường có hiểu câu này không?"
> "Người dùng có nhìn thấy, biết đến hoặc có thể suy ra khái niệm này từ sản phẩm không?"

Nếu không → chuyển thành behavior/kết quả người dùng quan sát, hoặc loại bỏ nếu không cần thiết.

---

## Flow Files bổ trợ

Skill này có các file hỗ trợ chuyên sâu, **đọc khi cần**:

| File | Mục đích | Kích hoạt khi |
|------|----------|---------------|
| `./references/br-fr-guidelines.md` | Định nghĩa, quy tắc viết và checklist BR/FR — nguồn duy nhất về BR/FR | **Luôn đọc** — trước STEP 1B và STEP 3 |
| `./references/srs-extended-flows/elicit-flow.md` | Kỹ thuật elicitation + context ledger cho STEP 0-1 | **Luôn đọc** — enrich STEP 0 và STEP 1 |
| `./references/srs-extended-flows/data-model-flow.md` | Mô hình hóa dữ liệu chi tiết | Theo điều kiện ở STEP 1A (Entities & Data) |
| `./references/srs-extended-flows/nfr-flow.md` | Viết NFR chi tiết với metric | Domain yêu cầu compliance, MH critical path, hoặc user yêu cầu |
| `./references/srs-extended-flows/wireframe-marking-flow.md` | Quy trình inject `data-component-id` và đánh dấu UI Component ID vào wireframe | User cung cấp file wireframe HTML, ảnh, Figma hoặc PDF — chạy ở STEP 3, Mục 3 |

**Quy tắc sử dụng:**
- `br-fr-guidelines.md` và `elicit-flow.md` luôn áp dụng
- `elicit-flow.md` là phần mở rộng bắt buộc của STEP 0 + STEP 1
- `data-model-flow.md`, `nfr-flow.md` và `wireframe-marking-flow.md` là tùy chọn — chỉ kích hoạt khi đáp ứng điều kiện trigger

---

## Template

Sử dụng template tại `./templates/SRS.md` (đường dẫn tương đối từ SKILL.md) trong thư mục skill này.

### Frontmatter

Khi tạo file output, thay thế các placeholder trong frontmatter theo quy ước tại `./references/output-conventions.md`.
- `name`: `srs-{spec}` (kebab-case)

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
- Rule trong cột Validation không có Error Message ID
- Output không khớp cấu trúc 7 mục của template
- Dùng banned phrases (anti-slop) mà không thay thế bằng mô tả cụ thể
- Gộp nhiều màn hình/chức năng vào 1 file SRS
- Bỏ qua mục 7 (Open Questions) khi còn điểm chưa rõ
- Ghi đè file SRS cũ mà không thông báo user
- Viết FR chứa implementation detail (tên framework, "dùng React", "query MySQL", "gọi hàm X")
- UI field có range/limit nhưng cột Validation của UI-NN đó để trống
- UI Components / FR của nhiều màn hình gộp chung một bảng thay vì tách theo sub-section từng WF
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
- **BR mô tả hệ thống/UI/API làm gì (hiển thị, popup, click, lưu…) hoặc mô tả capability, thay vì chính sách/ràng buộc nghiệp vụ**
- BR liệt kê toàn bộ case chi tiết, chứa trigger/event cụ thể của FR, hoặc tạo ra chỉ để có mã reference
- **BR tách thành nhiều BR chỉ vì có nhiều option, trạng thái hoặc case của cùng một rule**
- **FR chép lại ngưỡng/điều kiện/công thức của BR thay vì tham chiếu BR-ID**
- **Lặp lại một requirement ở nhiều section thay vì đặt vào đúng section và tham chiếu**
- **Đặt thông tin hỗ trợ (navigation, auth, definitions) vào BR hoặc FR**
- **Đặt FR chi tiết vào 1.2 Scope / Impact thay vì chỉ liệt kê chức năng cấp cao**
- FR chỉ ghi "xử lý theo BR-xxx" mà không mô tả case và hành vi cụ thể
- Definitions chứa business logic, FR, điều kiện xử lý hoặc validation rule thay vì định nghĩa thuật ngữ
- Definitions tự ý thay thế, dịch hoặc đổi tên keyword từ input không có cơ sở rõ ràng
- Screen Flow mô tả UI interaction bên trong màn hình (click button, chọn dropdown, nhập dữ liệu) thay vì navigation giữa screens/pages
- Screen Flow duplicate nội dung thuộc UI > Behavior

**C — File & ID:**
- `Reference / Image` của Wireframe không phải markdown link/image trỏ tới file đã copy trong `{spec_dir}/wireframes/`
- Wireframe HTML/Excalidraw được cung cấp nhưng AI không copy vào output dir, không inject component ID và không chạy marking script
- File gốc bị chỉnh sửa trực tiếp thay vì inject vào bản copy trong `{spec_dir}/wireframes/`
- File wireframe được copy vào output dir nhưng không có prefix `[{WF_ID}]_` trong tên file
- UI Component ID không liên tục — phải gán tuần tự từ trên xuống dưới, 1 lượt duy nhất
- Xóa requirement/item có ID mà không cập nhật cross-reference trỏ tới ID đó — không để lại ID "mồ côi"

---

## Phân vùng nội dung — Single Source of Truth

Mỗi thông tin phải có một vị trí chính trong SRS. Các section khác chỉ được tham chiếu hoặc sử dụng thông tin đó khi thực sự cần.

**Trước khi viết một nội dung, xác định:** "Đây là thông tin về mục đích, phạm vi, quy tắc nghiệp vụ, giao diện, xử lý, hay thông tin bổ sung?" → Đặt vào đúng section.

### Ma trận phân vùng

| Nội dung | Vị trí chính | Không đặt lặp lại ở |
|----------|--------------|---------------------|
| Mong muốn của khách hàng | 1.1 Customer Request | Mọi BR, UI, FR |
| Phạm vi ảnh hưởng, chức năng lớn, hệ thống liên quan | 1.2 Scope / Impact | Chi tiết từng FR, liệt kê lại toàn bộ case |
| Navigation giữa màn hình | 1.4 Navigation / Screen Flow | UI Behavior |
| Điều kiện đăng nhập, quyền truy cập | 1.5 Access Control | Lặp trong mọi FR nếu không cần |
| Thuật ngữ | 1.3 Definitions | Lặp lại định nghĩa trong từng section |
| Chính sách, ràng buộc, ngưỡng, công thức nghiệp vụ | 2. Business Rules | Chép giá trị/điều kiện vào UI (kể cả Validation), FR |
| Cách thể hiện trên UI | 3. Screen Specification > UI Components | Lặp toàn bộ UI trong BR |
| Luồng xử lý chi tiết | 3. Screen Specification > Functional Requirements | Chép nguyên văn vào BR |
| Ràng buộc nhập liệu của control | Cột Validation của UI Components | Lặp lại trong Main Flow, UI Format nếu không cần |
| Error message | 4. Error Messages | Chép lại nhiều lần thay vì tham chiếu ID |
| Technical mapping | Source / Technical Appendix | User-facing fields |
| Điểm chưa rõ | 7. Open Questions | Rải assumption không có hệ thống |

### Quy tắc tham chiếu

Khi cần kết nối giữa các section, dùng ID rõ ràng:
- FR / Validation → BR (ghi "theo BR-xxx" tại bước áp dụng rule)
- UI Behavior → FR (FR-ID)
- Validation (cột trong UI Components) → Error Message (ERR-ID)
- OQ → BR, FR hoặc UI liên quan

Tham chiếu chỉ theo **một chiều** — không ghi ngược danh sách FR trong BR, không sinh traceability matrix BR → FR. Chi tiết: `./references/br-fr-guidelines.md` §4.

Tham chiếu không thay thế nội dung bắt buộc của FR. FR vẫn phải mô tả case và hành vi đủ rõ để đọc độc lập.

---

## Checklist chất lượng

Dùng ở STEP 4 (toàn bộ SRS) và Mode Edit (phần bị sửa + phần bị ảnh hưởng). Điều kiện qua STEP 0–2 nằm ở GATE 0–2 trong từng STEP, không lặp lại ở đây.

### Nội dung

**Artifact Quality**

| # | Tiêu chí |
|---|----------|
| 6 | **Mỗi UI Component có đủ:** Label, Control type, Value source, Behavior (→ FR-ID) |
| 7 | **UI Granularity:** Sub-element có Desc/Format/Behavior riêng → hàng UI-NN riêng |
| 8 | **UI Format đúng nghĩa:** Format chỉ chứa format dữ liệu, không CSS/visual style |
| 9 | **Mỗi rule trong cột Validation có đủ:** Trigger, Condition, Error Message ID |
| 10 | **BR/FR checklist** — Pass nhóm BR và FR trong checklist §6 của `./references/br-fr-guidelines.md` |
| 11 | **Requirement testable** — Mọi FR/Behavior có thể kiểm thử bằng hành động và quan sát. QA có thể trả lời "tôi làm gì và thấy gì để biết requirement này đúng?" BR được kiểm chứng qua FR tham chiếu nó. |
| 12 | **Cross-reference nhất quán** — FR↔BR, Validation↔ERR, UI Behavior↔FR |
| 13 | **ID format nhất quán** — BR-NNN, WF-NN, UI-NN, ERR-NNN, FR-NN, PERF-NN, SEC-NN, LOG-NN, MON-NN, AVL-NN, CMP-NN |
| 14 | **Consistency** — Pass nhóm Consistency (CS-1 → CS-5) trong checklist §6 của `./references/br-fr-guidelines.md` |
| 15 | **NFR có metric cụ thể** — Mỗi NFR có con số đo được (ms, %, lần...) |
| 16 | **Open Questions đầy đủ** — Mọi `[ASSUMPTION]` và điểm chưa rõ phải có OQ tương ứng |
| 17 | **Source traceability** — Mỗi BR và FR phải có field Source ghi rõ nguồn gốc |
| 18 | **WHAT not HOW** — FR/BR mô tả hành vi hệ thống, không chứa implementation detail |
| 18a | **User-facing cleanliness** — Không có tên class/method/biến/enum/state nội bộ trong Rule/Behavior/Value/Desc/Note/Main Flow. Tên field kỹ thuật → ý nghĩa nghiệp vụ. |
| 18b | **Code reference phân vùng đúng** — Tham chiếu code chỉ xuất hiện trong field `Source`. |
| 18c | **Giá trị cấu hình và metric** — Timeout/threshold/limit ảnh hưởng behavior thể hiện bằng giá trị thực tế. NFR chỉ chứa metric người dùng cảm nhận được. |
| 18d | **Scope granularity** — 1.2 Scope / Impact chỉ liệt kê chức năng lớn, không liệt kê sub-step hay operation riêng lẻ. |
| 18e | **Definitions purity** — Chỉ chứa định nghĩa thuật ngữ/keyword/abbreviation. Không chứa business logic hay validation rule. |
| 18f | **Screen Flow scope** — Chỉ mô tả navigation giữa screens/pages. Không chứa UI interaction bên trong màn hình. |
| 18g | **Appendix non-redundancy** — Appendix không lặp lại hay diễn giải lại FR/BR từ section chính. |

**Requirement Grouping Quality**

| # | Tiêu chí |
|---|----------|
| RG-01 | **Requirement grouping** — Mỗi yêu cầu chính được common hóa thành một requirement group trước khi tạo BR. |
| RG-02 | **Case chi tiết đúng nơi** — Các case chi tiết nằm ở FR hoặc UI (kể cả cột Validation) phù hợp. |
| RG-03 | **SRS có luồng đọc** — SRS có luồng từ Customer Request → Scope → Supporting Info → BR → từng màn hình (Wireframe → UI → FR) → Error Messages. |
| RG-04 | **Section ownership rõ** — Mỗi section có ownership rõ ràng; không lặp lại requirement đã đặc tả đầy đủ. |
| RG-05 | **Cross-reference có ý nghĩa** — Các section liên kết thông qua ID và tham chiếu có ý nghĩa. |
| RG-06 | **Low-tech readable** — Người đọc không chuyên kỹ thuật có thể hiểu mục tiêu, phạm vi, chức năng và hành vi sản phẩm. |

### Output

| # | Tiêu chí |
|---|----------|
| 19 | **Template match** — Output khớp đúng cấu trúc 7 mục |
| 20 | **Không còn placeholder** — Không `[TODO]`, `«...»`, `[TBD]` trong output cuối |
| 21 | **Cross-ref integrity** — Mọi ID tham chiếu đều tồn tại, không ID "mồ côi" |
| 22 | **Readability** — Bảng không scroll ngang; cột Main Flow dùng `<br>`. Câu không quá 40 từ |
| 23 | **Domain compliance** — Nếu domain yêu cầu, có đủ NFR bắt buộc |
| 24 | **Anti-slop** — Không cụm từ generic AI. Mỗi câu mang thông tin cụ thể |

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
2. Inject BR mặc định liên quan vào Mục 2 với tag `[DOMAIN-DEFAULT]`. NFR mặc định chỉ inject khi SRS có Mục 5 (STEP 3, Mục 5 — có yêu cầu NFR hoặc domain bắt buộc)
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
4. **Cross-reference giữa các SRS:** Khi tham chiếu MH/chức năng khác → ghi `[CROSS-REF: {tên MH}]`.

---

## Anti-rationalization — Các lý do biện hộ KHÔNG ĐƯỢC chấp nhận

| Lý do biện hộ | Thực tế |
|----------------|---------|
| "Input đã rõ, không cần brainstorm" | Brainstorm phát hiện gap mà đọc lướt bỏ sót. LUÔN thực hiện STEP 1. |
| "Chức năng đơn giản nên không cần error path" | Mọi FR đều có thể fail. Ghi rõ "Không có ngoại lệ" nếu thực sự không có. |
| "User muốn nhanh, skip bước verify" | Skip verify = lỗi phát hiện muộn = sửa tốn gấp đôi. KHÔNG skip STEP 4. |
| "NFR không cần metric vì chưa có benchmark" | Ghi con số estimate + đưa vào Open Questions để user confirm. Không bỏ trống. |
| "Chỉ 1 field thay đổi, không cần check cross-ref" | 1 field thay đổi có thể ảnh hưởng Validation, FR, ERR. LUÔN check cross-ref. |
| "Template quá chi tiết cho feature này" | Template = CONTRACT. Mục bắt buộc phải có; chỉ mục optional (STEP 3 ghi rõ điều kiện bỏ) mới được bỏ khi không áp dụng. |
| "Tôi tự suy luận được, không cần hỏi user" | Suy luận = assumption. PHẢI đánh dấu `[ASSUMPTION]` + đưa vào Open Questions. |
| "Không có yêu cầu NFR nhưng thêm defaults của domain cho đầy đủ" | NFR chỉ viết khi có yêu cầu cụ thể hoặc domain bắt buộc (STEP 3, Mục 5). Không có → bỏ Mục 5, không inject NFR từ file domain để lấp chỗ trống. |
| "Ghi tên API endpoint cụ thể trong FR cho rõ" | FR mô tả WHAT (hành vi), không HOW (implementation). API path để trong Note hoặc tech spec riêng. |
| "Requirement này ai cũng biết, không cần ghi source" | Không có source = không audit được. LUÔN ghi nguồn gốc. |
| "Tôi chỉ copy tên biến từ code vào Value cho tiện" | Value phải mô tả ý nghĩa dữ liệu bằng ngôn ngữ người dùng hiểu. Tên field kỹ thuật thuộc Source hoặc Technical Appendix. |
| "Enum này ai cũng hiểu, không cần chuyển" | Enum nội bộ không phải ngôn ngữ business. Chuyển sang nhãn/trạng thái người dùng thực sự thấy trên UI. |
| "Ghi metric kỹ thuật vào NFR để developer tham khảo" | NFR là yêu cầu QA kiểm thử từ góc nhìn người dùng — chỉ ghi metric người dùng cảm nhận được. |
| "Platform difference ghi implementation cho chắc" | Platform difference phải trả lời: người dùng trên platform này thấy gì khác? Không phải: code chạy khác nhau thế nào. |
| "Tôi đang reverse-engineering nên phải ghi tên hàm cho rõ" | Reverse-engineering không có nghĩa là copy code vào SRS. Quy trình: implementation → behavior → user-facing. Tên hàm vào Source. |
| "Có 3 option nên phải có 3 BR" | Số lượng BR không tăng theo số option. 3 option của cùng 1 setting = tối đa 1 BR (nếu có ràng buộc nghiệp vụ) + các case trong FR. |
| "Mỗi case xử lý quan trọng, phải có BR riêng" | Case xử lý thuộc FR. BR là nguyên tắc nghiệp vụ, không phải case. |
| "Không cần Customer Request vì ai cũng biết bối cảnh" | Customer Request là section bắt buộc — làm rõ mục đích cho người đọc mới và người không chuyên kỹ thuật. |
| "Có thể lặp lại BR ở FR để tiện đọc" | Single Source of Truth. Lặp lại tạo divergence khi BR bị sửa. FR mô tả hành vi + ghi "theo BR-xxx"; giá trị/điều kiện chỉ nằm ở BR. |
| "Rule này chỉ 1 FR dùng, ghi luôn con số vào FR cho gọn" | Ngưỡng/giới hạn/công thức nghiệp vụ có thể thay đổi → đặt ở BR để có một nơi định nghĩa rõ ràng. |
| "Viết BR dạng 'hệ thống hiển thị…' cho dễ test" | Đó là FR. BR là ràng buộc nghiệp vụ, được kiểm chứng qua FR tham chiếu nó. |
| "Thêm traceability matrix BR → FR cho đầy đủ" | Matrix là bản sao thứ hai của tham chiếu FR → BR, sẽ lệch khi sửa. Cần tra ảnh hưởng → tìm BR-ID. |
| "Outline STEP 2 mất thời gian với feature nhỏ" | Outline 5 phút tiết kiệm 30 phút sửa BR trùng lặp. LUÔN thực hiện STEP 2 — dù ngắn. |

---

## Ví dụ — Good vs Bad

Xem file `./references/srs-examples.md` để xem ví dụ đầy đủ cho BR, FR, UI Component, và NFR.

Đọc khi: cần kiểm tra format output, hoặc khi không chắc về cách viết đúng cho một loại artifact.

---

## Mode Edit — Sửa SRS đã có

Khi skill detect `{spec_dir}/SRS.md` đã tồn tại, hoặc user yêu cầu sửa/cập nhật SRS. Cách viết nội dung lấy từ STEP 3, tiêu chí kiểm tra lấy từ § Checklist chất lượng.

### Quy trình Edit

1. **Đọc context** — `{spec_dir}/SRS.md`, `{perspective_dir}/SRS.md` (nếu có — áp dụng theo `shared/conventions.md` § Perspective), `./references/br-fr-guidelines.md`.
2. **Xác định thay đổi** — so yêu cầu user / input mới với SRS hiện tại. Phân loại từng điểm: sửa item có sẵn · thêm requirement mới · xoá item. Điểm chưa rõ → xử lý theo STEP 1A (Uncertainty), không hỏi user từng điểm.
3. **Phân tích impact** — từ mỗi thay đổi, lập danh sách item bị ảnh hưởng:
   - Sửa BR → mọi FR/Validation tham chiếu BR-ID đó
   - Sửa giá trị nghiệp vụ (ngưỡng, giới hạn, công thức) → nơi định nghĩa duy nhất + text ERR có chứa giá trị cũ
   - Sửa UI → Validation (cùng hàng UI-NN) và FR liên quan
   - Sửa FR → UI Behavior trỏ đến FR đó
   - Thêm/xóa field → UI (kể cả Validation) + ERR tương ứng
   - Thêm requirement mới → chạy STEP 1B và STEP 2 chỉ cho phần thêm, để xác định BR/FR/UI cần tạo và màn hình (sub-section WF) đặt vào
4. **Sửa** — sửa trực tiếp trên `SRS.md` (không tạo file mới trừ khi user yêu cầu), chỉ các item ở bước 2–3, viết theo hướng dẫn STEP 3 của section tương ứng.
   - ID: giữ nguyên ID cũ; item mới đánh số tiếp; xoá item → xoá mọi tham chiếu tới ID đó, không để ID "mồ côi".
   - SRS theo cấu trúc cũ (bảng Validations `VAL-NN` riêng, UI/FR không tách theo màn hình) → giữ cấu trúc cũ, chỉ chuyển sang cấu trúc template hiện tại khi user yêu cầu.
   - Open Questions: điểm chưa rõ mới → thêm OQ; OQ đã có câu trả lời → điền cột Answer và cập nhật nội dung liên quan.
5. **Kiểm tra** — chạy § Checklist chất lượng cho item đã sửa và item bị ảnh hưởng; riêng #21 (cross-ref integrity) chạy cho toàn file. Có mục fail → quay lại bước 4.
6. **Tăng version** — cập nhật `version` trong frontmatter theo `./references/output-conventions.md`.
7. **Trình user** — liệt kê item đã sửa, item bị ảnh hưởng đã cập nhật theo, OQ mới / đã đóng.

**GATE Edit:** User approved.
