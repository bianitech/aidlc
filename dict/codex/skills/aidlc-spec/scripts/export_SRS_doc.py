#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
export_doc.py — Chuyển đổi file SRS markdown sang DOCX.

Sử dụng:
    python3 docs/scripts/export_doc.py <path/to/SRS.md> [output.docx]

Nếu không chỉ định output, file docx sẽ được tạo cùng thư mục với file .md.

Các hạng mục (BR, UI Components, Validations, FR, NFR, Error Messages,
Open Questions, Wireframe) được viết dưới dạng markdown table trong SRS.md
và sẽ được render thành Word table trong docx với column widths cố định.
"""

import re
import sys
import os

try:
    from docx import Document
    from docx.shared import Pt, RGBColor, Cm, Mm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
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

_PAGE_USABLE_CM = 26.7

_DIM_COL_RE = re.compile(r"^(source|ref(erence)?s?)$", re.IGNORECASE)

_BR_RE = re.compile(r"<br\s*/?>", re.IGNORECASE)


def _normalize_html(text: str) -> str:
    return _BR_RE.sub("\n", text).replace("&nbsp;", " ")


DIM_FONT_SIZE  = Pt(8)
DIM_FONT_COLOR = RGBColor(0xAA, 0xAA, 0xAA)

# Priority-ordered list of (pattern, width_cm). First match wins.
# Columns not matching any pattern → None (auto width, not set explicitly).
COL_WIDTH_RULES = [
    (re.compile(r"^(id|#|no\.?|stt)$", re.IGNORECASE), 2.0),
    (re.compile(r"^(rule|business\s+rule)$", re.IGNORECASE), 16.0),
    (re.compile(r"^(desc|description|content|text)$", re.IGNORECASE, ), 8.0),
]


def _col_width_cm(header: str):
    h = header.strip()
    for pattern, width in COL_WIDTH_RULES:
        if pattern.match(h):
            return width
    return None


def set_cell_shading(cell, color_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color_hex)
    tcPr.append(shd)


def set_cell_vertical_alignment(cell, align="top"):
    tcPr = cell._tc.get_or_add_tcPr()
    val_align = OxmlElement("w:vAlign")
    val_align.set(qn("w:val"), align)
    tcPr.append(val_align)


_md_base_dir = ""


def set_md_base_dir(path):
    global _md_base_dir
    _md_base_dir = path


def add_hyperlink(paragraph, url, text):
    part = paragraph.part
    r_id = part.relate_to(
        url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)

    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")

    color_elem = OxmlElement("w:color")
    color_elem.set(qn("w:val"), "0563C1")
    rPr.append(color_elem)

    u_elem = OxmlElement("w:u")
    u_elem.set(qn("w:val"), "single")
    rPr.append(u_elem)

    sz_elem = OxmlElement("w:sz")
    sz_elem.set(qn("w:val"), "20")
    rPr.append(sz_elem)

    new_run.append(rPr)
    new_run.text = text
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def resolve_image_path(img_src):
    if img_src.startswith("http://") or img_src.startswith("https://"):
        return None
    abs_path = img_src if os.path.isabs(img_src) else os.path.join(_md_base_dir, img_src)
    abs_path = os.path.normpath(abs_path)
    return abs_path if os.path.isfile(abs_path) else None


def insert_image(paragraph, img_path, alt_text="", max_width=Cm(24)):
    try:
        paragraph.add_run().add_picture(img_path, width=max_width)
    except Exception:
        try:
            paragraph.add_run().add_picture(img_path)
        except Exception as e:
            paragraph.add_run(f"[Image không thể nhúng: {alt_text or img_path}] ({e})")


def add_formatted_text(paragraph, text):
    """Parse inline markdown (**bold**, `code`, [text](url), ![alt](src))."""
    text = _normalize_html(text)
    pattern = r"(!\[.*?\]\(.+?\)|\[.+?\]\(.+?\)|\*\*.+?\*\*|`.+?`)"
    for s_idx, seg in enumerate(text.split("\n")):
        if s_idx > 0:
            paragraph.add_run().add_break()
        for tok in re.split(pattern, seg):
            if not tok:
                continue
            img_match = re.match(r"^!\[(.*?)\]\((.+?)\)$", tok)
            if img_match:
                alt_text, img_src = img_match.group(1), img_match.group(2)
                resolved = resolve_image_path(img_src)
                if resolved:
                    insert_image(paragraph, resolved, alt_text)
                elif img_src.startswith("http"):
                    add_hyperlink(paragraph, img_src, f"[Image: {alt_text or img_src}]")
                else:
                    paragraph.add_run(f"[Image: {alt_text}]({img_src})")
                continue
            link_match = re.match(r"^\[(.+?)\]\((.+?)\)$", tok)
            if link_match:
                add_hyperlink(paragraph, link_match.group(2), link_match.group(1))
                continue
            if tok.startswith("**") and tok.endswith("**"):
                paragraph.add_run(tok[2:-2]).bold = True
                continue
            if tok.startswith("`") and tok.endswith("`"):
                run = paragraph.add_run(tok[1:-1])
                run.font.name = "Consolas"
                run.font.size = Pt(9.5)
                continue
            paragraph.add_run(tok)


def set_paragraph_font(paragraph, size=Pt(10)):
    """Set font size, giữ nguyên font của inline code (Consolas)."""
    for run in paragraph.runs:
        if run.font.name != "Consolas":
            run.font.size = size


def add_cell_content(cell, text, font_size=Pt(9.5), dim=False):
    """Thêm nội dung vào cell. Newline trong text → nhiều paragraphs."""
    if dim:
        font_size = DIM_FONT_SIZE
    cell.text = ""
    text = _normalize_html(text) if text else ""
    for idx, line in enumerate(text.split("\n") if text else [""]):
        p = cell.paragraphs[0] if idx == 0 else cell.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        add_formatted_text(p, line)
        for run in p.runs:
            if run.font.name != "Consolas" or dim:
                run.font.size = font_size
            if dim:
                run.font.color.rgb = DIM_FONT_COLOR
    set_cell_vertical_alignment(cell, "top")


# =============================================================================
# MARKDOWN PARSER
# =============================================================================

def parse_frontmatter(content):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", content, re.DOTALL)
    if not m:
        return {}, content
    fm = {}
    for line in m.group(1).split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, m.group(2)


def parse_md_table(table_lines):
    """Parse dòng markdown table thành (headers, rows). Bỏ qua dòng separator."""
    headers, rows = [], []
    for line in table_lines:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if all(re.match(r"^:?-+:?$", c) for c in cells if c):
            continue
        if not headers:
            headers = cells
        else:
            rows.append(cells)
    return headers, rows


def split_into_sections(body):
    """Chia body markdown thành sections theo ## headings."""
    sections, current_heading, current_lines = [], None, []
    for line in body.split("\n"):
        m = re.match(r"^##\s+(.+)$", line)
        if m:
            if current_heading is not None:
                sections.append((current_heading, current_lines))
            current_heading, current_lines = m.group(1).strip(), []
        else:
            current_lines.append(line)
    if current_heading is not None:
        sections.append((current_heading, current_lines))
    return sections


