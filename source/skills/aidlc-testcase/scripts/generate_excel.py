"""
Generate Excel test case file from aidlc-testcase markdown output.

Usage:
    python3 generate_excel.py --input docs/test/cases/{spec}.md --output docs/test/cases/{spec}.xlsx

Requirements:
    pip install openpyxl
"""

import argparse
import re
import sys
from pathlib import Path

try:
    from openpyxl import Workbook
    from openpyxl.cell.rich_text import CellRichText, TextBlock
    from openpyxl.cell.text import InlineFont
    from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
    from openpyxl.utils import get_column_letter
    from openpyxl.worksheet.datavalidation import DataValidation
except ImportError:
    print("ERROR: openpyxl is required. Install with: pip install openpyxl")
    sys.exit(1)


# --- Constants ---

STATUS_VALUES = ["Not Run", "Passed", "Failed", "Blocked", "Skipped", "In Progress"]

TC_HEADERS = [
    "No", "Test Case ID", "Category", "Title", "Priority", "Test Type",
    "Design Method", "Requirement", "Precondition", "Test Steps",
    "Test Data", "Expected Results", "Notes", "Status", "Actual Result", "Tester"
]

PRIORITY_FILLS = {
    "P0": PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid"),
    "P1": PatternFill(start_color="FFC000", end_color="FFC000", fill_type="solid"),
    "P2": PatternFill(start_color="92D050", end_color="92D050", fill_type="solid"),
    "P3": PatternFill(start_color="BDD7EE", end_color="BDD7EE", fill_type="solid"),
}

PRIORITY_FONTS = {
    "P0": Font(bold=True, color="FFFFFF"),
    "P1": Font(bold=True, color="000000"),
    "P2": Font(bold=True, color="000000"),
    "P3": Font(bold=True, color="000000"),
}

HEADER_FONT = Font(bold=True, color="FFFFFF", size=11)
HEADER_FILL = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
TABLE_HEADER_FONT = Font(bold=True, size=10)
TABLE_HEADER_FILL = PatternFill(start_color="D9E2F3", end_color="D9E2F3", fill_type="solid")
THIN_BORDER = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)
WRAP_ALIGNMENT = Alignment(wrap_text=True, vertical="top")
CENTER_ALIGNMENT = Alignment(horizontal="center", vertical="center")


# --- Rich Text Helpers ---

def parse_markdown_bold(text: str):
    """
    Parse markdown **bold**, *italic*, __underline__ syntax and return
    a CellRichText object with corresponding font styles applied.
    If no markdown markers found, return plain string.

    Supported syntax:
      - **text** or __text__ → bold
      - *text* or _text_ → italic
      - ~~text~~ → strikethrough (as underline alternative isn't standard md)
      - ***text*** → bold + italic
    """
    if not text:
        return text

    # Check if text contains any markdown formatting markers
    if not re.search(r'\*{1,3}[^*]+\*{1,3}|__[^_]+__|_[^_]+_|~~[^~]+~~', text):
        return text

    # Split by formatting markers, preserving delimiters
    # Order matters: *** before ** before *; __ before _
    pattern = r'(\*\*\*.*?\*\*\*|\*\*.*?\*\*|\*[^*]+?\*|__.*?__|_[^_]+?_|~~.*?~~)'
    parts = re.split(pattern, text)

    if len(parts) == 1:
        return text

    blocks = []
    normal_inline = InlineFont()

    for part in parts:
        if not part:
            continue

        if part.startswith("***") and part.endswith("***"):
            # Bold + Italic
            inner = part[3:-3]
            if inner:
                blocks.append(TextBlock(InlineFont(b=True, i=True), inner))
        elif part.startswith("**") and part.endswith("**"):
            # Bold
            inner = part[2:-2]
            if inner:
                blocks.append(TextBlock(InlineFont(b=True), inner))
        elif part.startswith("__") and part.endswith("__"):
            # Underline
            inner = part[2:-2]
            if inner:
                blocks.append(TextBlock(InlineFont(u="single"), inner))
        elif part.startswith("~~") and part.endswith("~~"):
            # Strikethrough
            inner = part[2:-2]
            if inner:
                blocks.append(TextBlock(InlineFont(strike=True), inner))
        elif part.startswith("*") and part.endswith("*") and not part.startswith("**"):
            # Italic (single *)
            inner = part[1:-1]
            if inner:
                blocks.append(TextBlock(InlineFont(i=True), inner))
        elif part.startswith("_") and part.endswith("_") and not part.startswith("__"):
            # Italic (single _)
            inner = part[1:-1]
            if inner:
                blocks.append(TextBlock(InlineFont(i=True), inner))
        else:
            # Normal text
            blocks.append(TextBlock(normal_inline, part))

    if not blocks:
        return text

    return CellRichText(*blocks)


