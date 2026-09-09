#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
export_doc.py — Chuyển đổi file SRS markdown sang DOCX.

Sử dụng:
    python3 docs/scripts/export_doc.py <path/to/SRS.md> [output.docx]

Nếu không chỉ định output, file docx sẽ được tạo cùng thư mục với file .md.

Các item trong các hạng mục (BR, UI Components, Validations, FR, NFR, Error Messages,
Open Questions, Wireframe) sẽ được render dưới dạng table trong docx.
"""

import re
import sys
import os
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Pt, RGBColor, Cm, Inches, Mm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.section import WD_ORIENT
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
except ImportError:
    print("ERROR: python-docx chưa được cài đặt.")
    print("Chạy: pip install python-docx")
    sys.exit(1)


# =============================================================================
# STYLES & HELPERS
# =============================================================================

HEADER_COLOR = "4472C4"
HEADER_FONT_COLOR = RGBColor(0xFF, 0xFF, 0xFF)
HEADING1_COLOR = RGBColor(0x1F, 0x4E, 0x79)
HEADING2_COLOR = RGBColor(0x2E, 0x74, 0xB5)
HEADING3_COLOR = RGBColor(0x1F, 0x4E, 0x79)
CODE_BG_COLOR = "F2F2F2"
CODE_LANG_BG_COLOR = "D9D9D9"

ITEM_ID_PATTERN = re.compile(
    r"^(BR|UI|VAL|ERR|FR|WF|OQ|PERF|SEC|LOG|MON|AVL|CMP)-\d+"
)


def set_cell_shading(cell, color_hex):
    """Đặt màu nền cho ô trong table."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color_hex)
    tcPr.append(shd)


def set_cell_vertical_alignment(cell, align="top"):
    """Đặt vertical alignment cho cell."""
    tcPr = cell._tc.get_or_add_tcPr()
    val_align = OxmlElement("w:vAlign")
    val_align.set(qn("w:val"), align)
    tcPr.append(val_align)


# Global variable to hold the base directory of the source markdown file
# Used for resolving relative image paths
_md_base_dir = ""


def set_md_base_dir(path):
    """Set base directory for resolving relative image paths."""
    global _md_base_dir
    _md_base_dir = path


def add_hyperlink(paragraph, url, text):
    """Thêm hyperlink vào paragraph."""
    part = paragraph.part
    r_id = part.relate_to(
        url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)

    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")

    # Blue underline style for hyperlinks
    color_elem = OxmlElement("w:color")
    color_elem.set(qn("w:val"), "0563C1")
    rPr.append(color_elem)

    u_elem = OxmlElement("w:u")
    u_elem.set(qn("w:val"), "single")
    rPr.append(u_elem)

    sz_elem = OxmlElement("w:sz")
    sz_elem.set(qn("w:val"), "20")  # 10pt = 20 half-points
    rPr.append(sz_elem)

    new_run.append(rPr)
    new_run.text = text

    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def resolve_image_path(img_src):
    """Resolve image path: nếu là relative path thì resolve từ _md_base_dir.
    Trả về absolute path nếu file tồn tại, None nếu không."""
    # Nếu là URL (http/https) → không thể embed trực tiếp
    if img_src.startswith("http://") or img_src.startswith("https://"):
        return None

    # Resolve relative path
    if os.path.isabs(img_src):
        abs_path = img_src
    else:
        abs_path = os.path.join(_md_base_dir, img_src)

    abs_path = os.path.normpath(abs_path)
    if os.path.isfile(abs_path):
        return abs_path
    return None


def insert_image(paragraph, img_path, alt_text="", max_width=Cm(24)):
    """Insert ảnh vào paragraph. Auto-scale nếu vượt max_width."""
    try:
        run = paragraph.add_run()
        run.add_picture(img_path, width=max_width)
    except Exception:
        # Fallback: nếu ảnh quá lớn hoặc format không hỗ trợ, thử không giới hạn width
        try:
            run = paragraph.add_run()
            run.add_picture(img_path)
        except Exception as e:
            # Không thể insert → ghi text thay thế
            paragraph.add_run(f"[Image không thể nhúng: {alt_text or img_path}] ({e})")