def split_subsections(section_lines):
    """Chia section_lines thành subsections theo ### headings."""
    subsections, current_heading, current_lines = [], None, []
    for line in section_lines:
        m = re.match(r"^###\s+(.+)$", line)
        if m:
            subsections.append((current_heading, current_lines))
            current_heading, current_lines = m.group(1).strip(), []
        else:
            current_lines.append(line)
    subsections.append((current_heading, current_lines))
    return subsections


# =============================================================================
# TABLE RENDERERS
# =============================================================================

def render_table_header(table, headers):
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


def render_md_table(doc, headers, rows, widths=None):
    """Render parsed markdown table thành Word table."""
    if not headers:
        return None

    dim_flags = [bool(_DIM_COL_RE.match(h.strip())) for h in headers]

    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    render_table_header(table, headers)
    for row_data in rows:
        row_cells = table.add_row().cells
        for ci in range(len(headers)):
            cell_text = row_data[ci] if ci < len(row_data) else ""
            add_cell_content(row_cells[ci], cell_text, dim=dim_flags[ci])

    if widths:
        for i, w in enumerate(widths):
            table.columns[i].width = Cm(w)
    else:
        raw = [_col_width_cm(h) for h in headers]
        auto_count = sum(1 for w in raw if w is None)
        declared_total = sum(w for w in raw if w is not None)
        if auto_count > 0:
            remaining = max(_PAGE_USABLE_CM - declared_total, auto_count * 2.0)
            auto_w = remaining / auto_count
            raw = [w if w is not None else auto_w for w in raw]
        total = sum(raw)
        if total > _PAGE_USABLE_CM:
            scale = _PAGE_USABLE_CM / total
            raw = [w * scale for w in raw]
        for i, w in enumerate(raw):
            table.columns[i].width = Cm(w)

    return table


