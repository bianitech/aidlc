# Hướng dẫn tạo Excel Template cho Test Case Export

## Tổng quan

File template Excel (`docs/test/template.xlsx`) cho phép tuỳ chỉnh format output khi export test case sang Excel. Script sẽ đọc template, tìm các shortcode, và thay thế bằng dữ liệu thực từ file markdown test case.

## Cấu trúc Template

Template gồm **2 sheets**:

| Sheet | Bắt buộc | Mô tả |
|-------|----------|--------|
| **Testcases** | ✅ Required | Bảng danh sách test case — chứa header row + 1 template row với shortcodes |
| **Overview** | ❌ Optional | Thông tin tổng quan — nếu không có, script tự tạo mặc định |

## Sheet "Testcases"

### Cấu trúc

Sheet Testcases cần có:
1. **Header row**: Tiêu đề cột (có thể tuỳ chỉnh tên, style, font, color)
2. **Template row**: Dòng ngay dưới header, chứa các shortcode — script sẽ nhân bản dòng này cho mỗi test case

### Ví dụ layout

| Row | A | B | C | D | E | ... |
|-----|---|---|---|---|---|-----|
| 1 | No | Test Case ID | Category | Title | Priority | ... |
| 2 | {no} | {id} | {category} | {title} | {priority} | ... |

- **Row 1** = Header (style tuỳ ý: bold, color, background, border...)
- **Row 2** = Template row (chứa shortcode, style của row này sẽ được copy cho mọi data row)

### Shortcodes cho Test Case (sheet Testcases)

| Shortcode | Mô tả | Ví dụ giá trị |
|-----------|--------|----------------|
| `{no}` | Số thứ tự (tự tăng từ 1) | `1`, `2`, `3` |
| `{id}` | Test case ID | `TC-LOGIN-001` |
| `{category}` | Phân loại test case (đầy đủ) | `Login Form > Email Field > Validation` |
| `{category_level1}` | Category cấp 1 | `Login Form` |
| `{category_level2}` | Category cấp 2 | `Email Field` |
| `{category_level3}` | Category cấp 3 | `Validation` |
| `{title}` | Tiêu đề test case | `Verify login with valid credentials` |
| `{priority}` | Mức ưu tiên (tự động tô màu) | `P0`, `P1`, `P2`, `P3` |
| `{test_type}` | Loại test | `Functional`, `Boundary`, `Security` |
| `{design_method}` | Phương pháp thiết kế | `EP`, `BVA`, `ST`, `EG` |
| `{requirement}` | Tham chiếu requirement nguồn | `FR-001`, `"Spec" > "Section"` |
| `{precondition}` | Điều kiện tiên quyết | `User đã đăng nhập` |
| `{test_steps}` | Các bước thực hiện (multi-line) | `1. Mở trang login\n2. Nhập email` |
| `{test_data}` | Dữ liệu test cụ thể | `email: test@example.com` |
| `{expected_results}` | Kết quả mong đợi (multi-line) | `1. Trang login hiển thị\n2. Field email nhận giá trị` |
| `{notes}` | Ghi chú bổ sung | `Source: EP, Assumption: ...` |
| `{status}` | Trạng thái test (có dropdown) | `Not Run` |
| `{actual_result}` | Kết quả thực tế (tester điền) | _(trống)_ |
| `{tester}` | Người thực hiện test (tester điền) | _(trống)_ |

### Quy tắc

- Bạn **không cần** sử dụng tất cả shortcode — chỉ đặt shortcode cho cột bạn muốn hiển thị
- Thứ tự cột **hoàn toàn tuỳ ý** — đặt shortcode ở cột nào thì data sẽ xuất hiện ở cột đó
- Style (font, color, border, background, alignment) của template row sẽ được áp dụng cho toàn bộ data rows
- Shortcode `{priority}` sẽ tự động override màu nền theo mức ưu tiên (P0=đỏ, P1=cam, P2=xanh lá, P3=xanh dương)
- Shortcode `{status}` sẽ tự động thêm dropdown validation

## Sheet "Overview"

### Nếu có trong template

Script sẽ quét toàn bộ cells trong sheet Overview và thay thế shortcode bằng giá trị thực. Bạn có thể tự do thiết kế layout.

