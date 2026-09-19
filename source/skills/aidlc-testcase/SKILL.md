---
name: aidlc-testcase
version: 1.6.0
license: Apache-2.0
author: TuyenNV <tuyennv.se@gmail.com>
description: >-
  Sinh test case chuyên nghiệp từ requirement/spec: áp dụng 4 phương pháp thiết kế
  (EP/BVA/ST/EG), truy xuất 2 chiều requirement ↔ test case, quality gate tự kiểm,
  deduplication, và xuất Excel (có hoặc không có template). Nhận đầu vào đa dạng:
  spec markdown, spreadsheet, mockup URL, screenshot, wireframe, hoặc yêu cầu
  viết tay trực tiếp trong prompt. Luôn dùng skill này khi người dùng đề cập đến:
  viết test case, tạo test, sinh test scenario, kiểm thử tính năng, QA cho
  spec/feature, bổ sung test cho fix bug, tạo test plan, export test case ra
  Excel — kể cả khi người dùng chỉ nói ngắn như "tạo test cho X", "gen test
  case", "viết test", hay "kiểm thử".
---

# aidlc test case

## Phạm vi

Sinh test case cho từng spec/feature, output tại:

```
docs/test/cases/{spec_name}.md
```

## Đầu vào

### Bắt buộc

- Tên spec/feature cần gen test case. **Nếu không có → hỏi lại user.**
- Nguồn requirement (ít nhất 1 trong các dạng sau):
  - `context/specs/{spec_name}/requirements.md` (ưu tiên cao nhất nếu tồn tại)
  - BRD, user story, acceptance criteria, ticket text
  - Spreadsheet (.xlsx, .csv)
  - File markdown/docx/pdf

### Tuỳ chọn

- `docs/test/perspective.md` — quan điểm test chung của dự án (nếu tồn tại, áp dụng bổ sung cho spec hiện tại)
- Live mockup/prototype URL
- Screenshot, wireframe, UI mockup (ảnh)
- Test case template có sẵn
- Test case cũ (`docs/test/cases/{spec_name}.md`) — khi bổ sung case cho fix bug

### Fix bug flow

Khi user yêu cầu gen test case cho fix bug:
1. Xác định bug thuộc spec/feature nào
2. Đọc test case cũ tại `docs/test/cases/{spec_name}.md`
3. Bổ sung case mới vào cuối file, không xoá/sửa case cũ
4. Đánh dấu case mới bằng comment `<!-- Added for bug fix: {mô tả ngắn} -->`

**Khi append bug fix, KHÔNG tạo lại** các section đã có: Requirement Summary, Test Coverage Strategy, Conventions & Terminology. Chỉ append test case mới. Nếu có Open Questions mới → thêm vào section Open Questions (hoặc tạo mới nếu chưa có).

## Nguyên tắc cốt lõi

### Độc lập với code

Quan điểm test **phải độc lập với implementation**. Test case dựa trên requirement và expected behavior, không dựa trên cách code được viết. Code có thể sai — test case là thước đo đúng/sai dựa trên spec.

### Gap Policy — áp dụng cho mọi loại input

Khi phát hiện gap ở **bất kỳ nguồn input nào** (requirement, spec, user story, mockup, screenshot, prompt):

- **Dừng lại ngay** — không tiếp tục sinh test case
- **Báo user** toàn bộ danh sách gap (gộp thành một lần, không hỏi lẻ)
- **Không ghi file** cho đến khi user xác nhận / làm rõ
- Sau khi user trả lời → tiếp tục, ghi các item còn mở vào `## Open Questions` trong file output

**Gap bao gồm:** requirement chưa rõ, conflict giữa các nguồn, thiếu thông tin để viết test case, sub-requirement chưa được confirm.

### Kiểm soát tương tác

- Gộp tất cả câu hỏi trong một lần hỏi, tránh hỏi lẻ từng cái
- Viết test case chỉ khi requirement đã rõ ràng
- Những gap user không trả lời được → ghi vào `## Open Questions`, không viết test case cho phần đó

## 4 phương pháp thiết kế test (áp dụng có hệ thống)

Áp dụng tuần tự, mỗi phương pháp bổ sung cho phương pháp trước:

```
EP (Equivalence Partitioning) → Phân lớp tương đương
    ↓
BVA (Boundary Value Analysis) → Phân tích giá trị biên
    ↓
ST (Scenario Testing) → Phương pháp kịch bản
    ↓
EG (Error Guessing) → Suy đoán lỗi
```

*(Xem `references/test-design-methods.md` nếu cần ví dụ chi tiết — đọc khi gặp case phức tạp, không đọc theo mặc định)*

## Mandatory Test Coverage Areas

Tuỳ thuộc tính năng/màn hình, **phải** cover tối thiểu các nhóm sau (bỏ qua nhóm nào không áp dụng nhưng phải ghi lý do):

| Nhóm | Mô tả | Khi nào áp dụng |
|------|--------|-----------------|
| **Navigation** | Điều hướng, routing, breadcrumb, menu, tab, deep link | Có UI navigation |
| **UI** | Style, type, điều kiện hiển thị, value, hint, label/text, placeholder, tooltip, validate, events | Có giao diện |
| **Response (API)** | Status code, response body, error response, timeout, retry | Có API call |
| **Data Flow** | User input → API request → DB storage → Hiển thị trên màn kết quả | Có luồng dữ liệu |
| **Performance** | Load time, response time, concurrent users, large dataset | Feature có yêu cầu performance hoặc high traffic |
| **Security** | Authentication, authorization, injection, XSS, CSRF, data exposure | Có xử lý dữ liệu nhạy cảm hoặc access control |
| **Impact** | Ảnh hưởng đến module/feature khác khi thay đổi | Feature có dependency với module khác |

### Test data cho mỗi case

Với mỗi input field/parameter, test các trường hợp:

| Loại | Mô tả |
|------|--------|
| **Đúng** | Dữ liệu hợp lệ, happy path |
| **Sai** | Dữ liệu không hợp lệ (format, type, logic) |
| **Biên** | Giá trị tại boundary (min, max, min-1, max+1) |
| **Đặc biệt** | Null, empty, special chars, unicode, emoji, SQL injection, XSS, extremely long, concurrent |

*(Xem `references/boundary-edge-case-checklist.md` nếu cần checklist đầy đủ — đọc khi gặp case phức tạp, không đọc theo mặc định)*

## Test Type

Mỗi test case phải được gán 1 trong 12 loại:

- Functional
- Negative
- Boundary
- Validation
- UI
- Permission
- Workflow
- Security
- Performance
- Compatibility
- Usability
- Data Persistence

## Priority & Distribution

### Tỷ lệ phân bổ mục tiêu

| Priority | Tỷ lệ | Nguồn chính |
|----------|--------|-------------|
| **P0** | 10–15% | Basic flow (ST) + core valid class (EP) |
| **P1** | 30–40% | Alternate flow + BVA + main invalid class |
| **P2** | 30–40% | Exception flow + common EG + negative cases |
| **P3** | 10–15% | Edge EG + compatibility + minor UX |

### Quy tắc gán priority

1. Xác định loại case → gán priority mặc định
2. Điều kiện tăng (+1): liên quan tiền, bảo mật, cao tần, history defect
3. Điều kiện giảm (-1): ít dùng, có fallback, chỉ UX
4. Clamp trong [P0, P3]

*(Xem `references/test-priority.md` nếu gặp case khó quyết định — không đọc theo mặc định)*

## Quality Gate (kiểm nhanh nội bộ — không xuất vào file output)

Sau khi sinh xong test case, kiểm nhanh:

```
□ Coverage ≥ 95% — mỗi requirement có ≥1 test case
□ P0 trong khoảng 10–15%
□ P1 trong khoảng 30–40%
□ Mỗi requirement được cover bởi ≥1 phương pháp thiết kế
□ 7 mandatory coverage areas đã được xem xét (có hoặc ghi lý do bỏ qua)
□ Không có test case "bịa" ngoài requirement
□ Không có test case trùng lặp semantic
□ Không có placeholder ({username}, {password}, ...) — phải dùng dữ liệu cụ thể
□ Số bước (Test Steps) = Số expected result
□ Mỗi case có đúng 1 mục đích rõ ràng
□ Mỗi test case có Category hợp lệ (không trống, đúng format nhiều cấp)
□ Test case cùng Category được đặt liền kề nhau trong output
```