def add_formatted_text(paragraph, text):
    """Parse inline markdown (**bold**, `code`, [text](url), ![alt](src)) và thêm runs vào paragraph.
    Nếu gặp ![alt](src) và file ảnh tồn tại → insert ảnh vào document."""
    # Pattern order: image link, hyperlink, bold, code
    pattern = r"(!\[.*?\]\(.+?\)|\[.+?\]\(.+?\)|\*\*.+?\*\*|`.+?`)"
    tokens = re.split(pattern, text)
    for tok in tokens:
        if not tok:
            continue
        # Image: ![alt](src)
        img_match = re.match(r"^!\[(.*?)\]\((.+?)\)$", tok)
        if img_match:
            alt_text = img_match.group(1)
            img_src = img_match.group(2)
            # Try to resolve and insert local image
            resolved = resolve_image_path(img_src)
            if resolved:
                insert_image(paragraph, resolved, alt_text)
            elif img_src.startswith("http"):
                # Remote image → render as hyperlink
                add_hyperlink(paragraph, img_src, f"[Image: {alt_text or img_src}]")
            else:
                # File not found → placeholder text
                paragraph.add_run(f"[Image: {alt_text}]({img_src})")
            continue
        # Hyperlink: [text](url)
        link_match = re.match(r"^\[(.+?)\]\((.+?)\)$", tok)
        if link_match:
            link_text = link_match.group(1)
            link_url = link_match.group(2)
            add_hyperlink(paragraph, link_url, link_text)
            continue
        # Bold
        if tok.startswith("**") and tok.endswith("**"):
            run = paragraph.add_run(tok[2:-2])
            run.bold = True
            continue
        # Code
        if tok.startswith("`") and tok.endswith("`"):
            run = paragraph.add_run(tok[1:-1])
            run.font.name = "Consolas"
            run.font.size = Pt(9.5)
            continue
        # Plain text
        paragraph.add_run(tok)


def set_paragraph_font(paragraph, size=Pt(10)):
    """Set font size cho toàn bộ paragraph."""
    for run in paragraph.runs:
        run.font.size = size


def add_cell_content(cell, text, bold_label=None, font_size=Pt(9.5)):
    """Thêm nội dung vào cell với formatting.
    Nếu text chứa newlines, tạo nhiều paragraphs."""
    cell.text = ""
    lines = text.split("\n") if text else [""]

    for idx, line in enumerate(lines):
        if idx == 0:
            p = cell.paragraphs[0]
        else:
            p = cell.add_paragraph()

        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)

        if bold_label and idx == 0:
            run = p.add_run(bold_label)
            run.bold = True
            run.font.size = font_size
            run = p.add_run(line)
            run.font.size = font_size
        else:
            add_formatted_text(p, line)
            for run in p.runs:
                run.font.size = font_size

    set_cell_vertical_alignment(cell, "top")


# =============================================================================
# MARKDOWN PARSER
# =============================================================================

def parse_frontmatter(content):
    """Tách frontmatter YAML từ markdown content."""
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", content, re.DOTALL)
    if not m:
        return {}, content
    fm_raw = m.group(1)
    body = m.group(2)
    fm = {}
    for line in fm_raw.split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, body


def parse_item_fields(lines):
    """Parse danh sách bullet '- **Field:** value' thành dict {field: value}.
    Hỗ trợ multi-line value (dòng tiếp theo indent thêm hoặc là sub-bullet)."""
    fields = {}
    current_key = None
    current_val_lines = []

    for line in lines:
        stripped = line.strip()
        # Skip markdown horizontal rules
        if re.match(r"^-{3,}$", stripped) or re.match(r"^\*{3,}$", stripped):
            continue
        # Match: - **Label:** value
        m = re.match(r"^\s*-\s+\*\*(.+?):\*\*\s*(.*)", line)
        if m:
            # Save previous
            if current_key:
                fields[current_key] = "\n".join(current_val_lines).strip()
            current_key = m.group(1).strip()
            current_val_lines = [m.group(2).strip()]
        elif current_key:
            # Continuation line (sub-bullet or indent)
            if stripped.startswith("-") or stripped.startswith("*"):
                current_val_lines.append(stripped)
            elif stripped:
                current_val_lines.append(stripped)
            # blank line within multi-line value → keep as separator
            elif not stripped and current_val_lines:
                current_val_lines.append("")

    if current_key:
        fields[current_key] = "\n".join(current_val_lines).strip()

    return fields


