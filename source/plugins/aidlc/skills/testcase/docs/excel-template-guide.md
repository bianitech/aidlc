# Hướng dẫn tạo Excel Template cho Test Case Export

## Tổng quan

File template Excel (`docs/templates/testcase.xlsx`) cho phép tuỳ chỉnh format output khi export test case sang Excel. Script đọc template, tìm các shortcode, và thay thế bằng dữ liệu thực từ file markdown test case.

## Cấu trúc Template

Template gồm **2 sheets**:

| Sheet | Bắt buộc | Mô tả |
|-------|----------|--------|
| **Testcases** | ✅ Required | Bảng danh sách test case — chứa header row + 1 template row với shortcodes |
| **Overview** | ❌ Optional | Thông tin tổng quan — nếu không có, script tự tạo layout mặc định |

## Sheet "Testcases"

### Cấu trúc

Sheet Testcases cần có:
1. **Header row**: Tiêu đề cột (tuỳ chỉnh tên, style, font, color thoải mái)
2. **Template row**: Dòng ngay dưới header, chứa các shortcode — script nhân bản dòng này cho mỗi test case

### Ví dụ layout

| Row | A | B | C | D | E | F | ... |
|-----|---|---|---|---|---|---|-----|
| 1 | No | ID | Platform | Category | Title | Priority | ... |
| 2 | {no} | {id} | {platform} | {category} | {title} | {priority} | ... |

- **Row 1** = Header (style tuỳ ý)
- **Row 2** = Template row (style của row này được copy cho mọi data row)

### Shortcodes cho Test Case

Thứ tự contract trong file markdown:

| Shortcode | Mô tả | Ghi chú |
|-----------|--------|---------|
| `{no}` | Số thứ tự tự tăng | `1`, `2`, `3` |
| `{id}` | Test case ID | `TC-LOGIN-001` |
| `{platform}` | Platform mục tiêu | Trống nếu spec không có multi-platform |
| `{category}` | Category đầy đủ | `Login Form > Email Field` |
| `{category_level1}` | Category cấp 1 | `Login Form` |
| `{category_level2}` | Category cấp 2 | `Email Field` |
| `{category_level3}` | Category cấp 3 | `Validation` |
| `{title}` | Tiêu đề test case | `Verify login with valid credentials` |
| `{priority}` | Mức ưu tiên (tự tô màu) | `P0`, `P1`, `P2`, `P3` |
| `{test_type}` | Loại test | `Functional`, `Boundary`, `Security` |
| `{design_method}` | Phương pháp thiết kế | `EP`, `BVA`, `ST`, `EG` |
| `{requirement}` | Tham chiếu requirement | `FR-001`, `"Spec" > "Section"` |
| `{precondition}` | Điều kiện tiên quyết | `User đã đăng nhập` |
| `{test_steps}` | Các bước thực hiện (multi-line) | `1. Mở trang login\n2. Nhập email` |
| `{test_data}` | Dữ liệu test cụ thể | `email: test@example.com` |
| `{expected_results}` | Kết quả mong đợi (multi-line) | `1. Trang login hiển thị` |
| `{notes}` | Ghi chú bổ sung | `Source: EP, Assumption: ...` |
| `{status}` | Trạng thái test (có dropdown) | `Not Run` |
| `{actual_result}` | Kết quả thực tế (tester điền) | _(trống)_ |
| `{tester}` | Người thực hiện (tester điền) | _(trống)_ |

### Quy tắc

- Không cần dùng hết shortcode — chỉ đặt shortcode cho cột bạn muốn hiển thị
- Thứ tự cột hoàn toàn tuỳ ý — shortcode ở cột nào thì data xuất hiện ở cột đó
- Style của template row (font, color, border, alignment) được copy cho toàn bộ data rows
- `{priority}` tự động override màu nền: P0=đỏ, P1=cam, P2=xanh lá, P3=xanh dương
- `{status}` tự động thêm dropdown validation
- `{platform}` để trống nếu spec không có yêu cầu multi-platform

## Sheet "Overview"

### Nếu có trong template

Script quét toàn bộ cells và thay thế shortcode bằng giá trị thực. Bạn tự do thiết kế layout.

### Nếu không có trong template

Script tự động tạo sheet Overview với layout mặc định gồm: document title, metadata, test summary (total, P0–P3 counts), và tất cả overview sections từ file markdown.

### Shortcodes metadata