# =============================================================================
# CONTENT RENDERERS
# =============================================================================

def render_code_block(doc, code_lines, lang=""):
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
    """Render text thông thường: bullets, paragraphs, numbered list, images, md tables, code."""
    i = 0
    in_code_block = False
    code_lang = ""
    code_lines = []

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            if not in_code_block:
                in_code_block = True
                code_lang = stripped[3:].strip()
                code_lines = []
            elif stripped == "```":
                in_code_block = False
                render_code_block(doc, code_lines, code_lang)
            i += 1
            continue

        if in_code_block:
            code_lines.append(line)
            i += 1
            continue

        if not stripped or stripped == "---":
            i += 1
            continue

        if stripped.startswith("#"):
            i += 1
            continue

        if stripped.startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i])
                i += 1
            headers, rows = parse_md_table(table_lines)
            if headers:
                render_md_table(doc, headers, rows)
            continue

        img_match = re.match(r"^!\[(.*?)\]\((.+?)\)$", stripped)
        if img_match:
            alt_text, img_src = img_match.group(1), img_match.group(2)
            resolved = resolve_image_path(img_src)
            p = doc.add_paragraph()
            if resolved:
                insert_image(p, resolved, alt_text)
            elif img_src.startswith("http"):
                add_hyperlink(p, img_src, f"[Image: {alt_text or img_src}]")
            else:
                p.add_run(f"[Image: {alt_text}]({img_src})")
            i += 1
            continue

        m = re.match(r"^\s*-\s+\*\*(.+?):\*\*\s*(.*)", stripped)
        if m:
            p = doc.add_paragraph(style="List Bullet")
            run = p.add_run(f"{m.group(1)}: ")
            run.bold = True
            run.font.size = Pt(10)
            add_formatted_text(p, m.group(2))
            set_paragraph_font(p, Pt(10))
            i += 1
            continue

        m = re.match(r"^\s*-\s+(.*)", stripped)
        if m:
            p = doc.add_paragraph(style="List Bullet")
            add_formatted_text(p, m.group(1))
            set_paragraph_font(p, Pt(10))
            i += 1
            continue

        m = re.match(r"^\s*(\d+)\.\s+(.*)", stripped)
        if m:
            p = doc.add_paragraph(style="List Number")
            add_formatted_text(p, m.group(2))
            set_paragraph_font(p, Pt(10))
            i += 1
            continue

        p = doc.add_paragraph()
        add_formatted_text(p, stripped)
        set_paragraph_font(p, Pt(10))
        i += 1


# =============================================================================
# SECTION-LEVEL RENDERERS
# =============================================================================

