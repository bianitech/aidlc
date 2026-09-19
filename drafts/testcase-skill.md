### Output: docs/test/cases/{spec}/{spec}-{version}.md
### Input:
1. Nguồn requirement (ít nhất 1 trong các dạng sau):
- SRS, Basic Design, BRD, user story, acceptance criteria, hight level requirement, ... hoặc các input chwua requirement.
- Nếu user chỉ nhập tên spec, bạn ưu tiên tìm ở các thư mục docs/specs/{spec}/, context/specs/{spec}/

2. Tuỳ chọn
- docs/test/perspective.md — quan điểm test chung của dự án (nếu tồn tại, áp dụng bổ sung cho spec hiện tại)
- live mockup/prototype URL, screenshot, wireframe, UI mockup (ảnh)

Nếu `docs/test/perspective.md` tồn tại, nó chứa quan điểm test chung của dự án. Áp dụng bổ sung nhưng **phải cá nhân hoá cho spec hiện tại**:

- Không copy nguyên xi — điều chỉnh theo context của feature đang test
- Perspective chung + requirement cụ thể = test case cụ thể
- Nếu perspective conflict với requirement → requirement thắng

### Nguyên tắc cốt lõi
<Bỏ xung vào file nguyên tắc>

Quan điểm test nên độc lập với implementation. Test case dựa trên requirement và expected behavior, không dựa trên cách code được viết. Code có thể sai — test case là thước đo đúng/sai dựa trên spec. (không áp dụng nguyên tắc này nếu user nói gen testcase dựa vào code)

###  Gap Policy — áp dụng cho mọi loại input
Khi phát hiện gap ở bất kỳ nguồn input nào (requirement, spec, user story, mockup, screenshot, prompt):

Dừng lại ngay — không tiếp tục sinh test case
Báo user toàn bộ danh sách gap (gộp thành một lần, không hỏi lẻ)
Không ghi file cho đến khi user xác nhận / làm rõ
Sau khi user trả lời → tiếp tục, ghi các item còn mở vào ## Open Questions trong file output
Gap bao gồm: requirement chưa rõ, conflict giữa các nguồn, thiếu thông tin để viết test case, sub-requirement chưa được confirm

###  Kiểm soát tương tác
Chỉ hỏi khi gap hoặc các vấn đề gây block không thể làm tiếp.
Gộp tất cả câu hỏi trong một lần hỏi, tránh hỏi lẻ từng cái
Những gap user không trả lời được → ghi vào ## Open Questions, không viết test case cho phần đó
Viết test case chỉ khi requirement đã rõ ràng, Những phần phồng rõ ràng đưa vào Open Questions

### Requirement ↔ Test Case Traceability
Truy xuất 2 chiều
Requirement → Test Cases: mỗi requirement ID mapping đến list test case IDs
Test Case → Requirement: mỗi test case ghi rõ cover requirement nào
Requirement ID
Xác định tham chiếu requirement dựa trên tài liệu nguồn:

Tài liệu nguồn CÓ mã requirement rõ ràng → sử dụng trực tiếp
Ví dụ: FR-001, BR-001, GBR-001, REQ-001, US-001
Tài liệu nguồn KHÔNG có mã → dùng format: "Tên vắn tắt tài liệu" > "Danh mục"
Ví dụ: "Payment Spec" > "Checkout Rules", "User Story #42" > "Validation"
Danh mục quá lớn (nhiều requirement cùng danh mục) → thêm chỉ dẫn dòng/hàng
Ví dụ: "Payment Spec" > "Checkout Rules" > Line 45, "BRD v2" > "Security" > Row 12
User nhập requirement trực tiếp trong prompt (không có tài liệu) → dùng format: [Prompt] > "Tóm tắt ngắn gọn yêu cầu"
Ví dụ: [Prompt] > "Login phải hỗ trợ 2FA", [Prompt] > "Giỏ hàng tối đa 99 items"
User chỉ cung cấp high-level requirement (mô tả tổng quát, chưa chi tiết) → AI tự phân rã thành các sub-requirement, dùng format: [High-level] > "Feature" > "Sub-requirement"
Ví dụ: [High-level] > "Checkout" > "Validate payment method", [High-level] > "Checkout" > "Calculate shipping fee"
Sub-requirement chưa được user confirm → đưa vào Open Questions, không viết test case cho đến khi user xác nhận
Coverage target: ≥ 95%
Requirement không được cover → đưa vào Open Questions