| Shortcode | Mô tả | Ví dụ |
|-----------|--------|-------|
| `{doc_title}` | Tiêu đề document đầy đủ | `Test Cases: Payment Checkout` |
| `{spec_name}` | Tên spec/feature | `Payment Checkout` |
| `{version}` | Version từ frontmatter | `1.2.0` |
| `{based_on}` | Đường dẫn tài liệu nguồn | `docs/specs/payment/details/web/requirements.md` |
| `{author}` | Tên tác giả | `TuyenNV` |
| `{created_at}` | Ngày tạo file test case | `2026-09-19` |
| `{reviewer}` | Tên reviewer | _(trống)_ |
| `{reviewed_at}` | Ngày review | _(trống)_ |
| `{date}` | Ngày export (ngày chạy script) | `2026-09-19` |

### Shortcodes thống kê

| Shortcode | Mô tả | Ví dụ |
|-----------|--------|-------|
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

Chèn toàn bộ nội dung một section từ file markdown. Tương ứng với 4 section được sinh ra bởi skill:

| Shortcode | Section nguồn | Ghi chú |
|-----------|---------------|---------|
| `{requirement_summary}` | Requirement Summary | Luôn có |
| `{open_questions}` | Open Questions | Chỉ có khi có gap/câu hỏi còn mở |
| `{coverage_strategy}` | Test Coverage Strategy | Luôn có |
| `{conventions}` | Conventions & Terminology | Luôn có |

## Cách sử dụng

### Lệnh chạy

```bash
python3 scripts/export_xls_with_template.py \
    --input "docs/specs/{spec}/testcases/{name}-{version}.md" \
    --template "docs/templates/testcase.xlsx" \
    --output "docs/specs/{spec}/testcases/{name}-{version}.xlsx"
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

### Template tối giản (chỉ Testcases)

Tạo file `.xlsx` với 1 sheet tên "Testcases":

| Row 1 (Header) | STT | ID | Platform | Tên TC | Ưu tiên | Bước thực hiện | Kết quả mong đợi | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| Row 2 (Template) | {no} | {id} | {platform} | {title} | {priority} | {test_steps} | {expected_results} | {status} |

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
| 14 | | |
| 15 | **Requirement Summary** | |
| 16 | {requirement_summary} | |
| 17 | **Open Questions** | |
| 18 | {open_questions} | |

## Gộp nhiều shortcode trong 1 cell

Script thay thế tuần tự tất cả shortcode trong cùng một cell.

| Cách viết trong cell | Kết quả |
|---------------------|---------|
| `{precondition}{nl}{test_steps}{nl}{test_data}` | 3 field cách nhau bởi dòng mới |
| `[{priority}] {title}` | `[P1] Verify login with valid email` |
| `Steps:{nl}{test_steps}{nl}{hr}{nl}Data: {test_data}` | Steps + separator + Data |
| `{id} - {category}` | `TC-LOGIN-001 - Login Form > Email Field` |

### Shortcodes tiện ích

| Shortcode | Mô tả | Output |
|-----------|--------|--------|
| `{nl}` | Xuống dòng | Ký tự `\n` trong cell |
| `{hr}` | Dấu gạch ngang phân cách | `───────────` |
| `{tab}` | Tab | Ký tự tab |

## Category Level Shortcodes

Category có cấu trúc nhiều cấp phân cách bởi `>`, ví dụ: `Login Form > Email Field > Format Validation`

| Shortcode | Giá trị (với category trên) |
|-----------|----------------------------|
| `{category}` | `Login Form > Email Field > Format Validation` |
| `{category_level1}` | `Login Form` |
| `{category_level2}` | `Email Field` |
| `{category_level3}` | `Format Validation` |
| `{category_level4}` | _(trống — level không tồn tại)_ |

### Ví dụ layout tách category

| Col A | Col B | Col C | Col D |
|-------|-------|-------|-------|
| Module | Feature | Sub-feature | Title |
| {category_level1} | {category_level2} | {category_level3} | {title} |

### Quy tắc

- `{category_levelN}` với N > số level thực tế → trả về chuỗi rỗng
- Level được tách bằng ký tự `>` và trim khoảng trắng
- Có thể dùng đồng thời `{category}` và `{category_levelN}` ở các cell khác nhau

## Lưu ý

- Template chỉ cần tạo **1 lần**, dùng lại cho tất cả spec
- Style/format trong template được giữ nguyên — tuỳ chỉnh giao diện thoải mái
- Nếu không có template, dùng script `export_xls.py` (export layout mặc định)
- Shortcode phải viết đúng chính tả với dấu `{` và `}` bao quanh
- Shortcode không phân biệt hoa thường nhưng nên giữ lowercase
- Một cell có thể chứa **nhiều shortcode** kết hợp text tĩnh