def write_cell_with_rich_text(ws, row, col, text, base_font=None, alignment=None):
    """Write a cell, converting markdown styles (**bold**, *italic*, __underline__) to Excel formatting."""
    if not text:
        cell = ws.cell(row=row, column=col, value="")
        if alignment:
            cell.alignment = alignment
        return cell

    rich_text = parse_markdown_bold(str(text))

    cell = ws.cell(row=row, column=col)
    if isinstance(rich_text, CellRichText):
        cell.value = rich_text
    else:
        cell.value = rich_text
        if base_font:
            cell.font = base_font

    if alignment:
        cell.alignment = alignment

    return cell


# --- Markdown Table Parsing ---

def parse_markdown_table(text: str):
    """
    Parse a markdown table into headers and rows.
    Returns (headers: list[str], rows: list[list[str]]) or (None, None) if not a table.
    """
    lines = [l.strip() for l in text.strip().split('\n') if l.strip()]
    if len(lines) < 2:
        return None, None

    # Check if it looks like a markdown table (has | separators)
    if not lines[0].startswith('|') and '|' not in lines[0]:
        return None, None

    def parse_row(line):
        """Parse a single table row, stripping leading/trailing pipes."""
        cells = line.split('|')
        # Remove empty first/last elements from leading/trailing pipes
        if cells and cells[0].strip() == '':
            cells = cells[1:]
        if cells and cells[-1].strip() == '':
            cells = cells[:-1]
        return [c.strip() for c in cells]

    headers = parse_row(lines[0])

    # Check if second line is separator (---|----|---)
    if len(lines) > 1 and re.match(r'^[\s|:-]+$', lines[1]):
        data_start = 2
    else:
        data_start = 1

    rows = []
    for line in lines[data_start:]:
        if line.startswith('|') or '|' in line:
            row = parse_row(line)
            rows.append(row)

    return headers, rows


def is_table_section(body: str) -> bool:
    """Check if the section body is primarily a markdown table."""
    lines = [l.strip() for l in body.strip().split('\n') if l.strip()]
    if len(lines) < 3:
        return False
    # Check if most lines contain pipe characters (table format)
    pipe_lines = sum(1 for l in lines if '|' in l)
    return pipe_lines >= len(lines) * 0.6


# --- Parsing ---

def parse_metadata(text: str):
    """
    Parse YAML frontmatter metadata (artifact, author, created at, reviewer, reviewed at)
    from text between --- delimiters at the start of the document.
    Returns a list of metadata lines for display.
    """
    metadata = []
    # Check for YAML frontmatter (--- ... ---)
    frontmatter_match = re.match(r'^---\s*\n(.*?)\n---\s*\n', text, re.DOTALL)
    if frontmatter_match:
        frontmatter_text = frontmatter_match.group(1)
        for line in frontmatter_text.strip().split('\n'):
            line = line.strip()
            if line and ':' in line:
                # Parse key: value pairs
                key, _, value = line.partition(':')
                key = key.strip()
                value = value.strip()
                if value:
                    metadata.append(f"{key}: {value}")
                else:
                    metadata.append(f"{key}:")
    else:
        # Legacy fallback: blockquote format (> Generated:, > Author:, etc.)
        for line in text.strip().split('\n'):
            line = line.strip()
            if line.startswith('>'):
                meta_line = line[1:].strip() if len(line) > 1 else ""
                if meta_line:
                    metadata.append(meta_line)
    return metadata


