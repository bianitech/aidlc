---
name: testcase
version: 5.0.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Sinh test case chuyên nghiệp từ requirement/spec: áp dụng 4 phương pháp thiết kế
  (EP/BVA/ST/EG) theo flow 8 nhóm có cấu trúc, truy xuất 2 chiều requirement ↔ test case,
  quality gate tự kiểm, deduplication, và xuất Excel (có hoặc không có template). Nhận đầu
  vào đa dạng: spec markdown, spreadsheet, mockup URL, screenshot, wireframe, hoặc yêu cầu
  viết tay trực tiếp trong prompt. Luôn dùng skill này khi người dùng đề cập đến:
  viết test case, tạo test, sinh test scenario, kiểm thử tính năng, QA cho
  spec/feature, tạo test plan, export test case ra Excel — kể cả khi người
  dùng chỉ nói ngắn như "tạo test cho X", "gen test case", "viết test", hay
  "kiểm thử". Cũng kích hoạt khi: "test case", "sinh test case", "test plan", "QA",
  "export excel", "xuất excel", "tạo excel", "xlsx" cho test case; sau khi fix bug
  (tạo test case cho bug vừa sửa).
---

# aidlc test case

## Đọc config

Đọc `../../shared/config.md` (tính từ thư mục skill này) trước. Skill này dùng `{spec_dir}` (đọc SRS/BD, `details/*/requirements.md`; ghi `testcases/`), `{template_dir}` và `{perspective_dir}`.

---

## Phạm vi

Test case luôn gắn với một spec (xác định theo `shared/config.md` § Xác định `{spec}`), output tại:

```
{spec_dir}/testcases/{name}.md               ← nguồn sự thật duy nhất, sửa trực tiếp khi cập nhật
{spec_dir}/testcases/{name}-{version}.xlsx    ← bản chụp gửi tester (khi export)
```

- `{name}` — tên file kebab-case, tester/agent tự quyết theo yêu cầu: cả spec (mặc định `{spec}`), theo detail (VD: `android`, `web_comment`), hoặc theo nhóm nghiệp vụ (VD: `article-publish`). Thông báo cách chia đã chọn cho user.
- `{version}` — `version` trong frontmatter của file markdown: kế thừa từ template khi tạo mới (VD: `1.0.0`), tăng khi cập nhật. Tên file markdown **không** chứa version — mỗi phạm vi chỉ có một file, để AI và người đọc không mở nhầm bản lạc hậu. Lịch sử thay đổi xem qua git và Notes `Added/Updated/Removed in v{version}` của từng TC.

**Khi cập nhật:** làm theo § Cập nhật test case đã có (trong Workflow) — sửa trực tiếp `{name}.md`, không tạo file mới.

**File kiểu cũ `{name}-{version}.md`** (từ skill < 5.0.0): chọn bản mới nhất bằng cách so semver theo từng phần số (`1.10.0` > `1.9.0`; không so chuỗi), đổi tên thành `{name}.md` rồi cập nhật trên đó. Các bản cũ còn lại: báo user, chỉ xoá khi user xác nhận.

## Đầu vào

### Bắt buộc

- Tên spec/feature — suy ra từ tên file, nội dung requirement, hoặc context user cung cấp. **Chỉ hỏi lại nếu không thể xác định.**
- Nguồn requirement (ít nhất 1 trong các dạng sau):
  - SRS, Basic Design, BRD, user story, acceptance criteria, high-level requirement, hoặc bất kỳ input nào chứa requirement
  - Nếu user chỉ nhập tên spec → tìm trong `{spec_dir}/` (SRS, BD) và `{spec_dir}/details/*/requirements.md`

### Tuỳ chọn

- `{perspective_dir}/testcase.md` — quan điểm test chung của dự án; áp dụng bổ sung nhưng **cá nhân hoá cho spec hiện tại** (không copy nguyên xi; nếu conflict với requirement → requirement thắng)
- Live mockup/prototype URL, screenshot, wireframe, UI mockup (ảnh)