def parse_items_from_section(section_lines):
    """Parse một section thành danh sách items.
    Items có thể bắt đầu bằng heading ### hoặc #### (VD: ### BR-001, #### UI-01).
    Trả về list of (item_id, fields_dict).
    Chỉ nhận diện heading là item nếu text sau # khớp pattern ID
    (VD: BR-001, UI-01, FR-01, WF-01, VAL-01, ERR-001, OQ-01, PERF-01...)."""
    items = []
    current_id = None
    current_lines = []

    for line in section_lines:
        stripped = line.strip()
        # Skip markdown horizontal rules
        if re.match(r"^-{3,}$", stripped) or re.match(r"^\*{3,}$", stripped):
            continue

        m = re.match(r"^#{2,5}\s+(.+)$", line)
        if m:
            candidate_id = m.group(1).strip()
            if ITEM_ID_PATTERN.match(candidate_id):
                # Save previous item
                if current_id is not None:
                    fields = parse_item_fields(current_lines)
                    items.append((current_id, fields))
                current_id = candidate_id
                current_lines = []
            else:
                # Not an item heading, treat as content if inside an item
                current_lines.append(line)
        else:
            current_lines.append(line)

    # Last item
    if current_id is not None:
        fields = parse_item_fields(current_lines)
        items.append((current_id, fields))

    return items


def _collect_post_item_lines(section_lines):
    """Trả về các dòng xuất hiện SAU toàn bộ item bodies trong section.
    Phát hiện kết thúc item body khi gặp md table (|), heading mới (#), hoặc
    dòng non-bullet sau blank line kể từ khi đã thấy ít nhất một bullet field."""
    last_item_pos = -1
    for idx, line in enumerate(section_lines):
        m = re.match(r"^#{2,5}\s+(.+)$", line)
        if m and ITEM_ID_PATTERN.match(m.group(1).strip()):
            last_item_pos = idx

    if last_item_pos < 0:
        return []

    post_lines = []
    body_ended = False
    last_was_blank = False
    has_field = False

    for line in section_lines[last_item_pos + 1:]:
        stripped = line.strip()
        if body_ended:
            post_lines.append(line)
        elif not stripped:
            last_was_blank = True
        elif re.match(r"^\s*-\s+\*\*(.+?):\*\*", line):
            has_field = True
            last_was_blank = False
        elif stripped.startswith("|") or stripped.startswith("#"):
            body_ended = True
            post_lines.append(line)
        elif has_field and last_was_blank and not stripped.startswith(("-", "*")):
            body_ended = True
            post_lines.append(line)
        else:
            last_was_blank = False

    return post_lines


def split_into_sections(body):
    """Chia body markdown thành các sections theo ## headings.
    Trả về list of (heading_text, section_lines)."""
    sections = []
    current_heading = None
    current_lines = []

    for line in body.split("\n"):
        m = re.match(r"^##\s+(.+)$", line)
        if m:
            if current_heading is not None:
                sections.append((current_heading, current_lines))
            current_heading = m.group(1).strip()
            current_lines = []
        else:
            current_lines.append(line)

    if current_heading is not None:
        sections.append((current_heading, current_lines))

    return sections


def split_subsections(section_lines):
    """Chia section_lines thành subsections theo ### headings.
    Trả về list of (subsection_heading, lines).
    Lines trước subsection đầu tiên có heading = None."""
    subsections = []
    current_heading = None
    current_lines = []

    for line in section_lines:
        m = re.match(r"^###\s+(.+)$", line)
        if m:
            subsections.append((current_heading, current_lines))
            current_heading = m.group(1).strip()
            current_lines = []
        else:
            current_lines.append(line)

    subsections.append((current_heading, current_lines))
    return subsections


# =============================================================================
# TABLE RENDERERS — Mỗi loại item có cấu trúc table riêng
# =============================================================================

def render_table_header(table, headers):
    """Style header row của table."""
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = ""
        p = hdr_cells[i].paragraphs[0]
        run = p.add_run(h)
        run.bold = True
        run.font.size = Pt(9.5)
        run.font.color.rgb = HEADER_FONT_COLOR
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_cell_shading(hdr_cells[i], HEADER_COLOR)
        set_cell_vertical_alignment(hdr_cells[i], "center")


def render_br_table(doc, items):
    """Render Business Rules items dưới dạng table."""
    headers = ["ID", "Rule", "Source", "Note"]
    table = doc.add_table(rows=1, cols=4)
    table.style = "Table Grid"
    render_table_header(table, headers)

    for item_id, fields in items:
        row = table.add_row().cells
        add_cell_content(row[0], item_id, font_size=Pt(9.5))
        add_cell_content(row[1], fields.get("Rule", ""), font_size=Pt(9.5))
        add_cell_content(row[2], fields.get("Source", ""), font_size=Pt(9.5))
        add_cell_content(row[3], fields.get("Note", ""), font_size=Pt(9.5))

    # Column widths
    table.columns[0].width = Cm(2)
    table.columns[1].width = Cm(7)
    table.columns[2].width = Cm(5)
    table.columns[3].width = Cm(4.5)
    return table