def parse_markdown(content: str):
    """Parse the markdown test case file into overview sections and test cases."""
    overview_sections = []
    test_cases = []
    metadata_lines = []

    # Extract YAML frontmatter if present
    frontmatter_match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
    if frontmatter_match:
        metadata_lines = parse_metadata(content)
        # Remove frontmatter from content for further parsing
        content = content[frontmatter_match.end():]
    else:
        # Legacy: metadata will be parsed from blockquotes in title section
        pass

    # Split into major sections by ## headers
    sections = re.split(r'^## ', content, flags=re.MULTILINE)

    # First section is the title (# Test Cases: ...) and optional metadata
    title_match = re.match(r'#\s+(.+)', sections[0].strip())
    doc_title = title_match.group(1) if title_match else "Test Cases"

    # Extract metadata from the title section (blockquote lines below title) — legacy fallback
    if not metadata_lines:
        metadata_lines = parse_metadata(sections[0])

    test_case_section_started = False

    for section in sections[1:]:
        lines = section.strip().split('\n', 1)
        section_title = lines[0].strip()
        section_body = lines[1].strip() if len(lines) > 1 else ""

        # Test Cases section contains the actual test cases
        if section_title == "Test Cases":
            test_case_section_started = True
            # Parse test cases from body
            test_cases = parse_test_cases(section_body)
        elif test_case_section_started and section_title in [
            "Navigation", "UI", "Response (API)", "Data Flow",
            "Performance", "Security", "Impact"
        ]:
            # Sub-sections under Test Cases
            sub_cases = parse_test_cases(section_body)
            test_cases.extend(sub_cases)
        else:
            # Overview section
            overview_sections.append({
                "title": section_title,
                "body": section_body
            })

    return doc_title, metadata_lines, overview_sections, test_cases


def parse_test_cases(content: str):
    """Parse test case blocks from markdown content."""
    cases = []

    # Pattern: ### [P{N}] TC-{MODULE}-{NNN}: {Title}
    tc_pattern = re.compile(
        r'### \[P(\d)\] (TC-[\w-]+-\d+): (.+?)\n\n?'
        r'- \*\*Category:\*\* (.+?)\n'
        r'- \*\*Test Type:\*\* (.+?)\n'
        r'- \*\*Design Method:\*\* (.+?)\n'
        r'- \*\*Requirement:\*\* (.+?)\n'
        r'- \*\*Precondition:\*\* (.+?)\n'
        r'- \*\*Test Steps:\*\*\n(.*?)'
        r'- \*\*Test Data:\*\* (.+?)\n'
        r'- \*\*Expected Results:\*\*\n(.*?)'
        r'- \*\*Notes:\*\* (.+?)\n'
        r'- \*\*Status:\*\* (.+?)\n'
        r'- \*\*Actual Result:\*\*(.*?)\n'
        r'- \*\*Tester:\*\*(.*?)(?=\n\n|\n###|\Z)',
        re.DOTALL
    )

    for match in tc_pattern.finditer(content):
        cases.append({
            "priority": f"P{match.group(1)}",
            "id": match.group(2),
            "title": match.group(3).strip(),
            "category": match.group(4).strip(),
            "test_type": match.group(5).strip(),
            "design_method": match.group(6).strip(),
            "requirement": match.group(7).strip(),
            "precondition": match.group(8).strip(),
            "test_steps": clean_steps(match.group(9)),
            "test_data": match.group(10).strip(),
            "expected_results": clean_steps(match.group(11)),
            "notes": match.group(12).strip(),
            "status": match.group(13).strip(),
            "actual_result": match.group(14).strip(),
            "tester": match.group(15).strip(),
        })

    return cases


def clean_steps(text: str) -> str:
    """Extract numbered steps into clean multiline text."""
    lines = []
    for line in text.strip().split('\n'):
        line = line.strip()
        if re.match(r'^\d+\.', line):
            lines.append(line)
    return '\n'.join(lines)


# --- Excel Generation ---