### Nếu không có trong template

Script sẽ **tự động tạo** sheet Overview với layout mặc định gồm:
- Document title
- Metadata (version, based_on, author, created_at, reviewer)
- Test summary (total, P0-P3 counts)
- Tất cả overview sections từ file markdown

### Shortcodes cho Overview / Metadata

| Shortcode | Mô tả | Ví dụ giá trị |
|-----------|--------|----------------|
| `{version}` | Version từ frontmatter | `1.2.0` |
| `{based_on}` | Đường dẫn tài liệu nguồn | `context/specs/login/requirements.md` |
| `{author}` | Tên tác giả | `TuyenNV` |
| `{created_at}` | Ngày tạo file test case | `2026-08-11` |
| `{reviewer}` | Tên reviewer (thường trống) | _(trống)_ |
| `{reviewed_at}` | Ngày review (thường trống) | _(trống)_ |
| `{spec_name}` | Tên spec/feature | `Login Feature` |
| `{doc_title}` | Tiêu đề document đầy đủ | `Test Cases: Login Feature` |
| `{date}` | Ngày export (ngày chạy script) | `2026-08-11` |

### Shortcodes thống kê

| Shortcode | Mô tả | Ví dụ giá trị |
|-----------|--------|----------------|
| `{total_cases}` | Tổng số test case | `45` |
| `{p0_count}` | Số lượng P0 | `5` |
| `{p1_count}` | Số lượng P1 | `18` |
| `{p2_count}` | Số lượng P2 | `15` |
| `{p3_count}` | Số lượng P3 | `7` |
| `{p0_percent}` | Tỷ lệ P0 | `11.1%` |
| `{p1_percent}` | Tỷ lệ P1 | `40.0%` |
| `{p2_percent}` | Tỷ lệ P2 | `33.3%` |
| `{p3_percent}` | Tỷ lệ P3 | `15.6%` |

### Shortcodes nội dung section

Dùng để chèn toàn bộ nội dung một section từ file markdown:

| Shortcode | Section nguồn |
|-----------|---------------|
| `{requirement_summary}` | Requirement Summary |
| `{assumptions}` | Assumptions |
| `{clarifications}` | Clarifications Needed |
| `{coverage_strategy}` | Test Coverage Strategy |
| `{traceability_matrix}` | Traceability Matrix |
| `{quality_gate}` | Quality Gate Results |
| `{conventions}` | Conventions & Terminology |
| `{missing_requirements}` | Missing/Unclear Requirements |
| `{suggested_improvements}` | Suggested Improvements |
| `{gap_analysis}` | Requirement vs Mockup Gap Analysis |
| `{mockup_observation}` | Live Mockup Observation Summary |

> **Lưu ý**: Section "Conventions & Terminology" (`{conventions}`) là bắt buộc trong output — template mặc định (`templates/test.xlsx`) đã bao gồm section này trong sheet Overview.

## Cách sử dụng

### Lệnh chạy

```bash
python3 scripts/generate_excel_from_template.py \
    --input "docs/test/cases/{spec_name}.md" \
    --template "docs/test/template.xlsx" \
    --output "docs/test/cases/{spec_name}.xlsx"
```

### Tham số

| Tham số | Viết tắt | Bắt buộc | Mô tả |
|---------|----------|----------|--------|
| `--input` | `-i` | ✅ | Đường dẫn file markdown test case |
| `--template` | `-t` | ✅ | Đường dẫn file Excel template |
| `--output` | `-o` | ✅ | Đường dẫn file Excel đầu ra |

### Logic xử lý

1. Đọc và parse file markdown test case
2. Load file template Excel
3. Tìm sheet "Testcases" → xác định template row (dòng chứa shortcode)
4. Nhân bản template row cho mỗi test case, thay shortcode bằng giá trị thực
5. Xử lý sheet "Overview" (thay shortcode hoặc tạo mới nếu không có)
6. Áp dụng priority color coding + status dropdown
7. Lưu file output

## Ví dụ Template

### Template đơn giản (chỉ Testcases)

Tạo file `.xlsx` với 1 sheet tên "Testcases":