### Test Case Contract
Mỗi test case phải tuân theo format:

### [P{0-3}] TC-{MODULE}-{NNN}: {Title}
- **Flatform:** {Optinal - Có thể bỏ qua nếu testcase chỉ cho 1 flatforn}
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

### Category (Phân loại test case)
Category dùng để nhóm các test case liên quan cùng chức năng/khu vực lại với nhau, giúp review và thực hiện test dễ dàng hơn.

Cấu trúc Category
Category hỗ trợ nhiều cấp (hierarchical), phân cách bằng dấu >:

{Level 1} > {Level 2} > {Level 3}
Level 1 (bắt buộc): Nhóm chức năng chính (ví dụ: Login Form, User Profile, Shopping Cart)
Level 2 (tuỳ chọn): Nhóm con chi tiết hơn (ví dụ: Email Field, Save Button, Filter Panel)
Level 3 (tuỳ chọn): Nhóm cháu nếu cần thiết (ví dụ: Format Validation, Click Event)

Ví dụ:
Login Form > Email Field > Required Validation
Login Form > Save Button
Checkout > Payment Method > Credit Card
User Profile > Avatar Upload

Quy tắc gán Category
Dựa trên chức năng/UI component: Nhóm theo thành phần UI hoặc business function mà test case kiểm tra
Nhất quán trong cùng spec: Các test case cùng kiểm tra 1 component/function phải dùng chung Category
Granularity phù hợp: Không quá chung (cả feature là 1 category) cũng không quá chi tiết (mỗi case 1 category)
Tên Category dùng tiếng Anh, ngắn gọn, dễ hiểu, dùng Title Case
Mỗi test case chỉ có đúng 1 Category — Category là công cụ tổ chức/nhóm, không phải tagging system

Cross-category (test case liên quan nhiều component)
Khi 1 test case thao tác với nhiều input/component cùng lúc (ví dụ: submit form với nhiều field invalid đồng thời), gán Category theo mục đích chính (action under test), không gán theo từng input riêng lẻ:

Xác định: test case này kiểm tra hành vi gì? → đó là Category
Ví dụ:
"Nhập email invalid + password ngắn + click Save → 3 lỗi" → Login Form > Form Submission (mục đích: kiểm tra hành vi submit)
"Click Save khi form trống" → Login Form > Form Submission
"Nhập email sai format" → Login Form > Email Field (mục đích: kiểm tra validation email)
Không tạo nhiều Category cho 1 case

Nguyên tắc granularity cho Category
Category phải nhóm được ≥2 test case. Nếu 1 category chỉ chứa 1 case → gộp lên level cha
Không lặp lại nội dung test case title — Category là nhóm, title là mô tả cụ thể
Thường dùng 2 cấp là đủ. Chỉ dùng cấp 3 khi nhóm cấp 2 có >10 case và cần chia nhỏ hơn để dễ review
Ví dụ tốt: Login Form > Email Field (nhóm 5 case validate email khác nhau)
Ví dụ xấu: Login Form > Email Field > Format Validation (quá chi tiết, overlap với title)

### Quy tắc sắp xếp testcase
- Tuân theo thứ tự danh mục
- Trong cùng 1 danh mục
        + Cùng Category đặt liền kề nhau
        + Category con (child) đặt ngay sau Category cha (parent)
        + Trong cùng 1 Category thì theo case chính > phụ (các case thay đổi của case chính) > theo độ phổ biến (VD: validate required > format) > theo luồng sử dụng tự nhiên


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
{cần hoàn thiện xem drafts\testcase-reference-flow-proposal.md}

### Output
lưu vào output chỉ định
Hiển thị summary cho user
**Nếu có Open Questions** → Thông báo cho user
**Nếu skill `aidlc-checklist` có sẵn trong project** → kích hoạt để sinh `checklists/{spec_name}/test-{YYMMDD}.md`. Bỏ qua nếu skill không tồn tại.

### Excel Export (khi user yêu cầu)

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