def render_ui_table(doc, items):
    """Render UI Components items dưới dạng table."""
    headers = ["ID", "Desc", "Label", "Value", "Control type", "Format", "Behavior", "Note"]
    table = doc.add_table(rows=1, cols=8)
    table.style = "Table Grid"
    render_table_header(table, headers)

    for item_id, fields in items:
        row = table.add_row().cells
        add_cell_content(row[0], item_id, font_size=Pt(8.5))
        add_cell_content(row[1], fields.get("Desc", ""), font_size=Pt(8.5))
        add_cell_content(row[2], fields.get("Label", ""), font_size=Pt(8.5))
        add_cell_content(row[3], fields.get("Value", ""), font_size=Pt(8.5))
        add_cell_content(row[4], fields.get("Control type", ""), font_size=Pt(8.5))
        add_cell_content(row[5], fields.get("Format", ""), font_size=Pt(8.5))
        add_cell_content(row[6], fields.get("Behavior", ""), font_size=Pt(8.5))
        add_cell_content(row[7], fields.get("Note", ""), font_size=Pt(8.5))

    table.columns[0].width = Cm(1.5)
    table.columns[1].width = Cm(3)
    table.columns[2].width = Cm(2)
    table.columns[3].width = Cm(4)
    table.columns[4].width = Cm(2.5)
    table.columns[5].width = Cm(2.5)
    table.columns[6].width = Cm(4)
    table.columns[7].width = Cm(3)
    return table


def render_val_table(doc, items):
    """Render Validations items dưới dạng table."""
    headers = ["ID", "UI Components", "Trigger", "Condition", "Error Message", "Note"]
    table = doc.add_table(rows=1, cols=6)
    table.style = "Table Grid"
    render_table_header(table, headers)

    for item_id, fields in items:
        row = table.add_row().cells
        add_cell_content(row[0], item_id, font_size=Pt(9))
        add_cell_content(row[1], fields.get("UI Components", ""), font_size=Pt(9))
        add_cell_content(row[2], fields.get("Trigger", ""), font_size=Pt(9))
        add_cell_content(row[3], fields.get("Condition", ""), font_size=Pt(9))
        add_cell_content(row[4], fields.get("Error Message", ""), font_size=Pt(9))
        add_cell_content(row[5], fields.get("Note", ""), font_size=Pt(9))

    table.columns[0].width = Cm(1.8)
    table.columns[1].width = Cm(2.5)
    table.columns[2].width = Cm(2.5)
    table.columns[3].width = Cm(4)
    table.columns[4].width = Cm(3)
    table.columns[5].width = Cm(4)
    return table


def render_err_table(doc, items):
    """Render Error Messages items dưới dạng table."""
    headers = ["ID", "Message", "Note"]
    table = doc.add_table(rows=1, cols=3)
    table.style = "Table Grid"
    render_table_header(table, headers)

    for item_id, fields in items:
        row = table.add_row().cells
        add_cell_content(row[0], item_id, font_size=Pt(9.5))
        add_cell_content(row[1], fields.get("Message", ""), font_size=Pt(9.5))
        add_cell_content(row[2], fields.get("Note", ""), font_size=Pt(9.5))

    table.columns[0].width = Cm(2.5)
    table.columns[1].width = Cm(8)
    table.columns[2].width = Cm(7)
    return table


def render_fr_table(doc, items):
    """Render Functional Requirements items dưới dạng table."""
    headers = ["ID", "Trigger", "Main Flow", "Alternative / Error", "Source", "Note"]
    table = doc.add_table(rows=1, cols=6)
    table.style = "Table Grid"
    render_table_header(table, headers)

    for item_id, fields in items:
        row = table.add_row().cells
        add_cell_content(row[0], item_id, font_size=Pt(9))
        add_cell_content(row[1], fields.get("Trigger", ""), font_size=Pt(9))

        # Main Flow — keep numbered list formatting
        main_flow = fields.get("Main Flow", "")
        add_cell_content(row[2], main_flow, font_size=Pt(9))

        alt_err = fields.get("Alternative / Error", "")
        add_cell_content(row[3], alt_err, font_size=Pt(9))
        add_cell_content(row[4], fields.get("Source", ""), font_size=Pt(9))
        add_cell_content(row[5], fields.get("Note", ""), font_size=Pt(9))

    table.columns[0].width = Cm(1.5)
    table.columns[1].width = Cm(3.5)
    table.columns[2].width = Cm(5.5)
    table.columns[3].width = Cm(4)
    table.columns[4].width = Cm(3)
    table.columns[5].width = Cm(3)
    return table


