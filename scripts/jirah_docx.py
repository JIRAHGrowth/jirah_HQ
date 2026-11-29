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

from pathlib import Path

from docx import Document
from docx.oxml import parse_xml
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn, nsdecls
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

# Distance from the bottom page edge to the footer, whenever the Genesis logo
# footer is used. Word defaults to 0.5", which is too tight for the 0.85"
# anchored logo. All three signed Genesis exemplars sit at 1". Applied by
# genesis_footer(); add_page_footer() leaves Word's default alone, since a
# text-only footer does not need the room.
FOOTER_DISTANCE = Inches(1.0)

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


# ---------------- Genesis footer (page number bottom-left + logo) ----------

GENESIS_LOGO = Path(__file__).resolve().parent / "assets" / "genesis-logo.png"

# Anchored, behind-text logo at the right edge of the footer. Geometry matches
# the Genesis originals: 0.85" square, ~5.83" from the left margin.
_LOGO_ANCHOR = (
    '<w:r><w:rPr><w:noProof/></w:rPr><w:drawing>'
    '<wp:anchor distT="0" distB="0" distL="114300" distR="114300"'
    ' simplePos="0" relativeHeight="251659264" behindDoc="1" locked="0"'
    ' layoutInCell="1" allowOverlap="1">'
    '<wp:simplePos x="0" y="0"/>'
    '<wp:positionH relativeFrom="margin"><wp:posOffset>5334000</wp:posOffset>'
    '</wp:positionH>'
    '<wp:positionV relativeFrom="paragraph"><wp:posOffset>5715</wp:posOffset>'
    '</wp:positionV>'
    '<wp:extent cx="777240" cy="777240"/>'
    '<wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/>'
    '<wp:docPr id="1" name="Picture 1"/>'
    '<wp:cNvGraphicFramePr>'
    '<a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr>'
    '<a:graphic><a:graphicData'
    ' uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
    '<pic:pic><pic:nvPicPr>'
    '<pic:cNvPr id="0" name="genesis-logo.png"/><pic:cNvPicPr/>'
    '</pic:nvPicPr>'
    '<pic:blipFill><a:blip r:embed="%s"/>'
    '<a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
    '<pic:spPr><a:xfrm><a:off x="0" y="0"/>'
    '<a:ext cx="777240" cy="777240"/></a:xfrm>'
    '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
    '</pic:pic></a:graphicData></a:graphic></wp:anchor></w:drawing></w:r>'
)


def _field(instr, shown):
    """A Word field code run group, e.g. PAGE or NUMPAGES."""
    return (
        '<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
        '<w:r><w:instrText>%s</w:instrText></w:r>'
        '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
        '<w:r><w:rPr><w:noProof/><w:sz w:val="18"/></w:rPr><w:t>%s</w:t></w:r>'
        '<w:r><w:fldChar w:fldCharType="end"/></w:r>' % (instr, shown)
    )


def genesis_footer(section, logo=True):
    """Rebuild a section's footer: "Page X of Y" bottom-LEFT, logo bottom-right.

    Replaces the footer's entire content, so it is safe to call on a document
    whose footer already holds a page number, a logo, or both. Exactly one
    page-number construct survives. The header is not touched.

    Sets footer_distance to 1" — see FOOTER_DISTANCE below. Do not remove it;
    Joshua was correcting this by hand on every generated Genesis document.
    """
    footer = section.footer
    footer.is_linked_to_previous = False

    # The anchored logo is 0.85" square. At Word's default 0.5" footer distance
    # it crowds the page edge and the page number, which is why every generated
    # document needed a manual fix. 1" is the value carried by all three signed
    # exemplars, the RM-Metro-Vancouver reference included.
    section.footer_distance = FOOTER_DISTANCE

    rid = None
    if logo and GENESIS_LOGO.exists():
        rid, _ = footer.part.get_or_add_image(str(GENESIS_LOGO))

    txt = '<w:r><w:rPr><w:sz w:val="18"/></w:rPr><w:t xml:space="preserve">'
    xml = (
        '<w:p %s>'
        '<w:pPr><w:pStyle w:val="Footer"/><w:jc w:val="left"/></w:pPr>'
        '%s'
        '%sPage </w:t></w:r>'
        '%s'
        '%s of </w:t></w:r>'
        '%s'
        '</w:p>'
    ) % (
        nsdecls("w", "wp", "a", "pic", "r"),
        (_LOGO_ANCHOR % rid) if rid else "",
        txt, _field("PAGE", "1"),
        txt, _field("NUMPAGES", "1"),
    )

    new_p = parse_xml(xml)
    ftr = footer._element
    for child in list(ftr):
        ftr.remove(child)
    ftr.append(new_p)

    # First-page and even-page footers inherit, so no second page number can
    # render from a stray part.
    section.different_first_page_header_footer = False
    for part in (section.first_page_footer, section.even_page_footer):
        part.is_linked_to_previous = True

    return new_p


def force_field_update(doc):
    """Ask Word to recalculate fields on open, so "Page X of Y" is never stale."""
    settings = doc.settings.element
    tag = qn("w:updateFields")
    existing = settings.find(tag)
    if existing is None:
        existing = OxmlElement("w:updateFields")
        settings.append(existing)
    existing.set(qn("w:val"), "true")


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
