"""
Shared DOCX formatting helpers for Jirah builder scripts.

Every Genesis JD / Position Agreement / letter builder was carrying its own
copy of these nine helpers (~250KB of duplication across eight scripts).
This module is the single source of truth. Output is byte-for-byte identical
to the previous inline copies — the RM-Metro-Vancouver exemplar remains the
reference for canonical Genesis format.

Usage:

    from pathlib import Path
    import sys
    WS = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(WS / "scripts"))
    from jirah_docx import (  # type: ignore
        EM, new_genesis_doc, title, subtitle, section, subsection,
        body, bullet, make_table,
    )

    doc = new_genesis_doc()
    title(doc, "PROJECT MANAGER")
    subtitle(doc, "Genesis Controls  |  Operational Leadership Track  |  v5")
    section(doc, "About the Role")
    body(doc, "The Project Manager is Genesis's primary operational seat " + EM + " ...")

Inline **bold** markers are honoured by body(), bullet(), and table cells.
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


# ---------------- typographic constants ----------------

EM = "—"
EN = "–"
LDQ = "“"
RDQ = "”"


# ---------------- palette (Genesis canonical) ----------------

FONT = "Calibri"
BODY_PT = 10.5
TABLE_PT = 10.0

INK = "1F2937"          # table header fill / header borders
ZEBRA = "F4F1EA"        # alternating row fill
RULE = "D9D2C4"         # body cell borders
MUTED = RGBColor(0x59, 0x59, 0x59)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)


# ---------------- low-level cell helpers ----------------

def set_cell_shading(cell, hex_fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_fill)
    tc_pr.append(shd)


def set_cell_borders(cell, color: str = "BFBFBF", sz: str = "4") -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_borders = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right"):
        b = OxmlElement(f"w:{side}")
        b.set(qn("w:val"), "single")
        b.set(qn("w:sz"), sz)
        b.set(qn("w:color"), color)
        tc_borders.append(b)
    tc_pr.append(tc_borders)


# ---------------- inline run builder ----------------

def add_runs(paragraph, text, size=BODY_PT):
    """Split text on ** markers, emitting alternating bold / plain runs."""
    parts = text.split("**")
    bold_flag = False
    for chunk in parts:
        if chunk == "":
            bold_flag = not bold_flag
            continue
        r = paragraph.add_run(chunk)
        r.font.name = FONT
        r.font.size = Pt(size)
        r.bold = bold_flag
        bold_flag = not bold_flag


# Back-compat alias for scripts that called the private name.
_add_runs = add_runs


# ---------------- block-level helpers ----------------

def title(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.bold = True
    r.font.name = FONT
    r.font.size = Pt(18)


def subtitle(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.italic = True
    r.font.name = FONT
    r.font.size = Pt(11)
    r.font.color.rgb = MUTED


def section(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text.upper())
    r.bold = True
    r.font.name = FONT
    r.font.size = Pt(12)


def subsection(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(text)
    r.bold = True
    r.font.name = FONT
    r.font.size = Pt(11)


def body(doc, text, justify=True):
    p = doc.add_paragraph()
    if justify:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_runs(p, text)
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    add_runs(p, text)
    return p


def make_table(doc, headers, rows, col_widths_in=None):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.autofit = False
    if col_widths_in:
        for i, w in enumerate(col_widths_in):
            for cell in table.columns[i].cells:
                cell.width = Inches(w)

    hdr_row = table.rows[0]
    for i, h in enumerate(headers):
        cell = hdr_row.cells[i]
        cell.text = ""
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.name = FONT
        r.font.size = Pt(TABLE_PT)
        r.font.color.rgb = WHITE
        set_cell_shading(cell, INK)
        set_cell_borders(cell, color=INK, sz="6")
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

    for ri, row in enumerate(rows):
        zebra = (ri % 2 == 1)
        for ci, val in enumerate(row):
            cell = table.rows[1 + ri].cells[ci]
            cell.text = ""
            p = cell.paragraphs[0]
            add_runs(p, val)
            # Restyle every run in the cell, including the empty run that
            # `cell.text = ""` leaves behind. Matches the original inline
            # behaviour exactly.
            for run in p.runs:
                run.font.size = Pt(TABLE_PT)
                run.font.name = FONT
            if zebra:
                set_cell_shading(cell, ZEBRA)
            set_cell_borders(cell, color=RULE, sz="4")
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP

    return table


# ---------------- document scaffold ----------------

def add_page_footer(sec):
    """Centered 'Page X of Y' using Word field codes."""
    footer_p = sec.footer.paragraphs[0]
    footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = footer_p.add_run("Page ")
    fr.font.size = Pt(9)
    for instr_text in ("PAGE", "NUMPAGES"):
        if instr_text == "NUMPAGES":
            footer_p.add_run(" of ").font.size = Pt(9)
        fld_begin = OxmlElement("w:fldChar"); fld_begin.set(qn("w:fldCharType"), "begin")
        instr = OxmlElement("w:instrText"); instr.text = instr_text
        fld_end = OxmlElement("w:fldChar"); fld_end.set(qn("w:fldCharType"), "end")
        r = footer_p.add_run()
        r._r.append(fld_begin); r._r.append(instr); r._r.append(fld_end)
    return footer_p


# Back-compat alias for scripts that called the shorter name.
page_footer = add_page_footer


def new_genesis_doc(footer=True):
    """Letter-size document with Genesis canonical margins, Normal style, footer."""
    doc = Document()

    sec = doc.sections[0]
    sec.page_width = Inches(8.5)
    sec.page_height = Inches(11.0)
    sec.top_margin = Inches(1.1)
    sec.bottom_margin = Inches(0.8)
    sec.left_margin = Inches(0.9)
    sec.right_margin = Inches(0.9)

    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(BODY_PT)

    if footer:
        add_page_footer(sec)

    return doc