## Nguyên tắc cốt lõi

### Độc lập với code

Quan điểm test **phải độc lập với implementation**. Test case dựa trên requirement và expected behavior, không dựa trên cách code được viết. Code có thể sai — test case là thước đo đúng/sai dựa trên spec.

*(Không áp dụng nguyên tắc này nếu user nói gen test case dựa vào code.)*

### Gap Policy — áp dụng cho mọi loại input

Khi phát hiện gap ở **bất kỳ nguồn input nào** (requirement, spec, user story, mockup, screenshot, prompt):

**Gap nhỏ, cô lập** (không ảnh hưởng các phần khác) → ghi vào `## Open Questions`, tiếp tục sinh test case cho phần còn lại.

**Gap lớn hoặc lan rộng** (ảnh hưởng nhiều requirement, không rõ scope) → dừng, báo user toàn bộ danh sách gap trong một lần, không ghi file cho đến khi được làm rõ.

Sau khi user trả lời → tiếp tục, ghi các item còn mở vào `## Open Questions`.

**Gap bao gồm:** requirement chưa rõ, conflict giữa các nguồn, thiếu thông tin để viết test case, sub-requirement chưa được confirm.

### Kiểm soát tương tác

- Chỉ hỏi khi gap hoặc vấn đề block không thể làm tiếp
- Gộp tất cả câu hỏi trong một lần hỏi, tránh hỏi lẻ từng cái
- Những gap user không trả lời được → ghi vào `## Open Questions`, không viết test case cho phần đó

## Vai trò 4 phương pháp thiết kế

| Method | Câu hỏi trả lời | Output |
|--------|----------------|--------|
| **EP** | *"Requirement này có những lớp input nào?"* | Danh sách lớp valid + invalid (requirement-specific) |
| **BVA** | *"Tại ranh giới mỗi lớp, giá trị cụ thể nào cần test?"* | Điểm biên: min-1, min, max, max+1 |
| **ST** | *"Người dùng thực tế sẽ đi qua những luồng nào?"* | Scenario từng bước: precondition → steps → expected |
| **EG** | *"Dựa trên kinh nghiệm, nơi nào dễ vỡ mà 3 method trên không nghĩ tới?"* | Case bổ sung ngoài EP/BVA/ST |

**Nguyên tắc:**
- EP và BVA là cặp: EP xác định boundary → BVA test điểm tại boundary đó
- EP và ST là cặp: EP đếm số lớp valid → ST viết scenario cho từng lớp
- EG **không thay thế** EP/BVA/ST — chỉ bổ sung sau khi 3 method kia đã chạy

## Test Case Contract

Mỗi test case phải tuân theo format:

```markdown
### [P{0-3}] TC-{MODULE}-{NNN}: {Title}

- **Platform:** {Tuỳ chọn — bỏ qua nếu spec không có yêu cầu multi-platform}
- **Category:** {Phân loại test case — xem quy tắc Category bên dưới}
- **Test Type:** {1 trong 12 loại}
- **Design Method:** {EP|BVA|ST|EG hoặc kết hợp}
- **Requirement:** {Tham chiếu requirement nguồn — xem quy tắc Requirement ID}
- **Precondition:** {điều kiện tiên quyết, hoặc "None"}
- **Test Steps:**
  1. {Bước 1}
  2. {Bước 2}
  ...
- **Test Data:** {dữ liệu cụ thể, không placeholder}
- **Expected Results:**
  1. {Kết quả tương ứng bước 1}
  2. {Kết quả tương ứng bước 2}
  ...
- **Notes:** {Source tag, assumption, dependency}
- **Status:** Not Run
- **Actual Result:**
- **Tester:**
```

### Test Type (12 loại)

Functional · Negative · Boundary · Validation · UI · Permission · Workflow · Security · Performance · Compatibility · Usability · Data Persistence

### Category (Phân loại test case)