def render_section_overview(doc, section_lines):
    for heading, lines in split_subsections(section_lines):
        if heading:
            h = doc.add_heading(level=3)
            run = h.add_run(heading)
            run.font.size = Pt(12)
            run.font.color.rgb = HEADING3_COLOR
        render_plain_lines(doc, lines)


def _render_subsection(doc, heading, lines):
    """Render một subsection: heading → nội dung trước table → table → nội dung sau."""
    if heading and not ITEM_ID_PATTERN.match(heading):
        h = doc.add_heading(level=3)
        run = h.add_run(heading)
        run.font.size = Pt(12)
        run.font.color.rgb = HEADING3_COLOR

    # Tìm vị trí bắt đầu của markdown table
    table_start = next(
        (i for i, l in enumerate(lines) if l.strip().startswith("|")), None
    )

    if table_start is None:
        render_plain_lines(doc, lines)
        return

    if table_start > 0:
        render_plain_lines(doc, lines[:table_start])

    # Gom các dòng table liên tiếp
    table_lines, i = [], table_start
    while i < len(lines) and lines[i].strip().startswith("|"):
        table_lines.append(lines[i])
        i += 1

    headers, rows = parse_md_table(table_lines)
    if headers:
        render_md_table(doc, headers, rows)

    if i < len(lines):
        render_plain_lines(doc, lines[i:])


def render_section_with_items(doc, section_lines):
    for heading, lines in split_subsections(section_lines):
        _render_subsection(doc, heading, lines)
    doc.add_paragraph()


# =============================================================================
# MAIN CONVERSION
# =============================================================================

def convert_srs_to_docx(md_path, docx_path):
    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()

    set_md_base_dir(os.path.dirname(os.path.abspath(md_path)))

    fm, body = parse_frontmatter(content)

    title_match = re.search(r"^#\s+(.+)$", body, re.MULTILINE)
    title = title_match.group(1).strip() if title_match else "SRS Document"

    doc = Document()

    section = doc.sections[0]
    section.orientation = WD_ORIENT.LANDSCAPE
    section.page_width = Mm(297)
    section.page_height = Mm(210)
    section.left_margin = Cm(1.5)
    section.right_margin = Cm(1.5)
    section.top_margin = Cm(1.5)
    section.bottom_margin = Cm(1.5)

    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(10)

    # Title
    title_p = doc.add_heading("", level=0)
    run = title_p.add_run(title)
    run.font.size = Pt(20)
    run.font.color.rgb = HEADING1_COLOR
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph()

    # Metadata table
    meta_table = doc.add_table(rows=0, cols=2)
    meta_table.style = "Table Grid"
    for key, val in [
        ("Version",     fm.get("version", "")),
        ("Based-on",    fm.get("based-on", "")),
        ("Author",      fm.get("author", "")),
        ("Created-at",  fm.get("created-at", "")),
        ("Reviewer",    fm.get("reviewer", "") or "-"),
        ("Reviewed-at", fm.get("reviewed-at", "") or "-"),
    ]:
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

    # Body sections
    ITEM_SECTIONS = {
        "business rules", "ui specification", "functional requirements",
        "non-functional requirements", "open questions",
    }

    for section_heading, section_lines in split_into_sections(body):
        h = doc.add_heading(level=1)
        run = h.add_run(section_heading)
        run.font.size = Pt(16)
        run.font.color.rgb = HEADING2_COLOR

        slug = section_heading.lower()
        if "overview" in slug:
            render_section_overview(doc, section_lines)
        elif any(kw in slug for kw in ITEM_SECTIONS):
            render_section_with_items(doc, section_lines)
        else:
            render_plain_lines(doc, section_lines)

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

    docx_path = sys.argv[2] if len(sys.argv) >= 3 else os.path.splitext(md_path)[0] + ".docx"

    out_dir = os.path.dirname(docx_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    print(f"✓ Exported: {convert_srs_to_docx(md_path, docx_path)}")


if __name__ == "__main__":
    main()
