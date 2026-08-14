"""
Build the Estimator (Alberta - Remote) LinkedIn posting draft as a single Word
doc for Trent to review, edit, and fill in the highlighted placeholders.

Two logical sections in one doc:
  1. LinkedIn Posting Fields - the form metadata (title, workplace, location,
     seniority, skills, screening questions, comp range, application route).
     Yellow-highlighted cells mark placeholders Trent must fill in.
  2. Job Description Copy - the shortened JD text (About the Company, Core
     Values, About the Role, Responsibilities, Requirements, Preferred),
     mirroring the density of the legacy Genesis Estimator PDF.

Output:
  [Genesis]/07 - Deliverables/Drafts/Estimator-Alberta-Remote-LinkedIn-v1.docx
"""

from pathlib import Path
import sys

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))
from _paths import assert_no_legacy_segment, ACTIVE_CLIENTS  # type: ignore

OUT_DIR = ACTIVE_CLIENTS / "Genesis Systems" / "07 - Deliverables" / "Drafts"

EM = "—"
EN = "–"


# ---------------------------------------------------------------------------
# Formatting helpers
# ---------------------------------------------------------------------------

def set_cell_shading(cell, hex_fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_fill)
    tc_pr.append(shd)


def set_cell_borders(cell, color="BFBFBF", sz="4"):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_borders = OxmlElement("w:tcBorders")
    for side in ("top", "left", "bottom", "right"):
        b = OxmlElement(f"w:{side}")
        b.set(qn("w:val"), "single")
        b.set(qn("w:sz"), sz)
        b.set(qn("w:color"), color)
        tc_borders.append(b)
    tc_pr.append(tc_borders)


def highlight_run(run, color="yellow"):
    """Apply Word text highlight (Trent's action markers)."""
    rPr = run._r.get_or_add_rPr()
    hl = OxmlElement("w:highlight")
    hl.set(qn("w:val"), color)
    rPr.append(hl)


