# Guide to Creating an Excel Template for Test Case Export

## Overview

The Excel template file (`docs/test/template.xlsx`) allows you to customize the output format when exporting test cases to Excel. The script reads the template, finds the shortcodes, and replaces them with actual data from the markdown test case file.

## Template Structure

The template consists of **2 sheets**:

| Sheet | Required | Description |
|-------|----------|--------|
| **Testcases** | ✅ Required | The test case list table — contains a header row + 1 template row with shortcodes |
| **Overview** | ❌ Optional | Overview information — if absent, the script automatically creates a default one |

## "Testcases" Sheet

### Structure

The Testcases sheet needs to have:
1. **Header row**: Column titles (name, style, font, color can be customized)
2. **Template row**: The row right below the header, containing shortcodes — the script will duplicate this row for each test case

### Example layout

| Row | A | B | C | D | E | ... |
|-----|---|---|---|---|---|-----|
| 1 | No | Test Case ID | Category | Title | Priority | ... |
| 2 | {no} | {id} | {category} | {title} | {priority} | ... |

- **Row 1** = Header (any style: bold, color, background, border...)
- **Row 2** = Template row (contains shortcodes, this row's style will be copied to every data row)

### Shortcodes for Test Case (Testcases sheet)

| Shortcode | Description | Example value |
|-----------|--------|----------------|
| `{no}` | Sequence number (auto-increments from 1) | `1`, `2`, `3` |
| `{id}` | Test case ID | `TC-LOGIN-001` |
| `{category}` | Test case classification (full) | `Login Form > Email Field > Validation` |
| `{category_level1}` | Category level 1 | `Login Form` |
| `{category_level2}` | Category level 2 | `Email Field` |
| `{category_level3}` | Category level 3 | `Validation` |
| `{title}` | Test case title | `Verify login with valid credentials` |
| `{priority}` | Priority level (auto colored) | `P0`, `P1`, `P2`, `P3` |
| `{test_type}` | Test type | `Functional`, `Boundary`, `Security` |
| `{design_method}` | Design method | `EP`, `BVA`, `ST`, `EG` |
| `{requirement}` | Reference to the source requirement | `FR-001`, `"Spec" > "Section"` |
| `{precondition}` | Precondition | `User is already logged in` |
| `{test_steps}` | The steps to execute (multi-line) | `1. Open the login page\n2. Enter the email` |
| `{test_data}` | Concrete test data | `email: test@example.com` |
| `{expected_results}` | Expected results (multi-line) | `1. The login page is displayed\n2. The email field accepts the value` |
| `{notes}` | Additional notes | `Source: EP, Assumption: ...` |
| `{status}` | Test status (with dropdown) | `Not Run` |
| `{actual_result}` | Actual result (filled in by the tester) | _(empty)_ |
| `{tester}` | Person who performed the test (filled in by the tester) | _(empty)_ |

### Rules

- You **don't need to** use every shortcode — only place a shortcode for the columns you want to display
- Column order is **completely arbitrary** — wherever you place a shortcode, that's where the data will appear
- The style (font, color, border, background, alignment) of the template row will be applied to all data rows
- The `{priority}` shortcode automatically overrides the background color based on priority level (P0=red, P1=orange, P2=green, P3=blue)
- The `{status}` shortcode automatically adds dropdown validation

## "Overview" Sheet

### If present in the template

The script will scan every cell in the Overview sheet and replace shortcodes with actual values. You are free to design the layout however you like.

### If not present in the template

The script will **automatically create** an Overview sheet with a default layout including:
- Document title
- Metadata (version, based_on, author, created_at, reviewer)
- Test summary (total, P0-P3 counts)
- All overview sections from the markdown file

### Shortcodes for Overview / Metadata

| Shortcode | Description | Example value |
|-----------|--------|----------------|
| `{version}` | Version from the frontmatter | `1.2.0` |
| `{based_on}` | Path to the source document | `context/specs/login/requirements.md` |
| `{author}` | Author name | `TuyenNV` |
| `{created_at}` | Date the test case file was created | `2026-08-11` |
| `{reviewer}` | Reviewer's name (usually empty) | _(empty)_ |
| `{reviewed_at}` | Review date (usually empty) | _(empty)_ |
| `{spec_name}` | Spec/feature name | `Login Feature` |
| `{doc_title}` | Full document title | `Test Cases: Login Feature` |
| `{date}` | Export date (the date the script is run) | `2026-08-11` |

### Statistics shortcodes

| Shortcode | Description | Example value |
|-----------|--------|----------------|
| `{total_cases}` | Total number of test cases | `45` |
| `{p0_count}` | Number of P0 cases | `5` |
| `{p1_count}` | Number of P1 cases | `18` |
| `{p2_count}` | Number of P2 cases | `15` |
| `{p3_count}` | Number of P3 cases | `7` |
| `{p0_percent}` | P0 ratio | `11.1%` |
| `{p1_percent}` | P1 ratio | `40.0%` |
| `{p2_percent}` | P2 ratio | `33.3%` |
| `{p3_percent}` | P3 ratio | `15.6%` |

### Section content shortcodes

Used to insert the entire content of a section from the markdown file:

| Shortcode | Source section |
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

> **Note**: The "Conventions & Terminology" section (`{conventions}`) is mandatory in the output — the default template (`templates/test.xlsx`) already includes this section in the Overview sheet.

## How to Use

### Run command

```bash
python3 scripts/generate_excel_from_template.py \
    --input "docs/test/cases/{spec_name}.md" \
    --template "docs/test/template.xlsx" \
    --output "docs/test/cases/{spec_name}.xlsx"
```

### Parameters

| Parameter | Short form | Required | Description |
|---------|----------|----------|--------|
| `--input` | `-i` | ✅ | Path to the markdown test case file |
| `--template` | `-t` | ✅ | Path to the Excel template file |
| `--output` | `-o` | ✅ | Path to the output Excel file |

### Processing logic

1. Read and parse the markdown test case file
2. Load the Excel template file
3. Find the "Testcases" sheet → determine the template row (the row containing shortcodes)
4. Duplicate the template row for each test case, replacing shortcodes with actual values
5. Process the "Overview" sheet (replace shortcodes, or create a new one if absent)
6. Apply priority color coding + status dropdown
7. Save the output file

## Template Examples

### Simple template (Testcases only)

Create an `.xlsx` file with 1 sheet named "Testcases":

| Row 1 (Header) | No. | ID | Test Case Name | Priority | Steps | Expected Result | Status |
|---|---|---|---|---|---|---|---|
| Row 2 (Template) | {no} | {id} | {title} | {priority} | {test_steps} | {expected_results} | {status} |

### Full template (both sheets)

**"Testcases" sheet**: Same as above, but with all columns.

**"Overview" sheet**:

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

## Notes

- The template only needs to be created **once**, then reused for every spec
- Style/formatting in the template is preserved — customize the appearance freely
- If there's no template, use the `generate_excel.py` script (default export, no template needed)
- Shortcodes must be spelled correctly, surrounded by `{` and `}`
- Shortcode names are not case-sensitive (but lowercase is preferred)
- A single cell can contain **multiple shortcodes** combined with static text, e.g.: `P{priority} - {title}`

## Combining Multiple Shortcodes in 1 Cell

You can freely combine multiple shortcodes into a single cell. The script will replace all found shortcodes sequentially.

### Combination examples

| How to write it in the cell | Result |
|---------------------|---------|
| `{precondition}{nl}{test_steps}{nl}{test_data}` | 3 fields separated by a new line |
| `[{priority}] {title}` | `[P1] Verify login with valid email` |
| `Steps:{nl}{test_steps}{nl}{hr}{nl}Data: {test_data}` | Steps + separator + Data |
| `{id} - {category}` | `TC-LOGIN-001 - Login Form > Email Field` |

### Utility shortcodes (separator / format)

| Shortcode | Description | Output |
|-----------|--------|--------|
| `{nl}` | Line break (newline) | The `\n` character in the cell |
| `{hr}` | Horizontal separator line | `───────────` |
| `{tab}` | Tab | Tab character |

### Tips

- Use `{nl}` to create a line break between fields when combining them (equivalent to Alt+Enter in Excel)
- Use `{hr}` to create a visual separator between parts within the same cell
- You can freely mix static text + shortcodes: `Precondition: {precondition}{nl}Steps: {test_steps}`
- A cell with wrap text will display each line separately in Excel

## Category Level Shortcodes

The Category in a test case has a multi-level structure separated by `>`, for example:

```
Login Form > Email Field > Format Validation
```

You can use `{category}` to get the whole thing, or split each level into separate cells:

| Shortcode | Value (with the category above) |
|-----------|----------------------------|
| `{category}` | `Login Form > Email Field > Format Validation` |
| `{category_level1}` | `Login Form` |
| `{category_level2}` | `Email Field` |
| `{category_level3}` | `Format Validation` |
| `{category_level4}` | _(empty — doesn't exist)_ |

### Example layout with split category

| Col A | Col B | Col C | Col D |
|-------|-------|-------|-------|
| Module | Feature | Sub-feature | Title |
| {category_level1} | {category_level2} | {category_level3} | {title} |

### Rules

- `{category_levelN}` with N greater than the actual number of levels → returns an empty string
- Levels are split by the `>` character and whitespace is trimmed
- You can use both `{category}` and `{category_levelN}` simultaneously in the same template (in different cells)