Category dùng để nhóm các test case liên quan cùng chức năng/khu vực, giúp review và thực hiện test dễ dàng hơn.

**Cấu trúc:** `{Level 1} > {Level 2} > {Level 3}` (phân cách bằng `>`)
- Level 1 (bắt buộc): Nhóm chức năng chính (VD: Login Form, Shopping Cart)
- Level 2 (tuỳ chọn): Nhóm con chi tiết hơn (VD: Email Field, Save Button)
- Level 3 (tuỳ chọn): Chỉ dùng khi nhóm cấp 2 có >10 case và cần chia nhỏ hơn để dễ review

**Quy tắc gán:**
1. Nhóm theo chức năng/UI component mà test case kiểm tra
2. Nhất quán trong cùng spec — cùng component phải dùng chung Category
3. Tên dùng **tiếng Anh**, ngắn gọn, Title Case
4. Mỗi test case có **đúng 1 Category**
5. Category phải nhóm được **≥2 test case** — nếu chỉ 1 case → gộp lên level cha
6. Không lặp lại nội dung test case title — Category là nhóm, title là mô tả cụ thể
7. **Level 1 không được trùng tên nhóm test** (Navigation, Permission, UI, State/Flow, Logic, Performance, Security, Impact) — đây là tên nhóm kỹ thuật, không phải tên chức năng

**Cross-category** (test case liên quan nhiều component): gán theo **mục đích chính (action under test)**.
- VD: "Nhập email invalid + password ngắn + click Save → 3 lỗi" → `Login Form > Form Submission`
- VD: "Nhập email sai format" → `Login Form > Email Field`

**Thứ tự trong output:**
1. Cùng Category đặt liền kề nhau
2. Trong cùng Category: case chính → case thay đổi → theo độ phổ biến → theo luồng tự nhiên
3. Category con đặt ngay sau Category cha
4. Thứ tự giữa các Category Level 1 theo luồng sử dụng tự nhiên

### Quy tắc viết

- **Title**: Hành vi cụ thể. Cấm từ mơ hồ: "đúng", "bình thường", "hợp lệ" không kèm chi tiết
- **Test Steps**: Mỗi bước chỉ 1 action. Cấm gộp ("nhập username và click login" → tách 2 bước). Bước chỉ chứa thao tác, không chứa "verify/kiểm tra"
- **Expected Results**: Phải observable + verifiable. Cấm "hệ thống xử lý đúng", "hiển thị bình thường"
- **Test Data**: Dữ liệu cụ thể (VD: `email: test@example.com`). Cấm `{email}`, `{username}`. Với dữ liệu phụ thuộc vào nguồn tạo khác (VD: account để đăng nhập) → ghi rõ loại dữ liệu cần chuẩn bị (VD: account admin role)
- **Numbering**: Steps và Expected Results đánh số từ 1, liên tiếp, số lượng bằng nhau

### Execution Fields

| Field | Mặc định khi gen | Tester điền |
|-------|-------------------|-------------|
| **Status** | `Not Run` | Cập nhật theo kết quả thực tế |
| **Actual Result** | _(trống)_ | Ghi kết quả thực tế quan sát được |
| **Tester** | _(trống)_ | Tên/ID người thực hiện test |

**Status values:**

| Status | Ý nghĩa | Khi nào dùng |
|--------|----------|--------------|
| `Not Run` | Chưa thực hiện | Mặc định khi gen test case |
| `Passed` | Đạt | Actual result đúng expected |
| `Failed` | Không đạt | Actual result khác expected |
| `Blocked` | Bị chặn | Không thể execute (dependency/environment chưa sẵn sàng) |
| `Skipped` | Bỏ qua | Không cần test lần này (out of scope, deprioritized) |
| `In Progress` | Đang thực hiện | Tester đang test, chưa kết luận |

## Requirement ↔ Test Case Traceability

### Truy xuất 2 chiều

- **Requirement → Test Cases**: mỗi requirement ID mapping đến list test case IDs
- **Test Case → Requirement**: mỗi test case ghi rõ cover requirement nào

