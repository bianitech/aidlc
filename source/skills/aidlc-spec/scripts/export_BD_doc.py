#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
export_BD_doc.py — Chuyển đổi file BD markdown sang DOCX.

Sử dụng:
    python3 scripts/export_BD_doc.py <path/to/BD.md> [output.docx]

Logic: heading → word heading, md table → word table, code block → shaded text,
mermaid → placeholder, blockquote → indented italic. Không có item parsing đặc biệt.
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
# CONSTANTS
# =============================================================================

HEADER_COLOR = "4472C4"
HEADER_FONT_COLOR = RGBColor(0xFF, 0xFF, 0xFF)
CODE_BG_COLOR = "F2F2F2"

HEADING_COLORS = {
    2: RGBColor(0x1F, 0x4E, 0x79),  # ##
    3: RGBColor(0x2E, 0x74, 0xB5),  # ###
    4: RGBColor(0x1F, 0x4E, 0x79),  # ####
    5: RGBColor(0x5B, 0x9B, 0xD5),  # #####
}
HEADING_SIZES = {
    2: Pt(16),
    3: Pt(13),
    4: Pt(11),
    5: Pt(10),
}
# md level → Word heading level
HEADING_WORD_LEVEL = {2: 1, 3: 2, 4: 3, 5: 4}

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
    (re.compile(
        r"^(desc|description|content|text)$",
        re.IGNORECASE,
    ), 8.0),
]


def _col_width_cm(header: str):
    h = header.strip()
    for pattern, width in COL_WIDTH_RULES:
        if pattern.match(h):
            return width
    return None


# =============================================================================
# CELL / PARAGRAPH HELPERS
# =============================================================================

def set_cell_shading(cell, color_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color_hex)
    tcPr.append(shd)


def set_cell_vertical_alignment(cell, align="top"):
    tcPr = cell._tc.get_or_add_tcPr()
    vAlign = OxmlElement("w:vAlign")
    vAlign.set(qn("w:val"), align)
    tcPr.append(vAlign)


_md_base_dir = ""


def set_md_base_dir(path):
    global _md_base_dir
    _md_base_dir = path


def add_hyperlink(paragraph, url, text):
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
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
    """Parse inline markdown: **bold**, `code`, [link](url), ![img](src)."""
    text = _normalize_html(text)
    pattern = r"(!\[.*?\]\(.+?\)|\[.+?\]\(.+?\)|\*\*.+?\*\*|`.+?`)"
    for s_idx, seg in enumerate(text.split("\n")):
        if s_idx > 0:
            paragraph.add_run().add_break()
        for tok in re.split(pattern, seg):
            if not tok:
                continue
            img_m = re.match(r"^!\[(.*?)\]\((.+?)\)$", tok)
            if img_m:
                resolved = resolve_image_path(img_m.group(2))
                if resolved:
                    insert_image(paragraph, resolved, img_m.group(1))
                elif img_m.group(2).startswith("http"):
                    add_hyperlink(paragraph, img_m.group(2), f"[Image: {img_m.group(1) or img_m.group(2)}]")
                else:
                    paragraph.add_run(f"[Image: {img_m.group(1)}]({img_m.group(2)})")
                continue
            link_m = re.match(r"^\[(.+?)\]\((.+?)\)$", tok)
            if link_m:
                add_hyperlink(paragraph, link_m.group(2), link_m.group(1))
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
    for run in paragraph.runs:
        run.font.size = size


# =============================================================================
# TABLE RENDERER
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


def add_cell_content(cell, text, font_size=Pt(9.5), dim=False):
    if dim:
        font_size = DIM_FONT_SIZE
    cell.text = ""
    text = _normalize_html(text) if text else ""
    lines = text.split("\n") if text else [""]
    for idx, line in enumerate(lines):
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


def parse_md_table(table_lines):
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


def render_md_table(doc, headers, rows):
    ncols = len(headers)
    dim_flags = [bool(_DIM_COL_RE.match(h.strip())) for h in headers]

    table = doc.add_table(rows=1, cols=ncols)
    table.style = "Table Grid"
    render_table_header(table, headers)
    for row_data in rows:
        row_cells = table.add_row().cells
        for ci in range(ncols):
            add_cell_content(row_cells[ci], row_data[ci] if ci < len(row_data) else "", dim=dim_flags[ci])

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
# SPECIAL BLOCK RENDERERS
# =============================================================================

def render_heading(doc, text, md_level):
    word_level = HEADING_WORD_LEVEL.get(md_level, 4)
    h = doc.add_heading(level=word_level)
    run = h.add_run(text)
    run.font.size = HEADING_SIZES.get(md_level, Pt(10))
    run.font.color.rgb = HEADING_COLORS.get(md_level, HEADING_COLORS[5])


CODE_LANG_BG_COLOR = "D9D9D9"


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


def render_blockquote(doc, texts):
    for text in texts:
        if not text:
            continue
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.8)
        run = p.add_run(text)
        run.italic = True
        run.font.color.rgb = RGBColor(0x60, 0x60, 0x60)
        run.font.size = Pt(9.5)


# =============================================================================
# BODY RENDERER
# =============================================================================