def write_table_to_sheet(ws, start_row: int, headers: list, rows: list) -> int:
    """
    Write a markdown table as a formatted Excel table with borders,
    bold centered headers. Returns the next available row.
    """
    # Determine number of columns
    num_cols = len(headers)

    # Write headers
    for col_idx, header in enumerate(headers, 1):
        cell = ws.cell(row=start_row, column=col_idx)
        # Parse bold in header text
        rich = parse_markdown_bold(header)
        if isinstance(rich, CellRichText):
            cell.value = rich
        else:
            cell.value = header
        cell.font = TABLE_HEADER_FONT
        cell.fill = TABLE_HEADER_FILL
        cell.alignment = CENTER_ALIGNMENT
        cell.border = THIN_BORDER

    # Write data rows
    current_row = start_row + 1
    for row_data in rows:
        for col_idx in range(num_cols):
            cell_value = row_data[col_idx] if col_idx < len(row_data) else ""
            cell = ws.cell(row=current_row, column=col_idx + 1)

            # Parse bold markers in cell content
            rich = parse_markdown_bold(cell_value)
            if isinstance(rich, CellRichText):
                cell.value = rich
            else:
                cell.value = cell_value

            cell.alignment = WRAP_ALIGNMENT
            cell.border = THIN_BORDER
        current_row += 1

    # Auto-size columns for the table — track max but don't shrink
    for col_idx in range(1, num_cols + 1):
        max_len = len(str(headers[col_idx - 1])) if col_idx <= len(headers) else 10
        for r in range(start_row, current_row):
            cell_val = ws.cell(row=r, column=col_idx).value
            if cell_val:
                cell_str = str(cell_val)
                max_len = max(max_len, min(len(cell_str), 50))
        col_letter = get_column_letter(col_idx)
        desired_width = max(max_len + 2, 12)
        # Never shrink — only grow
        current_width = ws.column_dimensions[col_letter].width
        if not current_width or desired_width > current_width:
            ws.column_dimensions[col_letter].width = min(desired_width, 50)

    return current_row