### Requirement ID

| Trường hợp | Format | Ví dụ |
|------------|--------|-------|
| Tài liệu có mã rõ ràng | Dùng trực tiếp | `FR-001`, `BR-001` |
| Tài liệu không có mã | `"Tên tài liệu" > "Danh mục"` | `"Payment Spec" > "Checkout Rules"` |
| Danh mục quá lớn | Thêm chỉ dẫn dòng | `"Payment Spec" > "Checkout Rules" > Line 45` |
| User nhập trực tiếp trong prompt | `[Prompt] > "Tóm tắt yêu cầu"` | `[Prompt] > "Giỏ hàng tối đa 99 items"` |
| High-level requirement | `[High-level] > "Feature" > "Sub-req"` | `[High-level] > "Checkout" > "Validate payment"` |

Sub-requirement từ high-level chưa được user confirm → đưa vào **Open Questions**.

**Coverage target: ≥ 95%** — Requirement không được cover → đưa vào Open Questions.

## Metadata Header

Mỗi file test case phải có YAML frontmatter ngay đầu file theo quy ước tại `references/output-conventions.md`.

```markdown
---
name: test-cases-{tên spec, kebab-case}
version: {version từ template}
description: {Tóm tắt 1 câu spec/feature nào đang được test}
based-on: {Đường dẫn tài liệu / URL}
author: {username}
created-at: {YYYY-MM-DD}
reviewer:
reviewed-at:
status: draft
---

# Test Cases: {Spec Name}
```

Xem `references/output-conventions.md` để biết đầy đủ quy tắc viết từng trường và quy tắc tăng version (semver).

## Output Structure

Xem template đầy đủ tại `templates/test.md`. Nếu dự án có `{template_dir}/testcase.md` → dùng file đó thay cho `templates/test.md` (cấu trúc, heading, Conventions); các rule trong `SKILL.md` (Test Case Contract, traceability, metadata) vẫn áp dụng.

Mọi file test case sinh ra theo đúng thứ tự:

1. YAML frontmatter
2. `# Test Cases: {Spec Name}`
3. `## Requirement Summary`
4. `## Open Questions` — **chỉ khi có** requirement chưa rõ, thiếu thông tin, hoặc sub-requirement chưa được user confirm. Mỗi item ghi rõ: câu hỏi + requirement liên quan + tại sao không thể viết test case. Không viết test case cho requirement còn trong Open Questions.
5. `## Conventions & Terminology` — bắt buộc cho file mới; lấy cấu trúc từ `templates/test.md`, **dịch sang cùng ngôn ngữ với test case**. Đặt trước Test Cases để người đọc nắm quy ước trước khi xem test.
6. `## Test Coverage Strategy`
7. `## Test Cases` (subsection theo coverage area + category)

## Workflow

### Chuẩn bị — Đọc input và context

Thực hiện trước khi sinh bất kỳ test case nào:

1. Xác định `{spec}` từ context (tên file, nội dung, hoặc user cung cấp). Nếu `{spec_dir}/testcases/{name}.md` (hoặc file kiểu cũ `{name}-{version}.md`) đã tồn tại → chuyển sang § Cập nhật test case đã có, trừ khi user yêu cầu rõ "tạo lại từ đầu"
2. Đọc requirement theo thứ tự ưu tiên:
   `{spec_dir}/SRS.md` → `{spec_dir}/BD.md` → `{spec_dir}/details/{detail}/requirements.md` (test cho detail cụ thể, hoặc spec không có SRS/BD) → input trực tiếp từ user
3. Nếu `{perspective_dir}/testcase.md` tồn tại → đọc ngay trước Phase 1 và áp dụng theo `shared/config.md` § Perspective (quan điểm test của dự án: nhóm case ưu tiên, mức chi tiết step, quy ước dữ liệu test)
4. Nếu có mockup URL / screenshot / wireframe → xem qua để hiểu UI flow và trạng thái màn hình
5. Áp dụng Gap Policy: phân loại gap nhỏ (ghi Open Questions, tiếp tục) vs gap lớn (dừng, hỏi user)