def render_wf_table(doc, items):
    """Render Wireframe items dưới dạng table."""
    headers = ["ID", "Desc", "Version", "Reference / Image"]
    table = doc.add_table(rows=1, cols=4)
    table.style = "Table Grid"
    render_table_header(table, headers)

    for item_id, fields in items:
        row = table.add_row().cells
        add_cell_content(row[0], item_id, font_size=Pt(9.5))
        add_cell_content(row[1], fields.get("Desc", ""), font_size=Pt(9.5))
        add_cell_content(row[2], fields.get("Version", ""), font_size=Pt(9.5))
        add_cell_content(row[3], fields.get("Reference / Image", ""), font_size=Pt(9.5))

    table.columns[0].width = Cm(2)
    table.columns[1].width = Cm(7)
    table.columns[2].width = Cm(2)
    table.columns[3].width = Cm(7)
    return table


def render_nfr_table(doc, items, category):
    """Render NFR items dưới dạng table. Cấu trúc khác nhau theo category."""
    if category == "Performance":
        headers = ["ID", "Scenario", "Requirement", "Note"]
        fields_map = ["Scenario", "Requirement", "Note"]
    elif category == "Security":
        headers = ["ID", "Category", "Requirement", "Note"]
        fields_map = ["Category", "Requirement", "Note"]
    elif category in ("Logging & Auditing", "Logging"):
        headers = ["ID", "Event", "Data", "Retention", "Note"]
        fields_map = ["Event", "Data", "Retention", "Note"]
    elif category in ("Monitoring & Alerting", "Monitoring"):
        headers = ["ID", "Metric", "Condition", "Alert Level", "Alert Channel", "Scope"]
        fields_map = ["Metric", "Condition", "Alert Level", "Alert Channel", "Scope"]
    elif category == "Availability":
        headers = ["ID", "Requirement", "Note"]
        fields_map = ["Requirement", "Note"]
    elif category == "Compatibility":
        headers = ["ID", "Name", "Version", "Support", "Note"]
        fields_map = ["Name", "Version", "Support", "Note"]
    else:
        # Generic fallback
        all_keys = set()
        for _, fields in items:
            all_keys.update(fields.keys())
        fields_map = sorted(all_keys)
        headers = ["ID"] + fields_map

    ncols = len(headers)
    table = doc.add_table(rows=1, cols=ncols)
    table.style = "Table Grid"
    render_table_header(table, headers)

    for item_id, fields in items:
        row = table.add_row().cells
        add_cell_content(row[0], item_id, font_size=Pt(9.5))
        for ci, key in enumerate(fields_map, 1):
            add_cell_content(row[ci], fields.get(key, ""), font_size=Pt(9.5))

    return table


def render_oq_table(doc, items):
    """Render Open Questions items dưới dạng table."""
    headers = ["ID", "Question / Proposal", "Related to", "Answer"]
    table = doc.add_table(rows=1, cols=4)
    table.style = "Table Grid"
    render_table_header(table, headers)

    for item_id, fields in items:
        row = table.add_row().cells
        add_cell_content(row[0], item_id, font_size=Pt(9.5))
        add_cell_content(row[1], fields.get("Question / Proposal", ""), font_size=Pt(9.5))
        add_cell_content(row[2], fields.get("Related to", ""), font_size=Pt(9.5))
        add_cell_content(row[3], fields.get("Answer", ""), font_size=Pt(9.5))

    table.columns[0].width = Cm(2)
    table.columns[1].width = Cm(9)
    table.columns[2].width = Cm(3)
    table.columns[3].width = Cm(5)
    return table


# =============================================================================
# CONTENT RENDERERS — Render text content (bullets, paragraphs) ngoài table
# =============================================================================

def is_md_table_line(stripped):
    """Trả về True nếu dòng là một hàng của markdown table (bắt đầu bằng |)."""
    return stripped.startswith("|")


def parse_md_table(table_lines):
    """Parse các dòng markdown table thành (headers, rows).
    Dòng separator (|---|---| ) bị bỏ qua.
    Trả về (headers: list[str], rows: list[list[str]])."""
    headers = []
    rows = []
    for line in table_lines:
        stripped = line.strip()
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        # Bỏ qua dòng separator: tất cả cells chỉ chứa -, :
        if all(re.match(r"^:?-+:?$", c) for c in cells if c):
            continue
        if not headers:
            headers = cells
        else:
            rows.append(cells)
    return headers, rows