| Row 1 (Header) | STT | ID | Tên TC | Ưu tiên | Bước thực hiện | Kết quả mong đợi | Trạng thái |
|---|---|---|---|---|---|---|---|
| Row 2 (Template) | {no} | {id} | {title} | {priority} | {test_steps} | {expected_results} | {status} |

### Template đầy đủ (cả 2 sheets)

**Sheet "Testcases"**: Như trên nhưng đầy đủ cột.

**Sheet "Overview"**:

| Row | A | B |
|-----|---|---|
| 1 | **Test Report** | |
| 2 | Version: | {version} |
| 3 | Based-on: | {based_on} |
| 4 | Author: | {author} |
| 5 | Date: | {created_at} |
| 6 | Export date: | {date} |
| 7 | | |
| 8 | **Summary** | |
| 9 | Total cases: | {total_cases} |
| 10 | P0: | {p0_count} ({p0_percent}) |
| 11 | P1: | {p1_count} ({p1_percent}) |
| 12 | P2: | {p2_count} ({p2_percent}) |
| 13 | P3: | {p3_count} ({p3_percent}) |

## Lưu ý

- Template chỉ cần tạo **1 lần**, dùng lại cho tất cả spec
- Style/format trong template được giữ nguyên — tuỳ chỉnh giao diện thoải mái
- Nếu không có template, dùng script `generate_excel.py` (export mặc định không cần template)
- Shortcode phải viết đúng chính tả, có dấu `{` và `}` bao quanh
- Shortcode không phân biệt hoa thường cho tên (nhưng nên giữ lowercase)
- Một cell có thể chứa **nhiều shortcode** kết hợp text tĩnh, ví dụ: `P{priority} - {title}`

## Gộp nhiều shortcode trong 1 cell

Bạn hoàn toàn có thể gộp nhiều shortcode vào chung 1 cell. Script sẽ thay thế tuần tự tất cả shortcode tìm thấy.

### Ví dụ gộp

| Cách viết trong cell | Kết quả |
|---------------------|---------|
| `{precondition}{nl}{test_steps}{nl}{test_data}` | 3 field cách nhau bởi dòng mới |
| `[{priority}] {title}` | `[P1] Verify login with valid email` |
| `Steps:{nl}{test_steps}{nl}{hr}{nl}Data: {test_data}` | Steps + separator + Data |
| `{id} - {category}` | `TC-LOGIN-001 - Login Form > Email Field` |

### Shortcodes tiện ích (separator / format)

| Shortcode | Mô tả | Output |
|-----------|--------|--------|
| `{nl}` | Xuống dòng (newline) | Ký tự `\n` trong cell |
| `{hr}` | Dấu gạch ngang phân cách | `───────────` |
| `{tab}` | Tab | Ký tự tab |

### Mẹo

- Dùng `{nl}` để tạo line break giữa các field khi gộp (tương đương Alt+Enter trong Excel)
- Dùng `{hr}` để tạo visual separator giữa các phần trong cùng 1 cell
- Có thể mix text tĩnh + shortcode thoải mái: `Precondition: {precondition}{nl}Steps: {test_steps}`
- Cell có wrap text sẽ hiển thị các dòng riêng biệt trong Excel

## Category Level Shortcodes

Category trong test case có cấu trúc nhiều cấp phân cách bởi `>`, ví dụ:

```
Login Form > Email Field > Format Validation
```

Bạn có thể dùng `{category}` để lấy toàn bộ, hoặc tách từng level ra các cell riêng:

| Shortcode | Giá trị (với category trên) |
|-----------|----------------------------|
| `{category}` | `Login Form > Email Field > Format Validation` |
| `{category_level1}` | `Login Form` |
| `{category_level2}` | `Email Field` |
| `{category_level3}` | `Format Validation` |
| `{category_level4}` | _(trống — không tồn tại)_ |

### Ví dụ layout tách category

| Col A | Col B | Col C | Col D |
|-------|-------|-------|-------|
| Module | Feature | Sub-feature | Title |
| {category_level1} | {category_level2} | {category_level3} | {title} |

### Quy tắc

- `{category_levelN}` với N > số level thực tế → trả về chuỗi rỗng
- Level được tách bằng ký tự `>` và trim khoảng trắng
- Có thể dùng đồng thời `{category}` và `{category_levelN}` trong cùng template (ở các cell khác nhau)