---

### Phase 1 — Sinh test case (theo thứ tự 8 nhóm)

**Bước 0 — Đọc `references/writing-principles.md` (1 lần trước khi viết bất kỳ case nào)**

Áp dụng xuyên suốt toàn bộ Phase 1.

Test case được sinh và tổ chức theo thứ tự:

```
1. Navigation          (nếu có)
2. Permission          (nếu có)
3. UI                  (nếu có)
4. State / Flow        (nếu có)
5. Logic
   ├─ Case invalid     (invalid classes + case biên + case exception)
   ├─ Case error       (blocking / flow-breaking errors)
   └─ Happy case       (tổ hợp valid input, full flow)
6. Performance         (nếu có)
7. Security            (nếu có)
8. Impact              (nếu có)
```

Mỗi nhóm chỉ áp dụng khi spec có liên quan — ghi rõ lý do nếu bỏ qua.

---

#### 1. Navigation

Tham khảo `references/navigation-cases.md` — lấy các case phù hợp với navigation structure của spec (menu, tab, breadcrumb, deep link, routing).

---

#### 2. Permission

Tham khảo `references/permission-cases.md` — lấy case theo role/workflow của spec (authentication, role-based access, workflow stage permission, resource-level permission).

---

#### 3. UI

**1 test case / (element × state)** — mỗi state hoặc biến thể khác nhau của 1 element là 1 test case riêng.

- **Step test**: mở màn hình / trigger đúng state → quan sát element
- **Expected result**: liệt kê từng hạng mục áp dụng: type, text/default value, style, state, animation, điều kiện hiển thị, hint/tooltip, datalist, responsive

---

#### 4. State / Flow

Đọc requirement/mockup, xác định:
- Trạng thái trước/sau mỗi thao tác (VD: chọn radio "Có" → input bổ sung hiện; "Không" → ẩn)
- Transition giữa các trạng thái (VD: button Submit chỉ enabled khi form valid; status Draft → Pending → Approved)
- Giữ/reset dữ liệu khi chuyển trạng thái hoặc quay lại bước trước

Không có suggestion file — phụ thuộc hoàn toàn vào business flow của requirement.

---

#### 5. Logic

##### Case invalid

**Bước 1 — EP: xác định invalid classes (requirement-specific)**

Với mỗi input field, phân lớp:
- Rỗng / thiếu (nếu required)
- Sai kiểu dữ liệu
- Sai format (email, phone, date...)
- Ngoài range cho phép (< min hoặc > max)
- Vi phạm business rule cụ thể của requirement

Mỗi lớp invalid → 1 test case riêng (isolate nguyên nhân).

**Bước 2 — Suggestion file làm completeness check**

Sau EP, đối chiếu với `references/invalid-cases.md`: "Có loại invalid nào phổ biến mà EP chưa nhận ra không?" → Bổ sung nếu thiếu, bỏ qua nếu đã có.

**Bước 3 — BVA: case biên cho mỗi lớp có range**

Lấy giá trị biên từ `references/boundary-cases.md` theo loại field → 4 điểm: min-1, min, max, max+1:
- min-1 và max+1 → Case biên invalid
- min và max → Happy case (valid)

**Bước 4 — EG: case exception**

Bổ sung sau EP+BVA, chỉ những case kinh nghiệm biết dễ vỡ: injection (SQL, XSS), unicode/emoji, chuỗi cực dài, precision lỗi, overflow. Tham khảo phần "Case exception" trong `references/invalid-cases.md`.

---

##### Case error

Tham khảo `references/abnormal-cases.md`. Phân loại case:

- **ST exception flow** (có thứ tự bước rõ ràng): refresh/back giữa form, session timeout, slow network, skip bước workflow, transition không hợp lệ
- **EG trigger đơn lẻ** (không có bước tuần tự): double-click submit, concurrent edit, disable JavaScript