Kiểm tra nội bộ. Nếu có vấn đề nghiêm trọng (coverage thiếu hẳn, placeholder còn sót) → sửa trước khi output. Kết quả không ghi vào file.

## Deduplication Rules

Áp dụng trong Phase 4 khi sinh test case — không cần pass riêng trước output. Tham khảo `references/deduplication-rules.md` nếu gặp trường hợp không chắc chắn.

Hai case bị coi là trùng khi **tất cả** giống nhau: module, role/context, preconditions, action under test, input category, expected result.

- **Merge** khi chỉ khác giá trị cụ thể → gộp vào Test Data của 1 case
- **Giữ riêng** khi khác role, workflow stage, validation rule, error message, severity, UI vs backend
- **Không** tạo thêm variant "khi đồng thời/hỗn hợp" nếu verify cùng mục tiêu — hỏi: "case mới verify gì khác so với case đã có?"

## Requirement ↔ Test Case Traceability

### Truy xuất 2 chiều

- **Requirement → Test Cases**: mỗi requirement ID mapping đến list test case IDs
- **Test Case → Requirement**: mỗi test case ghi rõ cover requirement nào

### Requirement ID

Xác định tham chiếu requirement dựa trên tài liệu nguồn:

1. **Tài liệu nguồn CÓ mã requirement rõ ràng** → sử dụng trực tiếp
   - Ví dụ: `FR-001`, `BR-001`, `GBR-001`, `REQ-001`, `US-001`
2. **Tài liệu nguồn KHÔNG có mã** → dùng format: `"Tên vắn tắt tài liệu" > "Danh mục"`
   - Ví dụ: `"Payment Spec" > "Checkout Rules"`, `"User Story #42" > "Validation"`
3. **Danh mục quá lớn (nhiều requirement cùng danh mục)** → thêm chỉ dẫn dòng/hàng
   - Ví dụ: `"Payment Spec" > "Checkout Rules" > Line 45`, `"BRD v2" > "Security" > Row 12`
4. **User nhập requirement trực tiếp trong prompt** (không có tài liệu) → dùng format: `[Prompt] > "Tóm tắt ngắn gọn yêu cầu"`
   - Ví dụ: `[Prompt] > "Login phải hỗ trợ 2FA"`, `[Prompt] > "Giỏ hàng tối đa 99 items"`
5. **User chỉ cung cấp high-level requirement** (mô tả tổng quát, chưa chi tiết) → AI tự phân rã thành các sub-requirement, dùng format: `[High-level] > "Feature" > "Sub-requirement"`
   - Ví dụ: `[High-level] > "Checkout" > "Validate payment method"`, `[High-level] > "Checkout" > "Calculate shipping fee"`
   - Sub-requirement chưa được user confirm → đưa vào **Open Questions**, không viết test case cho đến khi user xác nhận

### Coverage target: ≥ 95%

- Requirement không được cover → đưa vào **Open Questions**

## Live Mockup / Prototype URL Review

Khi user cung cấp URL:

1. Mở URL, ghi nhận page title, trạng thái load
2. Navigate qua pages/tabs/menus/buttons
3. Mở dropdown, modal, filter (non-destructive only)
4. Ghi nhận mọi UI element, states, fields, controls
5. So sánh với requirements — nếu phát hiện **gap** (thiếu, thừa, xung đột) → **dừng lại, báo user** danh sách gap trước khi tiếp tục. Không lưu gap analysis vào file output.
6. Không submit destructive actions trừ khi user cho phép rõ ràng

Khi không truy cập được (login required, broken, blank) → thông báo user, tiếp tục với requirement + screenshot.

## Test Case Contract

Mỗi test case phải tuân theo format:

```markdown
### [P{0-3}] TC-{MODULE}-{NNN}: {Title}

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

### Category (Phân loại test case)

Category dùng để nhóm các test case liên quan cùng chức năng/khu vực lại với nhau, giúp review và thực hiện test dễ dàng hơn.

#### Cấu trúc Category

Category hỗ trợ **nhiều cấp** (hierarchical), phân cách bằng dấu `>`:

```
{Level 1} > {Level 2} > {Level 3}
```

- **Level 1** (bắt buộc): Nhóm chức năng chính (ví dụ: Login Form, User Profile, Shopping Cart)
- **Level 2** (tuỳ chọn): Nhóm con chi tiết hơn (ví dụ: Email Field, Save Button, Filter Panel)
- **Level 3** (tuỳ chọn): Nhóm cháu nếu cần thiết (ví dụ: Format Validation, Click Event)

Ví dụ:
- `Login Form > Email Field > Format Validation`
- `Login Form > Save Button`
- `Checkout > Payment Method > Credit Card`
- `User Profile > Avatar Upload`

#### Quy tắc gán Category

1. **Dựa trên chức năng/UI component**: Nhóm theo thành phần UI hoặc business function mà test case kiểm tra
2. **Nhất quán trong cùng spec**: Các test case cùng kiểm tra 1 component/function phải dùng chung Category
3. **Granularity phù hợp**: Không quá chung (cả feature là 1 category) cũng không quá chi tiết (mỗi case 1 category)
4. **Tên Category dùng tiếng Anh**, ngắn gọn, dễ hiểu, dùng Title Case
5. **Mỗi test case chỉ có đúng 1 Category** — Category là công cụ tổ chức/nhóm, không phải tagging system

#### Cross-category (test case liên quan nhiều component)

Khi 1 test case thao tác với nhiều input/component cùng lúc (ví dụ: submit form với nhiều field invalid đồng thời), gán Category theo **mục đích chính (action under test)**, không gán theo từng input riêng lẻ:

- Xác định: test case này **kiểm tra hành vi gì?** → đó là Category
- Ví dụ:
  - "Nhập email invalid + password ngắn + click Save → 3 lỗi" → `Login Form > Form Submission` (mục đích: kiểm tra hành vi submit)
  - "Click Save khi form trống" → `Login Form > Form Submission`
  - "Nhập email sai format" → `Login Form > Email Field` (mục đích: kiểm tra validation email)
- **Không** tạo nhiều Category cho 1 case, **không** duplicate case sang nhiều nhóm

#### Nguyên tắc granularity cho Category

- Category phải **nhóm được ≥2 test case**. Nếu 1 category chỉ chứa 1 case → gộp lên level cha
- **Không lặp lại nội dung test case title** — Category là nhóm, title là mô tả cụ thể
- Thường dùng **2 cấp** là đủ. Chỉ dùng cấp 3 khi nhóm cấp 2 có >10 case và cần chia nhỏ hơn để dễ review
- Ví dụ tốt: `Login Form > Email Field` (nhóm 5 case validate email khác nhau)
- Ví dụ xấu: `Login Form > Email Field > Format Validation` (quá chi tiết, overlap với title)

#### Quy tắc sắp xếp theo Category

Trong output, các test case **phải được nhóm theo Category** và sắp xếp:

1. Cùng Category đặt liền kề nhau
2. Trong cùng Category, sắp xếp theo Priority (P0 → P3)
3. Category con (child) đặt ngay sau Category cha (parent)
4. Thứ tự giữa các Category level 1 theo luồng sử dụng tự nhiên (navigation flow) hoặc theo mức độ quan trọng

#### Hiển thị Category trong output

Trong file markdown output, thêm heading cho mỗi nhóm Category:

```markdown
## Test Cases

### Navigation

#### Login Form > Email Field

##### [P0] TC-LOGIN-001: ...
##### [P1] TC-LOGIN-002: ...

#### Login Form > Submit Button

##### [P1] TC-LOGIN-003: ...

### UI

#### User Profile > Avatar Upload

##### [P1] TC-PROF-001: ...
```

Lưu ý: Category heading sử dụng level heading thấp hơn coverage area heading.

### Execution Fields (tester điền khi thực hiện test)

| Field | Mặc định khi gen | Tester điền |
|-------|-------------------|-------------|
| **Status** | `Not Run` | Cập nhật theo kết quả thực tế |
| **Actual Result** | _(trống)_ | Ghi kết quả thực tế quan sát được |
| **Tester** | _(trống)_ | Tên/ID người thực hiện test |

### Status values

| Status | Ý nghĩa | Khi nào dùng |
|--------|----------|--------------|
| `Not Run` | Chưa thực hiện | Mặc định khi gen test case |
| `Passed` | Đạt | Actual result đúng expected |
| `Failed` | Không đạt | Actual result khác expected |
| `Blocked` | Bị chặn | Không thể execute (dependency/environment chưa sẵn sàng) |
| `Skipped` | Bỏ qua | Không cần test lần này (out of scope, deprioritized) |
| `In Progress` | Đang thực hiện | Tester đang test, chưa kết luận |

### Metadata Header

Mỗi file test case (markdown) phải có YAML frontmatter ngay đầu file (trước title):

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
---

# Test Cases: {Spec Name}
```