def render_md_table(doc, headers, rows):
    """Render markdown table đã parse thành Word table."""
    if not headers:
        return None
    ncols = len(headers)
    table = doc.add_table(rows=1, cols=ncols)
    table.style = "Table Grid"
    render_table_header(table, headers)
    for row_data in rows:
        row_cells = table.add_row().cells
        for ci in range(ncols):
            cell_text = row_data[ci] if ci < len(row_data) else ""
            add_cell_content(row_cells[ci], cell_text, font_size=Pt(9.5))
    return table


def render_code_block(doc, code_lines, lang=""):
    """Render fenced code block as shaded Consolas paragraph(s).
    If lang is given, prepend a darker header line showing the language name."""
    if lang:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(lang)
        run.font.name = "Consolas"
        run.font.size = Pt(8)
        run.font.color.rgb = RGBColor(0x44, 0x44, 0x44)
        pPr = p._p.get_or_add_pPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), CODE_LANG_BG_COLOR)
        pPr.append(shd)

    for line in code_lines:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(line)
        run.font.name = "Consolas"
        run.font.size = Pt(9)
        pPr = p._p.get_or_add_pPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), CODE_BG_COLOR)
        pPr.append(shd)


def render_plain_lines(doc, lines):
    """Render các dòng text thông thường (bullets, paragraphs, numbered list, images, md tables, code blocks)."""
    i = 0
    in_code_block = False
    code_lang = ""
    code_lines = []

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # ── Code fence ──────────────────────────────────────────────────────
        if stripped.startswith("```"):
            if not in_code_block:
                in_code_block = True
                code_lang = stripped[3:].strip()
                code_lines = []
                i += 1
                continue
            elif stripped == "```":
                in_code_block = False
                render_code_block(doc, code_lines, code_lang)
                i += 1
                continue

        if in_code_block:
            code_lines.append(line)
            i += 1
            continue

        if not stripped:
            i += 1
            continue
        if stripped == "---":
            i += 1
            continue

        # Skip sub-headings (### or ####) — already handled by section split
        if stripped.startswith("#"):
            i += 1
            continue

        # Detect markdown table: gom tất cả dòng table liên tiếp rồi render
        if is_md_table_line(stripped):
            table_lines = []
            while i < len(lines) and is_md_table_line(lines[i].strip()):
                table_lines.append(lines[i])
                i += 1
            headers, rows = parse_md_table(table_lines)
            if headers:
                render_md_table(doc, headers, rows)
            continue

        # Standalone image line: ![alt](src)
        img_match = re.match(r"^!\[(.*?)\]\((.+?)\)$", stripped)
        if img_match:
            alt_text = img_match.group(1)
            img_src = img_match.group(2)
            resolved = resolve_image_path(img_src)
            if resolved:
                p = doc.add_paragraph()
                insert_image(p, resolved, alt_text)
            elif img_src.startswith("http"):
                p = doc.add_paragraph()
                add_hyperlink(p, img_src, f"[Image: {alt_text or img_src}]")
            else:
                p = doc.add_paragraph()
                p.add_run(f"[Image: {alt_text}]({img_src})")
            i += 1
            continue

        # Bold-label bullet: - **Key:** value
        m = re.match(r"^\s*-\s+\*\*(.+?):\*\*\s*(.*)", stripped)
        if m:
            label, rest = m.group(1), m.group(2)
            p = doc.add_paragraph(style="List Bullet")
            run = p.add_run(f"{label}: ")
            run.bold = True
            run.font.size = Pt(10)
            add_formatted_text(p, rest)
            set_paragraph_font(p, Pt(10))
            i += 1
            continue

        # Plain bullet: - text
        m = re.match(r"^\s*-\s+(.*)", stripped)
        if m:
            p = doc.add_paragraph(style="List Bullet")
            add_formatted_text(p, m.group(1))
            set_paragraph_font(p, Pt(10))
            i += 1
            continue

        # Numbered list: 1. text
        m = re.match(r"^\s*(\d+)\.\s+(.*)", stripped)
        if m:
            p = doc.add_paragraph(style="List Number")
            add_formatted_text(p, m.group(2))
            set_paragraph_font(p, Pt(10))
            i += 1
            continue

        # Regular paragraph
        p = doc.add_paragraph()
        add_formatted_text(p, stripped)
        set_paragraph_font(p, Pt(10))
        i += 1


# =============================================================================
# SECTION-LEVEL RENDERERS
# =============================================================================

# NFR category names mapping to detect categories in ### headings
NFR_CATEGORIES = [
    "Performance", "Security", "Logging & Auditing", "Logging",
    "Monitoring & Alerting", "Monitoring", "Availability", "Compatibility"
]