---

##### Happy case

**Bước 1 — EP: xác định valid classes theo từng flow**

Xác định flow — mỗi flow là 1 tập input khác nhau:
- Flow 1 (basic): tập input chuẩn
- Flow 2 (alternate): thay thế ≥1 input bằng lựa chọn khác (nếu requirement có nhánh)

Với mỗi flow, với mỗi input, xác định các lớp valid: lớp tiêu biểu, lớp đặc biệt vẫn hợp lệ, biên min, biên max.

Kết quả EP: danh sách tổ hợp (valid class₁ × valid class₂ × ...). Mỗi tổ hợp = 1 happy case.

**Bước 2 — ST: viết scenario cho từng happy case**

Mỗi happy case là scenario hoàn chỉnh:
- Precondition: trạng thái ban đầu
- Steps: nhập các input với giá trị đại diện của valid class đã chọn
- Expected result: verify kết quả theo scope test (UI, DB, API response...)

Nếu nhiều happy case chỉ thay đổi value của 1 field → chỉ ghi điều chỉnh field đó, không lặp lại các field còn lại.

---

#### 6. Performance

Tham khảo `references/performance-cases.md` — load time, response time, concurrent users, large dataset.

---

#### 7. Security

Tham khảo `references/security-cases.md` — authentication, injection, XSS, CSRF, IDOR, data exposure.

---

#### 8. Impact

Tham khảo `references/impact-cases.md` — data propagation, permission propagation, config & cache, side effects.

---

### Phase 2 — Priority Assignment

Load `references/test-priority.md` (1 lần sau khi tất cả case đã sinh xong), gán P0/P1/P2/P3 cho toàn bộ case trong 1 pass.

Priority mặc định theo method:
- ST basic flow → P0
- EP valid core → P0/P1
- BVA (min, max valid) → P1; ST alternate flow → P1
- ST/EP invalid class → P1/P2; BVA (min-1, max+1 invalid) → P1/P2
- ST exception flow → P2; EG common → P2
- EG edge → P3

Kiểm tra phân bổ: P0 10–15%, P1 30–40%, P2 30–40%, P3 10–15%.

### Phase 3 — Deduplication

Không quét toàn bộ — chỉ kiểm tra tại **3 vùng giao đã biết trước**:

- **Vùng 1 — EP ↔ BVA** (trong Logic > Case invalid): EP "lớp invalid ngoài range" vs BVA "min-1/max+1" cho cùng 1 field → nếu trùng: giữ BVA (có giá trị cụ thể), bỏ EP class chung
- **Vùng 2 — Permission ↔ Security**: session expired/IDOR xuất hiện ở cả 2 nhóm → kiểm tra angle (Permission = user hợp lệ bị từ chối; Security = attacker cố bypass) → nếu angle khác nhau: giữ cả 2; nếu giống: merge
- **Vùng 3 — Happy case ↔ Impact**: "lưu thành công → hiển thị đúng ở màn kết quả" vs "lưu thành công → module B phản ánh data mới" → scope khác nhau → thường giữ cả 2; chỉ merge nếu expected result trùng

Sau khi xử lý 3 vùng, áp dụng Quality Check 5 câu hỏi cho toàn bộ case còn lại (xem `references/deduplication-rules.md`).

### Phase 4 — Quality Gate (nội bộ — không ghi vào output)

Chạy toàn bộ checklist tại `references/quality-gate.md`. Nếu phát hiện vấn đề → sửa trước khi output.

### Output

1. Lưu file `{spec_dir}/testcases/{name}.md` theo Output Structure
2. Hiển thị summary cho user
3. **Nếu có Open Questions** → thông báo cho user; khi user trả lời → bổ sung test case tương ứng (theo § Cập nhật test case đã có)

### Cập nhật test case đã có