- **name**: tên output, format kebab-case, theo pattern có sẵn trong template (ví dụ: `test-cases-payment-checkout`)
- **version**: xử lý theo case:
  - **Tạo mới (create):** kế thừa nguyên giá trị `version` từ template tại thời điểm sinh. Không tự thay đổi.
  - **Cập nhật (update):** tăng version theo quy tắc semver tại mục [Output Versioning](#output-versioning). Version chỉ tăng, không giảm.
- **description**: mô tả ngắn 1 câu spec/feature nào đang được test — không lặp lại nội dung Requirement Summary (ví dụ: "Test cases cho chức năng thanh toán đơn hàng")
- **based-on**: đường dẫn đến file requirement nguồn (ví dụ: `context/specs/payment/requirements.md`) hoặc URL. Nếu user viết requirement trực tiếp trong prompt (không có tài liệu) → dùng giá trị `user prompt`
- **author**: tên user, xác định theo thứ tự ưu tiên:
  1. `git config user.name` (nếu có trong workspace)
  2. OS username (`whoami` / `$USER`)
  3. Tên user từ context/prompt của AI assistant (fallback cuối)
- **created-at**: ngày tạo file, AI tự điền theo ngày hiện tại (format `YYYY-MM-DD`)
- **reviewer**: để trống, reviewer sẽ tự điền tên
- **reviewed-at**: để trống, reviewer sẽ tự điền ngày review

Với file Excel: metadata header chỉ xuất hiện ở **sheet Overview**, ngay dưới doc title.

### Quy tắc viết

- **Title**: Hành vi cụ thể. Cấm từ mơ hồ: "đúng", "bình thường", "hợp lệ" không kèm chi tiết
- **Test Steps**: Mỗi bước chỉ 1 action. Cấm gộp ("nhập username và click login" → tách 2 bước). Bước chỉ chứa thao tác, không chứa "verify/kiểm tra"
- **Expected Results**: Phải observable + verifiable. Cấm "hệ thống xử lý đúng", "hiển thị bình thường"
- **Test Data**: Dữ liệu cụ thể (ví dụ: `email: test@example.com`). Cấm `{email}`, `{username}`. Với dữ liệu nhập phục thuộc vào nguồn tạo khác (VD: thông tin account để đăng nhập hệ thống - không có stesp tạo) chỉ cần nói là cần user nhập thông tin gì (VD: account admin role quản lý)
- **Numbering**: Steps và Expected Results đánh số từ 1, liên tiếp, số lượng bằng nhau

## Output Versioning

Trường `version` trong frontmatter tuân thủ semver (`MAJOR.MINOR.PATCH`).

- **Tạo mới**: kế thừa nguyên từ template — không thay đổi.
- **Cập nhật**: tăng theo mức độ: Patch (typo/formatting) → Minor (thêm/sửa section, coverage mới) → Major (đổi cấu trúc, breaking change). Version chỉ tăng, không giảm.

## Output Structure

Xem template đầy đủ tại `templates/test.md`.

### Các section trong output

Mọi file test case sinh ra theo đúng thứ tự sau:

1. YAML frontmatter (metadata header)
2. `# Test Cases: {Spec Name}`
3. `## Requirement Summary`
4. `## Open Questions` — **chỉ khi có** requirement chưa rõ, thiếu thông tin, hoặc sub-requirement chưa được user confirm. Mỗi item ghi rõ: câu hỏi + requirement liên quan + tại sao không thể viết test case. Không viết test case cho requirement còn trong Open Questions.
5. `## Test Coverage Strategy`
6. `## Test Cases` (với các subsection coverage area + category)
7. `## Conventions & Terminology` — bắt buộc cho **file mới**; Lấy cấu trúc từ `templates/test.md`, **dịch toàn bộ nội dung sang cùng ngôn ngữ với test case** (nếu test case tiếng Anh → section này tiếng Anh; tiếng Nhật → tiếng Nhật; ...). Không thêm/bớt mục, chỉ dịch.

## Workflow

### Phase 1: Intake & Context

1. Xác định spec/feature name (hỏi nếu thiếu)
2. Đọc `context/specs/{spec_name}/requirements.md` nếu tồn tại
3. Đọc `docs/test/perspective.md` nếu tồn tại (quan điểm test chung)
4. Đọc test case cũ `docs/test/cases/{spec_name}.md` nếu tồn tại (cho fix bug)
5. Nhận các input bổ sung: spreadsheet, mockup, URL, screenshot
6. **Không đọc** `references/` ở phase này — chỉ đọc khi Phase 4 gặp case thực sự cần tra cứu. Đọc `templates/test.md` trước Phase 6 để lấy cấu trúc output

### Phase 2: Requirement Analysis

1. Extract features, modules, screens, fields, actions, business rules
2. Gán tham chiếu requirement:
   - Nếu nguồn có mã rõ ràng (FR-xxx, BR-xxx, ...) → dùng trực tiếp
   - Nếu không có mã → dùng `"Tên vắn tắt tài liệu" > "Danh mục"`
   - Nếu danh mục quá lớn → thêm chỉ dẫn dòng/hàng: `"Doc" > "Category" > Line N`
   - Nếu user nhập trực tiếp trong prompt → `[Prompt] > "Tóm tắt yêu cầu"`
   - Nếu user chỉ cung cấp high-level → AI phân rã: `[High-level] > "Feature" > "Sub-requirement"`
3. Phân loại requirement theo module/area
4. Nhận diện gap (ambiguity, thiếu thông tin, conflict) → tổng hợp thành danh sách, **dừng lại báo user**, chờ xác nhận. Không tiếp tục và không ghi file cho đến khi user trả lời. Những item user không xác nhận được → ghi vào `## Open Questions`, bỏ qua khi viết test case.

### Phase 3: Mockup/Prototype Review (nếu có)

1. Mở URL hoặc đọc screenshot/wireframe
2. Ghi nhận UI elements, states, flows
3. So sánh với requirements → nếu phát hiện gap → **dừng lại, báo user** danh sách gap, chờ xác nhận trước khi tiếp tục

### Phase 4: Test Design

Áp dụng tuần tự EP → BVA → ST → EG cho mỗi requirement:

1. **EP**: Phân lớp tương đương cho mọi input (valid/invalid)
2. **BVA**: Test biên cho mỗi lớp tương đương
3. **ST**: Xây kịch bản basic/alternate/exception flow
4. **EG**: Bổ sung case theo kinh nghiệm + risk

Đảm bảo cover 7 mandatory areas (Navigation, UI, Response, Data Flow, Performance, Security, Impact).

**Kiểm soát P0 chủ động**: Trong khi sinh, giữ P0 ≤ 15% tổng số cases đã sinh. Nếu P0 đang vượt ngưỡng, downgrade case biên sang P1 trước khi tiếp tục. P0 = chỉ happy path cốt lõi hoặc security/money critical — không gán P0 cho mọi "important" case.

### Phase 5: Quality Gate (nội bộ — không ghi vào output)

1. Đếm nhanh: coverage ≥ 95%? % P0/P1 có đúng phân bổ?
2. Spot-check: có placeholder? có case trùng rõ ràng? steps = expected count?
3. Nếu phát hiện vấn đề nghiêm trọng (coverage thiếu hẳn, placeholder còn sót) → sửa trước khi output. Kết quả không ghi vào file.

### Phase 6: Output

1. Sinh file `docs/test/cases/{spec_name}.md` theo Output Structure
2. Nếu fix bug: append case mới vào file cũ
3. Hiển thị summary cho user
4. **Nếu có Open Questions** → hỏi user trả lời. Khi user trả lời → bổ sung test case tương ứng vào file
5. **Nếu skill `aidlc-checklist` có sẵn trong project** → kích hoạt để sinh `checklists/{spec_name}/test-{YYMMDD}.md`. Bỏ qua nếu skill không tồn tại.

### Phase 7: Excel Export (khi user yêu cầu)

Khi user yêu cầu tạo file Excel (bao gồm cả trường hợp export cho test case đã có sẵn trong `docs/test/cases/`):

1. Xác định file markdown nguồn: `docs/test/cases/{spec_name}.md`
2. **Kiểm tra template**: Xem file `docs/test/template.xlsx` có tồn tại không
3. **Chạy script phù hợp**:

   **Trường hợp A — CÓ template** (`docs/test/template.xlsx` tồn tại):
   ```bash
   python3 scripts/generate_excel_from_template.py \
     --input "docs/test/cases/{spec_name}.md" \
     --template "docs/test/template.xlsx" \
     --output "docs/test/cases/{spec_name}.xlsx"
   ```
   - Script đọc template, tìm shortcode trong sheet "Testcases", nhân bản template row cho mỗi test case
   - Nếu template có sheet "Overview" → thay thế shortcode trong đó
   - Nếu template không có sheet "Overview" → tự tạo sheet Overview mặc định
   - Giữ nguyên mọi style/format từ template

   **Trường hợp B — KHÔNG có template**:
   ```bash
   python3 scripts/generate_excel.py \
     --input "docs/test/cases/{spec_name}.md" \
     --output "docs/test/cases/{spec_name}.xlsx"
   ```

4. File Excel gồm **2 sheets**:
   - **Overview**: Chứa toàn bộ nội dung NGOẠI TRỪ danh sách test case (Requirement Summary, Open Questions, Test Coverage Strategy, Conventions & Terminology)
   - **Testcases**: Bảng test case với đầy đủ columns
5. Định dạng đặc biệt:
   - Cột "Status" trong sheet testcases có **dropdown** với các giá trị: `Not Run`, `Passed`, `Failed`, `Blocked`, `Skipped`, `In Progress`
   - Markdown styles được convert sang font style tương ứng trong Excel: `**bold**` → **bold**, `*italic*` → *italic*, `__underline__` → underline, `~~strikethrough~~` → strikethrough
   - Các mục dạng bảng (Traceability Matrix, Quality Gate Results) được render thành **table có border**, header bold + center
   - Priority cell tự động tô màu nền (P0=đỏ, P1=cam, P2=xanh lá, P3=xanh dương)

Xem chi tiết cách tạo template tại `docs/excel-template-guide.md`.

## Perspective File

Nếu `docs/test/perspective.md` tồn tại, nó chứa quan điểm test chung của dự án. Áp dụng bổ sung nhưng **phải cá nhân hoá cho spec hiện tại**:

- Không copy nguyên xi — điều chỉnh theo context của feature đang test
- Perspective chung + requirement cụ thể = test case cụ thể
- Nếu perspective conflict với requirement → requirement thắng

## Compatibility

Skill này hoạt động trên mọi nền tảng AI coding assistant:
- **Claude Code**: đặt tại `.claude/skills/aidlc-test-case/`
- **Cursor**: đặt tại `.cursor/skills/aidlc-test-case/` hoặc `.cursorrules`
- **Kiro**: đặt tại `.kiro/skills/aidlc-test-case/`
- **Codex**: đặt tại `.codex/skills/aidlc-test-case/`

## Tài liệu tham khảo

> **Không đọc theo mặc định** — chỉ đọc khi gặp case cụ thể cần tra cứu. Mọi guidance cần thiết cho trường hợp thông thường đã có inline ở trên.

- `references/test-design-methods.md` — 4 phương pháp thiết kế test chi tiết
- `references/test-priority.md` — Quy tắc priority và distribution
- `references/boundary-edge-case-checklist.md` — Checklist boundary/edge case
- `references/deduplication-rules.md` — Quy tắc loại bỏ trùng lặp
- `references/coverage-checklist.md` — QA coverage checklist
- `templates/test.md` — Template output file test case (bắt buộc đọc trước Phase 6)
- `scripts/generate_excel.py` — Script sinh file Excel từ test case markdown (layout mặc định)
- `scripts/generate_excel_from_template.py` — Script sinh file Excel theo template tuỳ chỉnh
- `docs/excel-template-guide.md` — Hướng dẫn tạo file Excel template với danh sách shortcode