def detect_item_type(subsection_heading, items):
    """Xác định loại item để chọn renderer phù hợp."""
    if not items:
        return None

    first_id = items[0][0]

    if re.match(r"^BR-\d+", first_id):
        return "BR"
    if re.match(r"^UI-\d+", first_id):
        return "UI"
    if re.match(r"^VAL-\d+", first_id):
        return "VAL"
    if re.match(r"^ERR-\d+", first_id):
        return "ERR"
    if re.match(r"^FR-\d+", first_id):
        return "FR"
    if re.match(r"^WF-\d+", first_id):
        return "WF"
    if re.match(r"^OQ-\d+", first_id):
        return "OQ"
    if re.match(r"^(PERF|SEC|LOG|MON|AVL|CMP)-\d+", first_id):
        return "NFR"
    return None


def get_nfr_category_from_heading(heading):
    """Map heading text sang NFR category."""
    if not heading:
        return "General"
    for cat in NFR_CATEGORIES:
        if cat.lower() in heading.lower():
            return cat
    return heading


def render_section_overview(doc, section_lines):
    """Render Overview section — chia thành subsections, render text."""
    subsections = split_subsections(section_lines)
    for heading, lines in subsections:
        if heading:
            h = doc.add_heading(level=3)
            run = h.add_run(heading)
            run.font.size = Pt(12)
            run.font.color.rgb = HEADING3_COLOR
        render_plain_lines(doc, lines)


def render_section_with_items(doc, section_lines, section_heading):
    """Render section có items (BR, FR, UI, NFR, OQ...).
    Strategy:
    1. Thử parse items trực tiếp từ toàn bộ section (cho BR, FR, OQ dùng ### items)
    2. Nếu tìm thấy items → render table
    3. Nếu không → chia subsections, thử parse items trong mỗi subsection
    """
    # Strategy 1: Parse items trực tiếp từ toàn bộ section
    all_items = parse_items_from_section(section_lines)

    if all_items:
        # Check if all items are same type → single table
        first_type = detect_item_type(section_heading, all_items)

        # Verify all items are same type by ID prefix
        all_same_type = True
        if first_type:
            first_prefix = re.match(r"^([A-Z]+)-", all_items[0][0])
            if first_prefix:
                prefix = first_prefix.group(1)
                all_same_type = all(
                    item_id.startswith(prefix + "-") for item_id, _ in all_items
                )

        if first_type and first_type != "NFR" and all_same_type:
            # Render pre-item plain text
            pre_text = []
            for line in section_lines:
                m = re.match(r"^#{2,5}\s+(.+)$", line)
                if m and ITEM_ID_PATTERN.match(m.group(1).strip()):
                    break
                pre_text.append(line)
            if pre_text:
                render_plain_lines(doc, pre_text)

            if first_type == "BR":
                render_br_table(doc, all_items)
            elif first_type == "UI":
                render_ui_table(doc, all_items)
            elif first_type == "VAL":
                render_val_table(doc, all_items)
            elif first_type == "ERR":
                render_err_table(doc, all_items)
            elif first_type == "FR":
                render_fr_table(doc, all_items)
            elif first_type == "WF":
                render_wf_table(doc, all_items)
            elif first_type == "OQ":
                render_oq_table(doc, all_items)

            # Render any content after all items (e.g., md tables in Appendix or mixed sections)
            post_lines = _collect_post_item_lines(section_lines)
            if post_lines:
                render_plain_lines(doc, post_lines)

            doc.add_paragraph()
            return

    # Strategy 2: Chia subsections (dùng cho UI Specification, NFR có categories...)
    subsections = split_subsections(section_lines)

    for heading, lines in subsections:
        if heading:
            # Skip heading if it's an item ID (already handled)
            if ITEM_ID_PATTERN.match(heading):
                continue
            h = doc.add_heading(level=3)
            run = h.add_run(heading)
            run.font.size = Pt(12)
            run.font.color.rgb = HEADING3_COLOR

        # Check items in this subsection
        items = parse_items_from_section(lines)

        if items:
            item_type = detect_item_type(heading, items)
            if item_type == "BR":
                render_br_table(doc, items)
            elif item_type == "UI":
                render_ui_table(doc, items)
            elif item_type == "VAL":
                render_val_table(doc, items)
            elif item_type == "ERR":
                render_err_table(doc, items)
            elif item_type == "FR":
                render_fr_table(doc, items)
            elif item_type == "WF":
                render_wf_table(doc, items)
            elif item_type == "OQ":
                render_oq_table(doc, items)
            elif item_type == "NFR":
                nfr_cat = get_nfr_category_from_heading(heading)
                render_nfr_table(doc, items, nfr_cat)
            else:
                render_plain_lines(doc, lines)
        else:
            render_plain_lines(doc, lines)

    doc.add_paragraph()


