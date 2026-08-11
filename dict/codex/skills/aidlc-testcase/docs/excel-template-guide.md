# Excel Template Guide for Test Case Export

## Overview

The Excel template file (`docs/test/template.xlsx`) allows customizing the output format when exporting test cases to Excel. The script reads the template, finds shortcodes, and replaces them with actual data from the markdown test case file.

## Template Structure

The template consists of **2 sheets**:

| Sheet | Required | Description |
|-------|----------|-------------|
| **Testcases** | ✅ Required | Test case list table — contains header row + 1 template row with shortcodes |
| **Overview** | ❌ Optional | Overview information — if missing, script auto-creates a default |

## Sheet "Testcases"

### Structure

The Testcases sheet needs:
1. **Header row**: Column titles (customizable name, style, font, color)
2. **Template row**: Row directly below header, containing shortcodes — script duplicates this row for each test case

### Example Layout

| Row | A | B | C | D | E | ... |
|-----|---|---|---|---|---|-----|
| 1 | No | Test Case ID | Category | Title | Priority | ... |
| 2 | {no} | {id} | {category} | {title} | {priority} | ... |

- **Row 1** = Header (any style: bold, color, background, border...)
- **Row 2** = Template row (contains shortcodes, style of this row will be copied to all data rows)

### Test Case Shortcodes (Testcases sheet)

| Shortcode | Description | Example Value |
|-----------|-------------|---------------|
| `{no}` | Sequential number (auto-increments from 1) | `1`, `2`, `3` |
| `{id}` | Test case ID | `TC-LOGIN-001` |
| `{category}` | Test case category (full) | `Login Form > Email Field > Validation` |
| `{category_level1}` | Category level 1 | `Login Form` |
| `{category_level2}` | Category level 2 | `Email Field` |
| `{category_level3}` | Category level 3 | `Validation` |
| `{title}` | Test case title | `Verify login with valid credentials` |
| `{priority}` | Priority level (auto-colored) | `P0`, `P1`, `P2`, `P3` |
| `{test_type}` | Test type | `Functional`, `Boundary`, `Security` |
| `{design_method}` | Design method | `EP`, `BVA`, `ST`, `EG` |
| `{requirement}` | Source requirement reference | `FR-001`, `"Spec" > "Section"` |
| `{precondition}` | Precondition | `User is logged in` |
| `{test_steps}` | Execution steps (multi-line) | `1. Open login page\n2. Enter email` |
| `{test_data}` | Specific test data | `email: test@example.com` |
| `{expected_results}` | Expected results (multi-line) | `1. Login page displays\n2. Email field accepts value` |
| `{notes}` | Additional notes | `Source: EP, Assumption: ...` |
| `{status}` | Test status (with dropdown) | `Not Run` |
| `{actual_result}` | Actual result (filled by tester) | _(empty)_ |
| `{tester}` | Tester name (filled by tester) | _(empty)_ |

### Rules

- You **don't need** to use all shortcodes — only place shortcodes for columns you want to display
- Column order is **completely arbitrary** — place shortcodes in any column and data appears there
- Style (font, color, border, background, alignment) of the template row will be applied to all data rows
- `{priority}` shortcode will automatically override background color by priority level (P0=red, P1=orange, P2=green, P3=blue)
- `{status}` shortcode will automatically add dropdown validation

## Sheet "Overview"

### If present in template

Script scans all cells in the Overview sheet and replaces shortcodes with actual values. You can freely design the layout.

### If not present in template

Script will **auto-create** an Overview sheet with default layout containing:
- Document title
- Metadata (version, artifact, author, created_at, reviewer)
- Test summary (total, P0-P3 counts)
- All overview sections from the markdown file

### Overview / Metadata Shortcodes

| Shortcode | Description | Example Value |
|-----------|-------------|---------------|
| `{version}` | Version from frontmatter | `1.2.0` |
| `{artifact}` | Source document path | `context/specs/login/requirements.md` |
| `{author}` | Author name | `TuyenNV` |
| `{created_at}` | Test case file creation date | `2026-08-11` |
| `{reviewer}` | Reviewer name (usually empty) | _(empty)_ |
| `{reviewed_at}` | Review date (usually empty) | _(empty)_ |
| `{spec_name}` | Spec/feature name | `Login Feature` |
| `{doc_title}` | Full document title | `Test Cases: Login Feature` |
| `{date}` | Export date (script run date) | `2026-08-11` |

### Statistics Shortcodes

| Shortcode | Description | Example Value |
|-----------|-------------|---------------|
| `{total_cases}` | Total test cases | `45` |
| `{p0_count}` | P0 count | `5` |
| `{p1_count}` | P1 count | `18` |
| `{p2_count}` | P2 count | `15` |
| `{p3_count}` | P3 count | `7` |
| `{p0_percent}` | P0 ratio | `11.1%` |
| `{p1_percent}` | P1 ratio | `40.0%` |
| `{p2_percent}` | P2 ratio | `33.3%` |
| `{p3_percent}` | P3 ratio | `15.6%` |