def render_body(doc, body):
    """Process body line by line. Converts md tables to Word tables."""
    lines = body.split("\n")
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
                # Only an exact closing fence (no language tag) ends the block;
                # lines like ```yaml inside a block are treated as content below.
                in_code_block = False
                render_code_block(doc, code_lines, code_lang)
                i += 1
                continue

        if in_code_block:
            code_lines.append(line)
            i += 1
            continue

        # ── Headings (## and deeper; # is the doc title, skipped) ──────────
        m = re.match(r"^(#{2,6})\s+(.+)$", line)
        if m:
            render_heading(doc, m.group(2).strip(), len(m.group(1)))
            i += 1
            continue

        # ── Horizontal rule ──────────────────────────────────────────────────
        if re.match(r"^-{3,}$", stripped) or re.match(r"^\*{3,}$", stripped):
            i += 1
            continue

        # ── Blockquote: collect consecutive > lines ──────────────────────────
        if stripped.startswith(">"):
            bq = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                bq.append(lines[i].strip().lstrip(">").strip())
                i += 1
            render_blockquote(doc, bq)
            continue

        # ── MD Table → Word table ────────────────────────────────────────────
        if stripped.startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i])
                i += 1
            headers, rows = parse_md_table(table_lines)
            if headers:
                render_md_table(doc, headers, rows)
            continue

        # ── Standalone image ─────────────────────────────────────────────────
        img_m = re.match(r"^!\[(.*?)\]\((.+?)\)$", stripped)
        if img_m:
            alt, src = img_m.group(1), img_m.group(2)
            resolved = resolve_image_path(src)
            p = doc.add_paragraph()
            if resolved:
                insert_image(p, resolved, alt)
            elif src.startswith("http"):
                add_hyperlink(p, src, f"[Image: {alt or src}]")
            else:
                p.add_run(f"[Image: {alt}]({src})")
            i += 1
            continue

        # ── Bold-label bullet: - **Key:** value ──────────────────────────────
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

        # ── Plain bullet ─────────────────────────────────────────────────────
        m = re.match(r"^\s*-\s+(.*)", stripped)
        if m:
            p = doc.add_paragraph(style="List Bullet")
            add_formatted_text(p, m.group(1))
            set_paragraph_font(p, Pt(10))
            i += 1
            continue

        # ── Numbered list ────────────────────────────────────────────────────
        m = re.match(r"^\s*\d+\.\s+(.*)", stripped)
        if m:
            p = doc.add_paragraph(style="List Number")
            add_formatted_text(p, m.group(1))
            set_paragraph_font(p, Pt(10))
            i += 1
            continue

        # ── Empty line ───────────────────────────────────────────────────────
        if not stripped:
            i += 1
            continue

        # ── Regular paragraph ────────────────────────────────────────────────
        p = doc.add_paragraph()
        add_formatted_text(p, stripped)
        set_paragraph_font(p, Pt(10))
        i += 1


# =============================================================================
# FRONTMATTER PARSER
# =============================================================================

def parse_frontmatter(content):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", content, re.DOTALL)
    if not m:
        return {}, content
    fm = {}
    for line in m.group(1).split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"')
    return fm, m.group(2)


# =============================================================================
# MAIN CONVERSION
# =============================================================================

def convert_bd_to_docx(md_path, docx_path):
    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()

    set_md_base_dir(os.path.dirname(os.path.abspath(md_path)))
    fm, body = parse_frontmatter(content)

    title_match = re.search(r"^#\s+(.+)$", body, re.MULTILINE)
    title = title_match.group(1).strip() if title_match else "BD Document"

    doc = Document()

    # Page setup — landscape A4
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width = Mm(297)
    sec.page_height = Mm(210)
    sec.left_margin = Cm(1.5)
    sec.right_margin = Cm(1.5)
    sec.top_margin = Cm(1.5)
    sec.bottom_margin = Cm(1.5)

    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(10)

    # ── Title ────────────────────────────────────────────────────────────────
    title_p = doc.add_heading("", level=0)
    run = title_p.add_run(title)
    run.font.size = Pt(20)
    run.font.color.rgb = HEADING_COLORS[2]
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_paragraph()

    # ── Metadata table ───────────────────────────────────────────────────────
    meta = doc.add_table(rows=0, cols=2)
    meta.style = "Table Grid"
    meta_rows = [
        ("Version",     fm.get("version", "")),
        ("SRS Ref",     fm.get("srs-ref", "")),
        ("Author",      fm.get("author", "")),
        ("Created-at",  fm.get("created-at", "")),
        ("Reviewer",    fm.get("reviewer", "") or "-"),
        ("Reviewed-at", fm.get("reviewed-at", "") or "-"),
    ]
    for key, val in meta_rows:
        cells = meta.add_row().cells
        cells[0].text = ""
        run = cells[0].paragraphs[0].add_run(key)
        run.bold = True
        run.font.size = Pt(10)
        set_cell_shading(cells[0], "D6E4F0")
        cells[1].text = val
        for run in cells[1].paragraphs[0].runs:
            run.font.size = Pt(10)
    meta.columns[0].width = Cm(4)
    meta.columns[1].width = Cm(14)

    doc.add_page_break()

    # ── Body ─────────────────────────────────────────────────────────────────
    render_body(doc, body)

    doc.save(docx_path)
    return docx_path


# =============================================================================
# CLI
# =============================================================================

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        print("Usage: python3 export_BD_doc.py <path/to/BD.md> [output.docx]")
        sys.exit(1)

    md_path = sys.argv[1]
    if not os.path.isfile(md_path):
        print(f"ERROR: File không tồn tại: {md_path}")
        sys.exit(1)

    docx_path = sys.argv[2] if len(sys.argv) >= 3 else os.path.splitext(md_path)[0] + ".docx"

    out_dir = os.path.dirname(docx_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    result = convert_bd_to_docx(md_path, docx_path)
    print(f"✓ Exported: {result}")


if __name__ == "__main__":
    main()