Áp dụng khi file test case đã tồn tại và user yêu cầu cập nhật/bổ sung, requirement nguồn đã thay đổi, hoặc user trả lời Open Questions.

**Mục tiêu:** giữ ổn định TC ID và kết quả test đã chạy. Tester đối chiếu giữa các version bằng TC ID — đánh số lại hoặc sinh lại toàn bộ làm kết quả cũ mất nghĩa.

1. **Đọc bản hiện tại** — `{name}.md` (file kiểu cũ → xử lý theo § Phạm vi trước). File không nằm trong git (`git ls-files` không trả về) → hỏi user trước khi ghi đè, vì sửa trực tiếp sẽ mất bản cũ; đề nghị commit trước. Không tạo file sao lưu trong `testcases/` (lại thành bản lạc hậu dễ đọc nhầm). Lấy: danh sách TC (ID, Requirement, Category), số thứ tự lớn nhất của mỗi `{MODULE}` (tính cả TC đã bỏ), Open Questions còn mở, `based-on`.
2. **So sánh requirement** — đối chiếu requirement hiện tại với nguồn đã dùng cho bản cũ (`based-on`; nếu file nguồn nằm trong git, dùng lịch sử git để thấy thay đổi). Phân loại từng requirement: thêm mới / sửa / xoá / không đổi. Open Question cũ đã có câu trả lời → coi là requirement thêm mới. Không xác định được thay đổi (nguồn không còn, không có lịch sử) → đối chiếu từng TC với requirement hiện tại.
3. **Chỉ xử lý TC bị ảnh hưởng** — chạy Phase 1 (chỉ các nhóm liên quan) cho requirement thêm mới/sửa:

   | Requirement | Xử lý TC |
   |-------------|----------|
   | Thêm mới | Sinh TC mới |
   | Sửa | Sửa TC liên quan tại chỗ; sinh thêm nếu thay đổi tạo ra case mới; đánh dấu bỏ TC không còn đúng |
   | Xoá / ra khỏi scope | Đánh dấu bỏ TC liên quan |
   | Không đổi | Giữ nguyên toàn bộ, kể cả execution fields |

4. **Giữ ID** — TC cũ giữ nguyên ID kể cả khi sửa nội dung, priority hay Category. TC mới đánh số tiếp từ số lớn nhất của module ở bước 1. Không lấp số trống, không tái dùng ID của TC đã bỏ.
5. **Execution fields và Notes:**
   - TC không đổi: giữ `Status`, `Actual Result`, `Tester`.
   - TC sửa: reset `Status: Not Run`, xoá `Actual Result` và `Tester` (kết quả cũ không còn đúng với case mới); thêm vào Notes `Updated in v{version mới} — {thay đổi gì}`.
   - TC mới: giá trị mặc định; thêm vào Notes `Added in v{version mới}`.
6. **Đánh dấu bỏ** (không xoá khỏi file) — thêm `[REMOVED]` vào đầu title, đặt `Status: Skipped`, thêm vào Notes `Removed in v{version mới} — {lý do + requirement liên quan}`. Giữ nguyên vị trí. TC đã bỏ ở version trước giữ nguyên, không tính vào coverage.
7. **Phase 2–4 trên phạm vi thay đổi:**
   - Phase 2: chỉ gán priority cho TC mới/sửa. Phân bổ lệch → báo user, không đổi priority TC cũ để cân bằng.
   - Phase 3: dedup TC mới/sửa với TC cũ cùng Category.
   - Phase 4: chạy cho toàn file.
8. **Cập nhật phần chung** — Requirement Summary, Open Questions, Test Coverage Strategy khớp với requirement hiện tại.
9. **Version và lưu file** — tăng `version` theo `references/output-conventions.md` §2 (thêm/sửa/bỏ TC → Minor; chỉ sửa câu chữ → Patch); cập nhật `based-on` nếu nguồn đổi. Ghi đè trực tiếp `{spec_dir}/testcases/{name}.md`.
10. **Báo cáo user** — TC thêm (ID), TC sửa (ID + tóm tắt thay đổi), TC đánh dấu bỏ (ID + lý do), Open Questions mới hoặc đã đóng.