# =============================================================================
# MAIN CONVERSION
# =============================================================================

def convert_srs_to_docx(md_path, docx_path):
    """Chuyển đổi file SRS markdown sang DOCX."""
    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Set base directory for resolving relative image paths
    set_md_base_dir(os.path.dirname(os.path.abspath(md_path)))

    fm, body = parse_frontmatter(content)

    # Extract document title from first # heading
    title_match = re.search(r"^#\s+(.+)$", body, re.MULTILINE)
    title = title_match.group(1).strip() if title_match else "SRS Document"

    doc = Document()

    # Set landscape orientation
    section = doc.sections[0]
    section.orientation = WD_ORIENT.LANDSCAPE
    # Swap width/height for landscape (A4: 210mm x 297mm)
    section.page_width = Mm(297)
    section.page_height = Mm(210)
    section.left_margin = Cm(1.5)
    section.right_margin = Cm(1.5)
    section.top_margin = Cm(1.5)
    section.bottom_margin = Cm(1.5)

    # Set default font
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(10)

    # ---------- Title page ----------
    title_p = doc.add_heading("", level=0)
    run = title_p.add_run(title)
    run.font.size = Pt(20)
    run.font.color.rgb = HEADING1_COLOR
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph()

    # Metadata table
    meta_table = doc.add_table(rows=0, cols=2)
    meta_table.style = "Table Grid"
    meta_rows = [
        ("Version", fm.get("version", "")),
        ("Based-on", fm.get("based-on", "")),
        ("Author", fm.get("author", "")),
        ("Created-at", fm.get("created-at", "")),
        ("Reviewer", fm.get("reviewer", "") or "-"),
        ("Reviewed-at", fm.get("reviewed-at", "") or "-"),
    ]
    for key, val in meta_rows:
        row_cells = meta_table.add_row().cells
        row_cells[0].text = ""
        p = row_cells[0].paragraphs[0]
        run = p.add_run(key)
        run.bold = True
        run.font.size = Pt(10)
        set_cell_shading(row_cells[0], "D6E4F0")
        row_cells[1].text = val
        for run in row_cells[1].paragraphs[0].runs:
            run.font.size = Pt(10)
    meta_table.columns[0].width = Cm(4)
    meta_table.columns[1].width = Cm(14)

    doc.add_page_break()

    # ---------- Body sections ----------
    sections = split_into_sections(body)

    # Sections that contain structured items → render as tables
    ITEM_SECTIONS = [
        "Business Rules", "UI Specification", "Functional Requirements",
        "Non-functional Requirements", "Open Questions"
    ]

    for section_heading, section_lines in sections:
        # Add section heading (## level)
        h = doc.add_heading(level=1)
        run = h.add_run(section_heading)
        run.font.size = Pt(16)
        run.font.color.rgb = HEADING2_COLOR

        # Determine rendering approach
        is_item_section = any(
            kw.lower() in section_heading.lower()
            for kw in ITEM_SECTIONS
        )

        if "overview" in section_heading.lower():
            render_section_overview(doc, section_lines)
        elif is_item_section:
            render_section_with_items(doc, section_lines, section_heading)
        elif "appendix" in section_heading.lower():
            render_plain_lines(doc, section_lines)
        else:
            # Try to detect items anyway
            items = parse_items_from_section(section_lines)
            if items:
                render_section_with_items(doc, section_lines, section_heading)
            else:
                render_plain_lines(doc, section_lines)

    # ---------- Save ----------
    doc.save(docx_path)
    return docx_path


# =============================================================================
# CLI
# =============================================================================

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        print("Usage: python3 export_doc.py <path/to/SRS.md> [output.docx]")
        sys.exit(1)

    md_path = sys.argv[1]
    if not os.path.isfile(md_path):
        print(f"ERROR: File không tồn tại: {md_path}")
        sys.exit(1)

    if len(sys.argv) >= 3:
        docx_path = sys.argv[2]
    else:
        docx_path = os.path.splitext(md_path)[0] + ".docx"

    # Ensure output directory exists
    out_dir = os.path.dirname(docx_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    result = convert_srs_to_docx(md_path, docx_path)
    print(f"✓ Exported: {result}")


if __name__ == "__main__":
    main()