def write_mixed_content_to_sheet(ws, start_row: int, body: str) -> int:
    """
    Render mixed content (sub-headings, tables, and text) into the Overview sheet.
    Handles sections that contain ### sub-headings with embedded markdown tables.
    Returns the next available row.
    """
    row = start_row
    no_wrap_alignment = Alignment(wrap_text=False, vertical="top")
    sub_heading_font = Font(bold=True, size=11.5)

    # Split body into blocks: sub-heading blocks or standalone content
    # A block starts with ### heading or is plain content between headings
    lines = body.split('\n')
    blocks = []  # list of (type, content) where type is 'heading', 'table', or 'text'
    current_block_lines = []
    current_type = 'text'

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Detect sub-heading (### ...)
        if stripped.startswith('### '):
            # Flush current block
            if current_block_lines:
                blocks.append((current_type, '\n'.join(current_block_lines)))
                current_block_lines = []
            # Add heading block
            blocks.append(('heading', stripped[4:].strip()))
            current_type = 'text'
            i += 1
            continue

        # Detect start of a table (line with | characters)
        if '|' in stripped and not stripped.startswith('#'):
            # Look ahead to see if this is a full table
            table_lines = []
            j = i
            while j < len(lines) and ('|' in lines[j].strip() or re.match(r'^[\s|:-]+$', lines[j].strip())):
                table_lines.append(lines[j].strip())
                j += 1

            if len(table_lines) >= 2:
                # Flush current text block
                if current_block_lines:
                    blocks.append((current_type, '\n'.join(current_block_lines)))
                    current_block_lines = []
                # Add table block
                blocks.append(('table', '\n'.join(table_lines)))
                current_type = 'text'
                i = j
                continue

        # Regular text line
        current_block_lines.append(line)
        i += 1

    # Flush remaining
    if current_block_lines:
        blocks.append((current_type, '\n'.join(current_block_lines)))

    # Render blocks
    for idx, (block_type, content) in enumerate(blocks):
        if block_type == 'heading':
            cell = ws.cell(row=row, column=1, value=content)
            cell.font = sub_heading_font
            row += 1
        elif block_type == 'table':
            headers, table_rows = parse_markdown_table(content)
            if headers and table_rows is not None:
                row = write_table_to_sheet(ws, row, headers, table_rows)
            else:
                # Fallback: render as text
                for tl in content.split('\n'):
                    tl_stripped = tl.strip()
                    if tl_stripped and not re.match(r'^[\s|:-]+$', tl_stripped):
                        write_cell_with_rich_text(ws, row, 1, tl_stripped, alignment=no_wrap_alignment)
                        row += 1
            # No extra blank row after table — text continues immediately
        elif block_type == 'text':
            text_lines = content.split('\n')
            # Strip leading blank lines (avoid gap after heading/table)
            while text_lines and not text_lines[0].strip():
                text_lines.pop(0)
            # Strip trailing blank lines (avoid gap before next heading/table)
            while text_lines and not text_lines[-1].strip():
                text_lines.pop()
            for tl in text_lines:
                tl_stripped = tl.strip()
                if not tl_stripped:
                    continue
                if re.match(r'^[\s|:-]+$', tl_stripped):
                    continue
                write_cell_with_rich_text(ws, row, 1, tl_stripped, alignment=no_wrap_alignment)
                row += 1

    return row


def create_overview_sheet(wb: Workbook, doc_title: str, metadata: list, sections: list):
    """Create the 'overview' sheet with all non-testcase content."""
    ws = wb.active
    ws.title = "Overview"

    # Title row
    title_cell = ws.cell(row=1, column=1, value=doc_title)
    title_cell.font = Font(bold=True, size=14)

    row = 2

    # Metadata lines (Generated, Author, Reviewed, Reviewer)
    if metadata:
        row += 1
        metadata_font = Font(italic=True, size=10, color="555555")
        for meta_line in metadata:
            cell = ws.cell(row=row, column=1, value=meta_line)
            cell.font = metadata_font
            row += 1
        row += 1  # Blank line after metadata
    else:
        row = 3
    for section in sections:
        # Section title
        section_title = section["title"]

        # Highlight "Missing/Unclear Requirements" in red
        if "Missing" in section_title or "Unclear" in section_title:
            title_font = Font(bold=True, size=12, color="FF0000")
        else:
            title_font = Font(bold=True, size=12)

        cell = ws.cell(row=row, column=1, value=section_title)
        cell.font = title_font
        row += 1

        # Section body
        body = section["body"]
        if not body:
            row += 1
            continue

        # Check if body is a markdown table
        if is_table_section(body):
            headers, table_rows = parse_markdown_table(body)
            if headers and table_rows is not None:
                row = write_table_to_sheet(ws, row, headers, table_rows)
                row += 1
                continue

        # Mixed content: may contain sub-headings (###), tables, and text
        row = write_mixed_content_to_sheet(ws, row, body)
        row += 1  # Blank line between sections

    # Final auto-size: scan all used cells to ensure columns A, B (and others)
    # reflect the widest content across all sections (text, headings, tables)
    max_row = ws.max_row
    max_col = ws.max_column or 1
    for col_idx in range(1, max_col + 1):
        col_letter = get_column_letter(col_idx)
        # Start with current width (tables may have already set it)
        current_width = ws.column_dimensions[col_letter].width or 0
        max_len = 0
        for r in range(1, max_row + 1):
            cell_val = ws.cell(row=r, column=col_idx).value
            if cell_val:
                cell_str = str(cell_val)
                # For multi-line cells, use the longest line
                longest_line = max((len(line) for line in cell_str.split('\n')), default=0)
                max_len = max(max_len, min(longest_line, 50))
        desired_width = max(max_len + 3, 12)
        if desired_width > current_width:
            ws.column_dimensions[col_letter].width = min(desired_width, 50)


def create_testcases_sheet(wb: Workbook, test_cases: list):
    """Create the 'testcases' sheet with test case table."""
    ws = wb.create_sheet(title="Testcases")

    # Headers
    for col, header in enumerate(TC_HEADERS, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = THIN_BORDER

    # Data rows
    for idx, tc in enumerate(test_cases, 1):
        row = idx + 1
        values = [
            idx,
            tc["id"],
            tc["category"],
            tc["title"],
            tc["priority"],
            tc["test_type"],
            tc["design_method"],
            tc["requirement"],
            tc["precondition"],
            tc["test_steps"],
            tc["test_data"],
            tc["expected_results"],
            tc["notes"],
            tc["status"],
            tc["actual_result"],
            tc["tester"],
        ]

        for col, val in enumerate(values, 1):
            cell = ws.cell(row=row, column=col)
            # Apply bold parsing for text fields
            if isinstance(val, str) and "**" in val:
                rich = parse_markdown_bold(val)
                if isinstance(rich, CellRichText):
                    cell.value = rich
                else:
                    cell.value = val
            else:
                cell.value = val
            cell.alignment = WRAP_ALIGNMENT
            cell.border = THIN_BORDER

    # Priority color coding (column 5 after reorder: No, ID, Category, Title, Priority)
    for r in range(2, len(test_cases) + 2):
        priority_cell = ws.cell(row=r, column=5)
        p = priority_cell.value
        if p in PRIORITY_FILLS:
            priority_cell.fill = PRIORITY_FILLS[p]
            priority_cell.font = PRIORITY_FONTS[p]
            priority_cell.alignment = Alignment(horizontal="center", vertical="top")

    # Status dropdown validation
    last_row = len(test_cases) + 1
    if last_row >= 2:
        status_dv = DataValidation(
            type="list",
            formula1=f'"{",".join(STATUS_VALUES)}"',
            allow_blank=True,
        )
        status_dv.error = "Please select a valid status"
        status_dv.errorTitle = "Invalid Status"
        status_dv.prompt = "Select test execution status"
        status_dv.promptTitle = "Status"
        ws.add_data_validation(status_dv)

        # Apply to Status column (column 14) for all data rows
        for r in range(2, last_row + 1):
            status_dv.add(ws.cell(row=r, column=14))

    # Column widths (No, ID, Category, Title, Priority, TestType, DesignMethod, Req, Precond, Steps, Data, Expected, Notes, Status, Actual, Tester)
    col_widths = [5, 18, 30, 50, 8, 14, 14, 20, 45, 55, 50, 55, 40, 12, 40, 12]
    for i, w in enumerate(col_widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

    # Freeze header row
    ws.freeze_panes = "A2"

    # Auto-filter
    ws.auto_filter.ref = f"A1:{get_column_letter(len(TC_HEADERS))}{last_row}"


def generate_excel(input_path: str, output_path: str):
    """Main function: parse markdown and generate Excel file."""
    input_file = Path(input_path)
    if not input_file.exists():
        print(f"ERROR: Input file not found: {input_path}")
        sys.exit(1)

    content = input_file.read_text(encoding="utf-8")
    doc_title, metadata, overview_sections, test_cases = parse_markdown(content)

    if not test_cases:
        print(f"WARNING: No test cases found in {input_path}")
        print("Ensure test cases follow the expected format:")
        print("  ### [P{0-3}] TC-{MODULE}-{NNN}: {Title}")

    wb = Workbook()

    # Sheet 1: overview
    create_overview_sheet(wb, doc_title, metadata, overview_sections)

    # Sheet 2: testcases
    create_testcases_sheet(wb, test_cases)

    # Save
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    wb.save(str(output_file))

    print(f"Done! Generated {len(test_cases)} test cases")
    print(f"  Overview sections: {len(overview_sections)}")
    print(f"  Output: {output_path}")


# --- CLI ---

def main():
    parser = argparse.ArgumentParser(
        description="Generate Excel file from aidlc-testcase markdown output"
    )
    parser.add_argument(
        "--input", "-i",
        required=True,
        help="Path to input markdown file (docs/test/cases/{spec}.md)"
    )
    parser.add_argument(
        "--output", "-o",
        required=True,
        help="Path to output Excel file (docs/test/cases/{spec}.xlsx)"
    )
    args = parser.parse_args()

    generate_excel(args.input, args.output)


if __name__ == "__main__":
    main()