### Section Content Shortcodes

Used to insert the entire content of a section from the markdown file:

| Shortcode | Source Section |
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

> **Note**: The "Conventions & Terminology" section (`{conventions}`) is required in output — the default template (`templates/test.xlsx`) already includes this section in the Overview sheet.

## Usage

### Command

```bash
python3 scripts/generate_excel_from_template.py \
    --input "docs/test/cases/{spec_name}.md" \
    --template "docs/test/template.xlsx" \
    --output "docs/test/cases/{spec_name}.xlsx"
```

### Parameters

| Parameter | Short | Required | Description |
|-----------|-------|----------|-------------|
| `--input` | `-i` | ✅ | Path to input markdown test case file |
| `--template` | `-t` | ✅ | Path to Excel template file (.xlsx) |
| `--output` | `-o` | ✅ | Path to output Excel file |

### Processing Logic

1. Read and parse the markdown test case file
2. Load the Excel template file
3. Find "Testcases" sheet → identify template row (row containing shortcodes)
4. Duplicate template row for each test case, replacing shortcodes with actual values
5. Process "Overview" sheet (replace shortcodes or create new if not present)
6. Apply priority color coding + status dropdown
7. Save output file

## Template Examples

### Simple Template (Testcases only)

Create an `.xlsx` file with 1 sheet named "Testcases":

| Row 1 (Header) | No | ID | TC Name | Priority | Steps | Expected Results | Status |
|---|---|---|---|---|---|---|---|
| Row 2 (Template) | {no} | {id} | {title} | {priority} | {test_steps} | {expected_results} | {status} |

### Full Template (both sheets)

**Sheet "Testcases"**: As above but with all columns.

**Sheet "Overview"**:

| Row | A | B |
|-----|---|---|
| 1 | **Test Report** | |
| 2 | Version: | {version} |
| 3 | Artifact: | {artifact} |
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

- Template only needs to be created **once**, reused for all specs
- Style/format in template is preserved — customize appearance freely
- If no template is available, use `generate_excel.py` script (default export without template)
- Shortcodes must be spelled correctly, wrapped with `{` and `}`
- Shortcodes are not case-sensitive for names (but lowercase is recommended)
- A single cell can contain **multiple shortcodes** combined with static text, e.g.: `P{priority} - {title}`

## Combining Multiple Shortcodes in One Cell

You can combine multiple shortcodes in a single cell. The script replaces all found shortcodes sequentially.

### Combination Examples

| Cell Content | Result |
|-------------|--------|
| `{precondition}{nl}{test_steps}{nl}{test_data}` | 3 fields separated by newlines |
| `[{priority}] {title}` | `[P1] Verify login with valid email` |
| `Steps:{nl}{test_steps}{nl}{hr}{nl}Data: {test_data}` | Steps + separator + Data |
| `{id} - {category}` | `TC-LOGIN-001 - Login Form > Email Field` |

### Utility Shortcodes (separator / format)

| Shortcode | Description | Output |
|-----------|-------------|--------|
| `{nl}` | Newline | `\n` character in cell |
| `{hr}` | Horizontal separator | `───────────` |
| `{tab}` | Tab | Tab character |

### Tips

- Use `{nl}` to create line breaks between fields when combining (equivalent to Alt+Enter in Excel)
- Use `{hr}` to create visual separators between sections within a single cell
- Mix static text + shortcodes freely: `Precondition: {precondition}{nl}Steps: {test_steps}`
- Cells with wrap text will display lines separately in Excel

## Category Level Shortcodes

Category in test cases has a multi-level structure separated by `>`, e.g.:

```
Login Form > Email Field > Format Validation
```

You can use `{category}` to get the full value, or split into individual levels in separate cells:

| Shortcode | Value (with above category) |
|-----------|----------------------------|
| `{category}` | `Login Form > Email Field > Format Validation` |
| `{category_level1}` | `Login Form` |
| `{category_level2}` | `Email Field` |
| `{category_level3}` | `Format Validation` |
| `{category_level4}` | _(empty — does not exist)_ |

### Example Layout with Split Category

| Col A | Col B | Col C | Col D |
|-------|-------|-------|-------|
| Module | Feature | Sub-feature | Title |
| {category_level1} | {category_level2} | {category_level3} | {title} |

### Rules

- `{category_levelN}` with N > actual number of levels → returns empty string
- Levels are split by `>` character and whitespace is trimmed
- You can use both `{category}` and `{category_levelN}` simultaneously in the same template (in different cells)