### Excel Export (khi user yêu cầu)

1. Xác định file markdown nguồn: `{spec_dir}/testcases/{name}.md`. `{version}` trong tên file xlsx lấy từ frontmatter của file này — file xlsx là bản chụp gửi tester, nên giữ version trong tên để phân biệt bản đã gửi
2. **Kiểm tra template**: `{template_dir}/testcase.xlsx` có tồn tại không

   **Trường hợp A — CÓ template**:
   ```bash
   python3 scripts/export_xls_with_template.py \
     --input "{spec_dir}/testcases/{name}.md" \
     --template "{template_dir}/testcase.xlsx" \
     --output "{spec_dir}/testcases/{name}-{version}.xlsx"
   ```

   **Trường hợp B — KHÔNG có template**:
   ```bash
   python3 scripts/export_xls.py \
     --input "{spec_dir}/testcases/{name}.md" \
     --output "{spec_dir}/testcases/{name}-{version}.xlsx"
   ```

3. File Excel gồm **2 sheets**:
   - **Overview**: Requirement Summary, Open Questions, Test Coverage Strategy, Conventions & Terminology
   - **Testcases**: Bảng test case với đầy đủ columns

4. Định dạng đặc biệt:
   - Cột "Status" có **dropdown**: `Not Run`, `Passed`, `Failed`, `Blocked`, `Skipped`, `In Progress`
   - Markdown styles → font style tương ứng: `**bold**`, `*italic*`, `__underline__`, `~~strikethrough~~`
   - Bảng (Traceability Matrix) → table có border, header bold + center
   - Priority cell tô màu nền: P0=đỏ, P1=cam, P2=xanh lá, P3=xanh dương

Xem chi tiết tại `docs/excel-template-guide.md`.

## Tài liệu tham khảo

> **Không đọc theo mặc định** — chỉ đọc theo hướng dẫn trong từng phase của Workflow.

| File | Dùng ở phase | Mục đích |
|------|-------------|---------|
| `references/writing-principles.md` | **Đầu Phase 1 — 1 lần** | Nguyên tắc viết test case, áp dụng xuyên suốt |
| `references/test-design-methods.md` | Phase 1 khi cần | Định nghĩa + ví dụ chi tiết 4 methods |
| `references/navigation-cases.md` | Phase 1 (nhóm 1) | Navigation cases |
| `references/permission-cases.md` | Phase 1 (nhóm 2) | Permission cases |
| `references/invalid-cases.md` | Phase 1 (Logic > Case invalid) | Completeness check EP + EG exception |
| `references/boundary-cases.md` | Phase 1 (Logic > Case invalid) | Value lookup cho BVA theo loại field |
| `references/abnormal-cases.md` | Phase 1 (Logic > Case error) | Suggestion cases cho Logic > Case error |
| `references/performance-cases.md` | Phase 1 (nhóm 6) | Performance cases |
| `references/security-cases.md` | Phase 1 (nhóm 7) | Security cases |
| `references/impact-cases.md` | Phase 1 (nhóm 8) | Impact cross-module cases |
| `references/test-priority.md` | Phase 2 | Gán priority P0–P3 |
| `references/deduplication-rules.md` | Phase 3 | Quy tắc loại trùng + 5-question quality check |
| `references/quality-gate.md` | Phase 4 | Quality gate checklist |
| `references/output-conventions.md` | Metadata Header | Quy ước YAML frontmatter và versioning semver |
| `templates/test.md` | Trước Output | Template output file test case |
| `scripts/export_xls.py` | Excel Export | Sinh Excel layout mặc định |
| `scripts/export_xls_with_template.py` | Excel Export | Sinh Excel theo template tuỳ chỉnh |
| `docs/excel-template-guide.md` | Excel Export | Hướng dẫn tạo Excel template |