def title(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(18)


def subtitle(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.italic = True
    r.font.name = "Calibri"
    r.font.size = Pt(11)
    r.font.color.rgb = RGBColor(0x59, 0x59, 0x59)


def note_banner(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(10)
    r = p.add_run(text)
    r.italic = True
    r.font.name = "Calibri"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(0x59, 0x59, 0x59)


def section(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text.upper())
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(12)


def subsection(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(11)


def body(doc, text, justify=True):
    p = doc.add_paragraph()
    if justify:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    _add_runs(p, text)


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    _add_runs(p, text)


def _add_runs(paragraph, text):
    """Split on ** for bold; wrap {{...}} in yellow highlight (Trent placeholders)."""
    # First pass: bold via **
    segments = []
    for chunk in text.split("**"):
        segments.append(chunk)

    bold_flag = False
    for chunk in segments:
        if not chunk:
            bold_flag = not bold_flag
            continue
        # Second pass: split on {{ }} for placeholder highlight
        parts = _split_placeholders(chunk)
        for piece_text, is_placeholder in parts:
            r = paragraph.add_run(piece_text)
            r.font.name = "Calibri"
            r.font.size = Pt(10.5)
            r.bold = bold_flag
            if is_placeholder:
                highlight_run(r, "yellow")
                r.bold = True
        bold_flag = not bold_flag


def _split_placeholders(text):
    """Yield (segment, is_placeholder) tuples from text containing {{...}}."""
    out = []
    i = 0
    while i < len(text):
        start = text.find("{{", i)
        if start == -1:
            out.append((text[i:], False))
            break
        end = text.find("}}", start + 2)
        if end == -1:
            out.append((text[i:], False))
            break
        if start > i:
            out.append((text[i:start], False))
        out.append((text[start + 2:end], True))
        i = end + 2
    return out


def make_field_table(doc, rows):
    """Two-column table: Field | Value. Placeholders in {{...}} render highlighted."""
    table = doc.add_table(rows=1 + len(rows), cols=2)
    table.autofit = False
    widths = [1.9, 4.6]
    for i, w in enumerate(widths):
        for cell in table.columns[i].cells:
            cell.width = Inches(w)

    hdr = table.rows[0]
    for i, h in enumerate(("Field", "Value")):
        cell = hdr.cells[i]
        cell.text = ""
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Calibri"
        r.font.size = Pt(10)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_shading(cell, "1F2937")
        set_cell_borders(cell, color="1F2937", sz="6")
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

    for ri, (field, value) in enumerate(rows):
        zebra = (ri % 2 == 1)
        # Field cell
        fcell = table.rows[1 + ri].cells[0]
        fcell.text = ""
        fp = fcell.paragraphs[0]
        fr = fp.add_run(field)
        fr.bold = True
        fr.font.name = "Calibri"
        fr.font.size = Pt(10)
        if zebra:
            set_cell_shading(fcell, "F4F1EA")
        set_cell_borders(fcell, color="D9D2C4", sz="4")
        fcell.vertical_alignment = WD_ALIGN_VERTICAL.TOP

        # Value cell
        vcell = table.rows[1 + ri].cells[1]
        vcell.text = ""
        vp = vcell.paragraphs[0]
        _add_runs(vp, value)
        for run in vp.runs:
            if run.font.size is None:
                run.font.size = Pt(10)
        if zebra:
            set_cell_shading(vcell, "F4F1EA")
        set_cell_borders(vcell, color="D9D2C4", sz="4")
        vcell.vertical_alignment = WD_ALIGN_VERTICAL.TOP


def page_footer(sec):
    footer_p = sec.footer.paragraphs[0]
    footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = footer_p.add_run("Page ")
    fr.font.size = Pt(9)
    fld_begin = OxmlElement("w:fldChar"); fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.text = "PAGE"
    fld_end = OxmlElement("w:fldChar"); fld_end.set(qn("w:fldCharType"), "end")
    fr2 = footer_p.add_run()
    fr2._r.append(fld_begin); fr2._r.append(instr); fr2._r.append(fld_end)
    footer_p.add_run(" of ").font.size = Pt(9)
    fld_begin2 = OxmlElement("w:fldChar"); fld_begin2.set(qn("w:fldCharType"), "begin")
    instr2 = OxmlElement("w:instrText"); instr2.text = "NUMPAGES"
    fld_end2 = OxmlElement("w:fldChar"); fld_end2.set(qn("w:fldCharType"), "end")
    fr3 = footer_p.add_run()
    fr3._r.append(fld_begin2); fr3._r.append(instr2); fr3._r.append(fld_end2)


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------

def build():
    doc = Document()

    sec = doc.sections[0]
    sec.page_width = Inches(8.5)
    sec.page_height = Inches(11.0)
    sec.top_margin = Inches(1.0)
    sec.bottom_margin = Inches(0.8)
    sec.left_margin = Inches(0.9)
    sec.right_margin = Inches(0.9)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)

    page_footer(sec)

    # === HEADLINE ===
    title(doc, "ESTIMATOR " + EM + " ALBERTA (REMOTE)")
    subtitle(doc, "Genesis Building Controls  |  LinkedIn Job Posting  |  Draft v1")
    note_banner(doc,
        "Yellow-highlighted values are placeholders for Trent to fill in before posting.")

    # === SECTION 1: LINKEDIN POSTING FIELDS ===
    section(doc, "LinkedIn Posting Fields")
    body(doc,
         "The values below map to the fields in LinkedIn's job posting form. "
         "Copy each into the matching field when creating the post. LinkedIn may "
         "require you to pick from a dropdown for some fields " + EM + " where noted, "
         "the closest option is called out.")

    field_rows = [
        ("Job title", "Estimator " + EM + " Alberta (Remote)"),
        ("Workplace type", "Remote"),
        ("Primary location", "Calgary, Alberta, Canada"),
        ("Job type", "Full-time"),
        ("Seniority level", "Mid-Senior level"),
        ("Job function",
         "Estimator "
         "(LinkedIn dropdown limits to their taxonomy " + EM + " closest options: "
         "**Engineering** or **Project Management**. Pick whichever fits Trent's preference.)"),
        ("Industry", "Construction"),
        ("Compensation range", "{{TRENT TO FILL IN " + EM + " comp range or leave blank}}"),
        ("Applications sent to",
         "{{TRENT TO FILL IN " + EM + " direct email or Genesis ATS link}}"),
    ]
    make_field_table(doc, field_rows)

    subsection(doc, "Skills (up to 10 " + EM + " LinkedIn typeahead should match all)")
    bullet(doc, "Construction Estimating")
    bullet(doc, "Cost Estimation")
    bullet(doc, "Bluebeam Revu")
    bullet(doc, "Procore")
    bullet(doc, "Sage Estimating")
    bullet(doc, "Building Automation")
    bullet(doc, "HVAC Controls")
    bullet(doc, "Bid Preparation")
    bullet(doc, "Subcontractor Management")
    bullet(doc, "Blueprint Reading")

    subsection(doc, "Screening Questions")
    body(doc,
         "LinkedIn provides templated screening questions plus one custom question slot. "
         "The set below filters for the real qualifiers on this seat:")
    bullet(doc, "**Years of estimating experience** " + EM + " minimum **3** (auto-filter).")
    bullet(doc, "**Located in Alberta?** " + EM + " Y/N.")
    bullet(doc, "**Canadian work authorization?** " + EM + " Y/N.")
    bullet(doc, "**Valid Canadian driver's license?** " + EM + " Y/N.")
    bullet(doc, "**Experience with Procore, Bluebeam, or Sage Estimating?** " + EM + " Y/N.")
    bullet(doc, "**Custom question:** " + EM + " " +
                "“Have you estimated in building controls, BMS, mechanical, or "
                "electrical contracting?” " + EM + " Y/N. This is the real qualifier.")

    # === SECTION 2: JOB DESCRIPTION COPY ===
    section(doc, "Job Description Copy")
    body(doc,
         "The text below is the JD to paste into LinkedIn's Job Description box. "
         "Kept to the density of Genesis's legacy Estimator posting " + EM + " tight, "
         "candidate-facing, no internal cadence or authority matrix content.")

    subsection(doc, "About the Company")
    body(doc,
         "Genesis Building Controls was founded in 2013 inside a large electrical "
         "contracting firm and has operated as an independent entity since 2017. With "
         "over 20 years of trade experience, Genesis has grown into one of British "
         "Columbia's leading controls and building integration companies. With expansion "
         "active in Metro Vancouver and now Alberta, Genesis serves hi-rise, commercial, "
         "institutional, residential, industrial, and healthcare clients. Long "
         "relationships with mechanical contractors, consulting engineers, and building "
         "owners across BC have been the foundation of the firm's growth.")

    subsection(doc, "Core Values")
    body(doc,
         "Outstanding customer service through professional excellence, guaranteed "
         "workmanship, innovative technology, competitive pricing, and efficient "
         "scheduling " + EM + " held to the highest standards of safety and environmental "
         "protection. Integrity, dedication, and ethical practice with clients, "
         "suppliers, and staff.")

    subsection(doc, "About the Role")
    body(doc,
         "The Estimator turns Genesis's opportunity flow into priced bids. Working "
         "under the Lead Estimator, this seat carries the day-to-day craft of "
         "estimating " + EM + " quantity takeoffs, pricing buildups, subcontractor "
         "coordination, and bid-package preparation " + EM + " across Genesis's project "
         "pipeline. It anchors Genesis's estimating presence in Alberta as the regional "
         "launch establishes operations. The role is remote in Alberta with quarterly "
         "travel to Kelowna headquarters, structured under a 90-day launch onboarding "
         "that builds toward independent regional bid preparation with Lead Estimator "
         "co-sign.")

    subsection(doc, "Responsibilities")
    bullet(doc, "Prepare detailed bid packages on assigned pursuits, following Genesis's pricing methodology, templates, and standards.")
    bullet(doc, "Conduct quantity takeoffs from project drawings, specifications, and consulting engineer documentation.")
    bullet(doc, "Build labour, material, equipment, and subcontractor cost buildups using Genesis's pricing libraries.")
    bullet(doc, "Read drawings and specs in depth; identify scope assumptions, exclusions, and ambiguities before they become commitment risk.")
    bullet(doc, "Issue requests for quote to approved subcontractors and suppliers; evaluate returned bids and recommend selections.")
    bullet(doc, "Field bid clarification questions from clients, general contractors, and consulting engineers on assigned pursuits.")
    bullet(doc, "Attend pre-bid meetings and site walkthroughs as Genesis's technical and pricing voice.")
    bullet(doc, "Present completed bid packages to the Lead Estimator for review and final pricing commitment.")
    bullet(doc, "Participate in post-close margin review to turn variance into methodology insight.")
    bullet(doc, "Support bid-to-kickoff handoff with the regional Project Manager on awarded projects.")

    subsection(doc, "Requirements")
    bullet(doc, "Minimum 3 years of estimating experience in building controls, BMS, mechanical, electrical, or an adjacent construction trade.")
    bullet(doc, "Working knowledge of construction methods, materials, and labour costs in the Alberta market.")
    bullet(doc, "Proficiency reading and interpreting construction blueprints, specifications, and consulting engineer drawings.")
    bullet(doc, "Strong analytical and mathematical skills with rigorous attention to detail.")
    bullet(doc, "Proficiency with estimating software (Procore, Bluebeam, Sage Estimating, or equivalent).")
    bullet(doc, "Clear written and verbal communication; ability to translate between field, engineering, and client audiences.")
    bullet(doc, "Negotiation skills and sound judgment on subcontractor bid evaluation.")
    bullet(doc, "Ability to work independently in a remote setting while maintaining communication discipline with head office.")
    bullet(doc, "Dedicated home office with reliable high-speed internet; based in Greater Calgary or Greater Edmonton preferred.")
    bullet(doc, "Valid Canadian driver's license and access to reliable transportation.")

    subsection(doc, "Preferred")
    bullet(doc, "Post-secondary education in construction management, engineering, or related field.")
    bullet(doc, "Prior controls-trade or BMS estimating experience.")
    bullet(doc, "Established network of mechanical contractors, consulting engineers, and building owners in Alberta.")

    # === SIGN-OFF NOTE ===
    section(doc, "Before Posting " + EM + " Trent Checklist")
    bullet(doc, "Fill in **{{Compensation range}}** or leave blank (LinkedIn de-ranks blank posts " + EM + " recommend a range).")
    bullet(doc, "Fill in **{{Applications sent to}}** " + EM + " direct email or Genesis ATS.")
    bullet(doc, "Pick job function dropdown (Engineering or Project Management).")
    bullet(doc, "Review JD copy for any last-minute edits before posting.")
    bullet(doc, "Confirm skills tags (up to 10) match LinkedIn's typeahead options.")

    # === SAVE ===
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUT_DIR / "Estimator-Alberta-Remote-LinkedIn-v1.docx"
    assert_no_legacy_segment(out_path)
    doc.save(out_path)
    return out_path


if __name__ == "__main__":
    p = build()
    print(f"Wrote: {p}")
