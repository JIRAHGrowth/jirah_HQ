"""In-place consistency pass over the Genesis Job Description pack.

Operates on the .docx files already sitting in
`07 - Deliverables/Final/Job Descriptions/` -- it does NOT create new
versions. Every edit is one of:

  * typography      -- en-dash for em-dash, curly doubles, straight
                       apostrophes, dash spacing, Genesis's possessive
  * page setup      -- canonical Genesis margins, page-number footer,
                       uniform "Approved October 2026" header
  * boilerplate     -- identical ABOUT GENESIS BUILDING CONTROLS and
                       CORE VALUES blocks, uniform subtitle separator
  * compensation    -- one bullet order, $60 / month phone, RRSP line,
                       October-only review cadence, variable pay only on
                       the Service & Warranty Lead
  * cadence         -- leadership tier aligned; direct reports mirror
                       their leader's cadence; Project Manager section added
  * naming          -- Service & Warranty Coordinator -> Lead, etc.

Run:  python scripts/normalize_genesis_jds.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))
from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    FONT, BODY_PT, MUTED, add_runs, genesis_footer, force_field_update,
    make_table,
)
import genesis_jd_tables as T  # type: ignore

JD_DIR = (
    ACTIVE_CLIENTS / "Genesis Systems" / "07 - Deliverables" / "Final"
    / "Job Descriptions"
)

EN = "–"
LDQ = "“"
RDQ = "”"
# Header approval month: the four Owner-reporting leadership seats were
# approved in September; every seat below them in October.
LEADERSHIP_FILES = (
    "Regional-Manager-Metro-Vancouver.docx",
    "Regional-Manager-Okanagan.docx",
    "Lead Estimator.docx",
    "Office-Manager.docx",
)
APPROVED_LEADERSHIP = "Approved September 2026"
APPROVED_DEFAULT = "Approved October 2026"

# ---------------------------------------------------------------- canonical copy

ABOUT_GENESIS = (
    "Founded in 2013 inside a large electrical contracting firm and operating "
    "as an independent entity since 2017, Genesis Building Controls Ltd. is one "
    "of British Columbia's fastest-growing controls and building integration "
    "companies. With expansion now active in Metro Vancouver and Washington "
    "State, and Alberta in preparation, Genesis serves hi-rise, commercial, "
    "institutional, residential, industrial, and healthcare clients. The firm's "
    "growth has been built on long relationships with general contractors, "
    "consulting engineers, and building owners across BC."
)

CORE_VALUES = (
    "Outstanding customer service through professional excellence, guaranteed "
    "workmanship, innovative technology, competitive pricing, and efficient "
    "scheduling " + EN + " held to the highest standards of safety and "
    "environmental protection. Integrity, dedication, and ethical practice "
    "with clients, suppliers, and staff."
)

SUBTITLES = {
    "Controls-Electrician-Apprentice.docx":
        "Genesis Building Controls Ltd.  |  Field Trade Track",
    "Controls-Electrician-Journeyperson.docx":
        "Genesis Building Controls Ltd.  |  Field Trade Track",
    "Controls-Technologist.docx":
        "Genesis Building Controls Ltd.  |  Engineering & Programming Function"
        "  |  Technical Track",
    "Estimator-Alberta-Remote-LinkedIn.docx":
        "Genesis Building Controls Ltd.  |  LinkedIn Job Posting",
    "IT-Lead.docx":
        "Genesis Building Controls Ltd.  |  Systems & Infrastructure"
        "  |  Cross-Regional",
    "Lead Estimator.docx":
        "Genesis Building Controls Ltd.  |  Senior Operational Leadership Track",
    "Lead-Foreperson.docx":
        "Genesis Building Controls Ltd.  |  Field Leadership Track",
    "Office-Manager.docx":
        "Genesis Building Controls Ltd.  |  Senior Back-Office Leadership"
        "  |  Kelowna Headquarters",
    "Project-Manager.docx":
        "Genesis Building Controls Ltd.  |  Operational Leadership Track",
    "Regional-Manager-Metro-Vancouver.docx":
        "Genesis Building Controls Ltd.  |  Senior Operational Leadership Track",
    "Regional-Manager-Okanagan.docx":
        "Genesis Building Controls Ltd.  |  Senior Operational Leadership Track",
    "Senior-Controls-Technologist.docx":
        "Genesis Building Controls Ltd.  |  Programming & Integration Primary"
        "  |  Cross-Regional Technical Track",
    "Service-Technician.docx":
        "Genesis Building Controls Ltd.  |  Service Delivery Track",
    "Service-Warranty-Lead.docx":
        "Genesis Building Controls Ltd.  |  Service Revenue Track",
    "Technical-Engineering-Lead.docx":
        "Genesis Building Controls Ltd.  |  Function Lead",
}

# Shared compensation lines -------------------------------------------------

PHONE = "**Phone:** $60 / month."
BENEFITS = ("**Benefits:** group benefits package per Genesis policy, "
            "including the Genesis group RRSP plan. The RRSP plan is Genesis's "
            "long-term incentive plan (LTIP); it is active, and this role is "
            "eligible.")
REVIEW = "**Review cadence:** annual review in October."
PD = ("**Professional development:** an individual development plan is built "
      "in conjunction with the Owner, based on individual, regional, and "
      "organizational needs.")
def pd(tail=""):
    return PD + ((" " + tail) if tail else "")

MILEAGE = ("**Vehicle:** paid mileage at the Genesis rate where a personal "
           "vehicle is used for travel between sites and offices during the "
           "working day. This seat does not carry a company vehicle.")


def truck(tail: str = "") -> str:
    base = ("**Vehicle:** company vehicle provided, including fuel, "
            "maintenance, and insurance.")
    return base + ((" " + tail) if tail else "")


# Per-file COMPENSATION FRAMEWORK bullet lists (in order).
# Order is fixed: Structure -> [Variable] -> Vehicle -> Phone -> Tools ->
# Benefits (incl. RRSP / LTIP) -> Professional development -> Review cadence.
COMP = {
    "Controls-Electrician-Apprentice.docx": [
        "**Structure:** hourly wage per the apprenticeship wage schedule, "
        "advancing on completion of each apprenticeship level and the "
        "associated signed trade hours. Overtime in accordance with Genesis "
        "policy and BC employment standards.",
        MILEAGE, PHONE,
        "**Tools:** responsible for your own tools as per the Genesis tool "
        "list. Specialty and site-specific tooling is provided by Genesis.",
        "**Technical training:** discussed and planned in advance rather than "
        "arranged term by term, to coordinate the Record of Employment for EI "
        "while at school.",
        BENEFITS,
        pd("For this seat that typically covers safety credentials (WHMIS, "
           "Fall Protection, First Aid) and manufacturer training as the "
           "apprenticeship progresses."),
        REVIEW,
    ],
    "Controls-Electrician-Journeyperson.docx": [
        "**Structure:** hourly wage at the journeyperson rate per Genesis's "
        "wage schedule, plus overtime in accordance with Genesis policy and "
        "BC employment standards.",
        MILEAGE, PHONE,
        "**Tools:** tool allowance per Genesis policy. Specialty test "
        "equipment and site-specific tooling is provided by Genesis.",
        BENEFITS,
        pd("For this seat that typically covers controls-trade and "
           "manufacturer training (BACnet, controller families, Niagara "
           "fundamentals) and safety credentials (OFA, Fall Protection, "
           "Confined Space)."),
        REVIEW,
    ],
    "Controls-Technologist.docx": [
        "**Structure:** base salary plus on-call, as per Genesis policy and "
        "agreements. On-call availability is a requirement of this seat; the "
        "rotation is scheduled by the Senior Controls Technologist with the "
        "Regional Manager.",
        MILEAGE, PHONE, BENEFITS,
        pd("For this seat that typically covers certifications (Tridium / "
           "Niagara, BACnet, integration platforms) and conference "
           "attendance."),
        REVIEW,
    ],
    "IT-Lead.docx": [
        "**Held as an addendum:** a named compensation adjustment is set out "
        "in the Role Scope Addendum, alongside the protected time allocation. "
        "Base compensation for the substantive seat is unchanged. Added scope "
        "without a named adjustment is not a Genesis practice.",
        "**Held as a standalone seat:** base salary.",
        MILEAGE, PHONE, BENEFITS,
        pd("For this seat that typically covers Microsoft, CompTIA, or "
           "equivalent certification and security-specific training. Genesis "
           "covers certification and renewal for credentials the firm relies "
           "on."),
        "**Review cadence:** annual review in October. Where the scope is "
        "held as an addendum, IT performance forms a named section of the "
        "incumbent's review rather than an informal mention.",
    ],
    "Lead Estimator.docx": [
        "**Structure:** base salary.",
        MILEAGE, PHONE, BENEFITS, PD, REVIEW,
    ],
    "Lead-Foreperson.docx": [
        "**Structure:** hourly wage at the foreperson rate, plus overtime in "
        "accordance with Genesis policy and BC employment standards.",
        truck("The seat directs a crew and carries material-handling and "
              "site-to-site movement across the assigned region."),
        PHONE,
        "**Tools:** tool allowance per Genesis policy. Specialty and "
        "site-specific tooling is provided by Genesis.",
        BENEFITS,
        pd("For this seat that typically covers safety credentials (OFA, "
           "Fall Protection, Confined Space), leadership and crew-supervision "
           "training, and controls-trade or manufacturer training relevant to "
           "the work."),
        REVIEW,
    ],
    "Office-Manager.docx": [
        "**Structure:** base salary.",
        MILEAGE, PHONE, BENEFITS, PD, REVIEW,
    ],
    "Project-Manager.docx": [
        "**Structure:** hourly wage, plus overtime in accordance with Genesis "
        "policy and BC employment standards.",
        MILEAGE, PHONE, BENEFITS,
        pd("For this seat that typically covers project-management training, "
           "estimating and change-order pricing, and construction-safety "
           "credentials. Where the incumbent takes on the optional Project "
           "Manager + Safety Officer scope, the associated certification "
           "(OFA, CSO) is covered by Genesis."),
        REVIEW,
    ],
    "Regional-Manager-Metro-Vancouver.docx": [
        "**Structure:** base salary.",
        truck(), PHONE, BENEFITS, PD, REVIEW,
    ],
    "Regional-Manager-Okanagan.docx": [
        "**Structure:** base salary. Structure parallel to the Regional "
        "Manager " + EN + " Metro Vancouver role (peer parity at the "
        "structural level; numerical alignment calibrated by regional "
        "economics and tenure).",
        truck(), PHONE, BENEFITS, PD, REVIEW,
    ],
    "Senior-Controls-Technologist.docx": [
        "**Structure:** base salary plus on-call, as per Genesis policy and "
        "agreements. Structure consistent with senior technical roles at "
        "Genesis; numerical alignment calibrated by function and tenure.",
        MILEAGE, PHONE, BENEFITS,
        pd("For this seat that typically covers certifications (Tridium / "
           "Niagara, BACnet, integration platforms) and conference "
           "attendance."),
        REVIEW,
    ],
    "Service-Technician.docx": [
        "**Structure:** hourly wage, plus overtime in accordance with Genesis "
        "policy and BC employment standards.",
        truck("The seat is field-based across the region and carries parts "
              "stock and test equipment."),
        PHONE,
        "**After-hours and call-out:** emergency call-out compensated per "
        "Genesis policy, separate from base wage.",
        BENEFITS,
        pd("For this seat that typically covers manufacturer and platform "
           "certifications (Tridium / Niagara, BACnet, controller families) "
           "and safety credentials (OFA, Fall Protection, Confined Space)."),
        REVIEW,
    ],
    "Service-Warranty-Lead.docx": [
        "**Structure:** base salary plus performance variable.",
        "**Design collaboration:** the variable-comp design is a joint "
        "conversation, not a top-down assignment. Retroactive adjustment to "
        "the October 1 start date remains an option once the plan is "
        "finalized.",
        MILEAGE, PHONE, BENEFITS, PD, REVIEW,
    ],
    "Technical-Engineering-Lead.docx": [
        "**Structure:** base salary plus on-call, as per Genesis policy and "
        "agreements. Structure consistent with Genesis function-lead seats; "
        "numerical alignment confirmed at appointment. On appointment from an "
        "internal seat, compensation is set against the function-lead "
        "structure rather than adjusted from the prior seat " + EN + " the "
        "seat is priced for the accountability it carries, not for the step "
        "up from where the incumbent came.",
        MILEAGE, PHONE, BENEFITS,
        pd("For this seat that typically covers certifications (Tridium / "
           "Niagara, BACnet, integration platforms), vendor and platform "
           "training, and conference attendance."),
        REVIEW,
    ],
}

QUARTERLY_LEADERSHIP = (
    "**Quarterly leadership review** " + EN + " full senior operational "
    "leadership team (both Regional Managers, Lead Estimator, Office Manager, "
    "Owner) at Kelowna headquarters."
)

# Project Manager cadence section (the only JD that had none).
PM_CADENCE = [
    "**Weekly 1:1 with the Regional Manager** " + EN + " 45 minutes, "
    "recurring, agenda-driven. Pod health, project status, hours against "
    "estimate, blockers, crew and capacity.",
    "**Weekly 1:1 with the Lead Foreperson** " + EN + " 30 minutes, "
    "recurring. Schedule, site execution, safety, crew, what is coming.",
    "**Friday 11:00 AM pod schedule lock** " + EN + " next week's plan agreed "
    "and visible before the weekend, every week.",
    "**Monthly project review** " + EN + " Project Manager presents pod "
    "performance to the Regional Manager: hours efficiency against estimate, "
    "submittal-package completeness, post-IFC pricing turnaround, and "
    "schedule performance.",
    "**Quarterly development conversation with the Regional Manager** " + EN +
    " career, capacity, and the portfolio conversation. Separate from any "
    "project conversation.",
    "**Standing first question:** " + LDQ + "How can I support you in this "
    "role? What do you need from me?" + RDQ + " The Regional Manager asks it "
    "of the Project Manager; the Project Manager asks it of each direct "
    "report. Genesis cultural primitive.",
]

PM_CADENCE_LEAD = (
    "The Project Manager is supported by a defined cadence. Blockers, "
    "capacity conversations, and development conversations have a scheduled "
    "home rather than an ad-hoc scramble."
)


# ---------------------------------------------------------------- primitives

def iter_paragraphs(doc):
    """Body paragraphs plus every paragraph inside every table cell."""
    for p in doc.paragraphs:
        yield p
    for t in doc.tables:
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    yield p


def replace_across_runs(p, old, new):
    """Replace `old` with `new` even when it straddles run boundaries.

    Searching resumes AFTER the inserted text, so a replacement that contains
    the search string (e.g. "x" -> "x and y") substitutes once per occurrence
    instead of growing without bound.
    """
    hits = 0
    scan = 0
    for _ in range(200):
        runs = p.runs
        if not runs:
            return hits
        text = "".join(r.text for r in runs)
        i = text.find(old, scan)
        if i < 0:
            return hits
        end = i + len(old)
        scan = i + len(new)
        pos = 0
        first = True
        for r in runs:
            s, e = pos, pos + len(r.text)
            pos = e
            if s >= end or e <= i:
                continue
            if first:
                r.text = (r.text[: i - s] + new
                          + (r.text[end - s:] if e > end else ""))
                first = False
            else:
                r.text = r.text[end - s:] if e > end else ""
        hits += 1
    return hits


def set_para_text(p, text, size=BODY_PT):
    """Replace a paragraph's content, honouring **bold** markers."""
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    add_runs(p, text, size=size)


def insert_para_after(p, text, style=None, size=BODY_PT):
    new_p = OxmlElement("w:p")
    p._p.addnext(new_p)
    np = Paragraph(new_p, p._parent)
    if style:
        np.style = style
    add_runs(np, text, size=size)
    return np


def delete_para(p):
    p._p.getparent().remove(p._p)


def find_heading(doc, text):
    want = text.upper()
    for p in doc.paragraphs:
        if p.text.strip().upper() == want:
            return p
    return None


def section_body(doc, heading_text):
    """Paragraphs between `heading_text` and the next 12pt-bold heading."""
    paras = doc.paragraphs
    start = None
    for i, p in enumerate(paras):
        if p.text.strip().upper() == heading_text.upper():
            start = i
            break
    if start is None:
        return None, []
    out = []
    for p in paras[start + 1:]:
        runs = [r for r in p.runs if r.text.strip()]
        if runs and all(r.font.size == Pt(12) and r.bold for r in runs):
            break
        out.append(p)
    return paras[start], out


# ---------------------------------------------------------------- passes

def pass_page_setup(doc, name):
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

    # Header: right-aligned "Approved October 2026", no stray tabs.
    hp = sec.header.paragraphs[0]
    for r in list(hp.runs):
        r._r.getparent().remove(r._r)
    for extra in list(sec.header.paragraphs[1:]):
        extra._p.getparent().remove(extra._p)
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    stamp = (APPROVED_LEADERSHIP if name in LEADERSHIP_FILES
             else APPROVED_DEFAULT)
    hr = hp.add_run(stamp)
    hr.font.name = FONT
    hr.font.size = Pt(9)
    hr.font.color.rgb = MUTED

    # Footer: "Page X of Y" bottom-left plus the Genesis logo bottom-right.
    # genesis_footer() replaces the footer wholesale, so a document that
    # already carries a page number, a logo, or both ends up with exactly one
    # of each. The header above is left untouched.
    genesis_footer(sec)


def pass_typography(doc):
    for p in iter_paragraphs(doc):
        for r in p.runs:
            t = r.text
            if not t:
                continue
            t = t.replace("—", EN)       # em-dash -> en-dash
            t = t.replace("’", "'")      # curly -> straight apostrophe
            t = t.replace("Genesis' ", "Genesis's ")
            if t != r.text:
                r.text = t

        # dash spacing: "word-" / "-word" -> " - " (numeric ranges untouched)
        txt = "".join(r.text for r in p.runs)
        for m in set(re.findall(r"[A-Za-z0-9\)" + RDQ + r"]" + EN + r"(?=\s)",
                                txt)):
            replace_across_runs(p, m, m[0] + " " + EN)
        txt = "".join(r.text for r in p.runs)
        for m in set(re.findall(r"\s" + EN + r"[A-Za-z\(" + LDQ + r"]", txt)):
            replace_across_runs(p, m, m[0] + EN + " " + m[-1])

        # curly double quotes -- one toggle for the whole paragraph, so a
        # quoted phrase split across runs still opens and closes correctly.
        if '"' in "".join(r.text for r in p.runs):
            opening = True
            for r in p.runs:
                if '"' not in r.text:
                    continue
                out = []
                for ch in r.text:
                    if ch == '"':
                        out.append(LDQ if opening else RDQ)
                        opening = not opening
                    else:
                        out.append(ch)
                r.text = "".join(out)


def pass_naming(doc):
    swaps = [
        ("Service & Warranty Coordinator's", "Service & Warranty Lead's"),
        ("Service & Warranty Coordinator", "Service & Warranty Lead"),
        ("Coordinator's pricing authority", "Lead's pricing authority"),
        ("S+W Lead", "Service & Warranty Lead"),
        ("BEHAVIORAL COMPETENCIES", "BEHAVIOURAL COMPETENCIES"),
        ("ABOUT GENESIS CONTROLS", "ABOUT GENESIS BUILDING CONTROLS"),
        ("Genesis Controls is one of", "Genesis Building Controls is one of"),
        ("Owner / General Manager", "Owner"),
        ("Owner / Chief Executive Officer", "Owner"),
        ("ABOUT GENESIS BUILDING CONTROLS",
         "ABOUT GENESIS BUILDING CONTROLS LTD."),
        ("ABOUT GENESIS BUILDING CONTROLS LTD. LTD.",
         "ABOUT GENESIS BUILDING CONTROLS LTD."),
        ("Technical PM (HQ)", "Technical & Engineering Lead"),
        ("Technical PM", "Technical & Engineering Lead"),
        ("(both RMs,", "(both Regional Managers,"),
        ("Senior Engineer + Engineering Technologist",
         "Senior Controls Technologist + Controls Technologists"),
    ]
    for p in iter_paragraphs(doc):
        for old, new in swaps:
            replace_across_runs(p, old, new)


def pass_justify(doc):
    """Body prose justified; headings left; bullets left; title centred."""
    for p in doc.paragraphs:
        if p.style.name != "Normal":
            continue
        runs = [r for r in p.runs if r.text.strip()]
        if not runs:
            continue
        if p.alignment == WD_ALIGN_PARAGRAPH.CENTER:
            continue
        is_heading = all(
            r.bold and r.font.size in (Pt(12), Pt(11)) for r in runs
        )
        p.alignment = None if is_heading else WD_ALIGN_PARAGRAPH.JUSTIFY


def pass_colour(doc):
    """Strip the one-off 1F2937 body text colour (Project Manager)."""
    stray = RGBColor(0x1F, 0x29, 0x37)
    for p in doc.paragraphs:
        for r in p.runs:
            if r.font.color is not None and r.font.color.rgb == stray:
                r.font.color.rgb = None


def pass_subtitle(doc, name):
    want = SUBTITLES.get(name)
    if not want:
        return
    for p in doc.paragraphs[:4]:
        runs = [r for r in p.runs if r.text.strip()]
        if runs and all(r.italic for r in runs):
            for r in list(p.runs):
                r._r.getparent().remove(r._r)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(want)
            r.italic = True
            r.font.name = FONT
            r.font.size = Pt(11)
            r.font.color.rgb = MUTED
            return


def pass_boilerplate(doc):
    h, body = section_body(doc, "ABOUT GENESIS BUILDING CONTROLS LTD.")
    if not h:
        h, body = section_body(doc, "ABOUT GENESIS BUILDING CONTROLS")
    if h and body:
        set_para_text(body[0], ABOUT_GENESIS)
        for extra in body[1:]:
            if extra.text.strip():
                delete_para(extra)
    h, body = section_body(doc, "CORE VALUES")
    if h and body:
        set_para_text(body[0], CORE_VALUES)
        for extra in body[1:]:
            if extra.text.strip():
                delete_para(extra)


def pass_compensation(doc, name):
    bullets = COMP.get(name)
    if not bullets:
        return
    h, body = section_body(doc, "COMPENSATION FRAMEWORK")
    if not h:
        return
    lead_ins = [p for p in body
                if p.style.name == "Normal" and p.text.strip()]
    olds = [p for p in body if p.style.name == "List Bullet"]
    anchor = lead_ins[-1] if lead_ins else h
    for p in olds:
        delete_para(p)
    for text in bullets:
        anchor = insert_para_after(anchor, text, style="List Bullet")


def pass_review_cadence(doc):
    """October only. No April mid-point anywhere."""
    pairs = [
        (", with an informal mid-year touch in April.", "."),
        ("; informal mid-year touch in April.", "."),
        ("annual, April; informal mid-year touch in October.",
         "annual review in October."),
        ("formal annual performance review by April 30 each year",
         "formal annual performance review by October 31 each year"),
        ("every April, against", "every October, against"),
        ("annual, October.", "annual review in October."),
        ("annual, October", "annual review in October"),
    ]
    for p in iter_paragraphs(doc):
        if "April" not in p.text and "annual, October" not in p.text:
            continue
        for old, new in pairs:
            replace_across_runs(p, old, new)


def pass_confirmation_anchor(doc):
    pairs = [
        ("formal review at the end of the second quarter in seat",
         "formal review at the end of Month 6 in seat"),
        ("formal review at the end of October for 6-months in current role, "
         "and 6-months in the new role",
         "formal review at the end of Month 6 in seat"),
        ("formal review at the end of December",
         "formal review at the end of Month 6 in seat"),
        ("formal review at the end of Month 6.",
         "formal review at the end of Month 6 in seat."),
    ]
    for p in iter_paragraphs(doc):
        for old, new in pairs:
            replace_across_runs(p, old, new)


LEADERSHIP = (
    "Regional-Manager-Metro-Vancouver.docx",
    "Regional-Manager-Okanagan.docx",
    "Lead Estimator.docx",
    "Office-Manager.docx",
)


def pass_cadence(doc, name):
    # Uniform heading for the four Owner-reporting leadership seats.
    if name == "Office-Manager.docx":
        h = find_heading(doc, "CADENCE & SUPPORT COMMITMENTS")
        if h:
            set_para_text(h, "OWNER CADENCE & SUPPORT COMMITMENTS", size=12)
            for r in h.runs:
                r.bold = True

    head = "OWNER CADENCE & SUPPORT COMMITMENTS"
    if name in LEADERSHIP:
        h, body = section_body(doc, head)
        for p in body:
            low = p.text.lower()
            if (low.startswith("quarterly leadership review")
                    or low.startswith("leadership review")):
                if name == "Office-Manager.docx":
                    set_para_text(
                        p,
                        QUARTERLY_LEADERSHIP[:-1] + "; the back-office "
                        "section of the review is authored by the Office "
                        "Manager.",
                    )
                else:
                    set_para_text(p, QUARTERLY_LEADERSHIP)
        if name == "Regional-Manager-Metro-Vancouver.docx":
            h, body = section_body(doc, head)
            anchor = None
            for p in body:
                if p.text.lower().startswith("weekly 1:1 with the owner"):
                    anchor = p
                    break
            if anchor is not None and not any(
                    "cross-regional rm sync" in p.text.lower() for p in body):
                insert_para_after(
                    anchor,
                    "**Weekly cross-regional RM sync** " + EN + " Owner + "
                    "Regional Manager " + EN + " Metro Vancouver + Regional "
                    "Manager " + EN + " Okanagan, 30" + EN + "45 minutes, "
                    "recurring.",
                    style="List Bullet",
                )

    # Project Manager had no cadence section at all.
    if name == "Project-Manager.docx":
        if find_heading(doc, "CADENCE & SUPPORT COMMITMENTS"):
            return
        anchor = None
        for p in doc.paragraphs:
            if p.text.strip().upper() == "KEY RESPONSIBILITIES":
                anchor = p
                break
        if anchor is None:
            return
        prev = anchor._p.getprevious()
        target = Paragraph(prev, anchor._parent) if prev is not None else anchor
        h = insert_para_after(target, "CADENCE & SUPPORT COMMITMENTS", size=12)
        for r in h.runs:
            r.bold = True
        h.paragraph_format.space_before = Pt(14)
        h.paragraph_format.space_after = Pt(4)
        cur = insert_para_after(h, PM_CADENCE_LEAD)
        cur.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        for text in PM_CADENCE:
            cur = insert_para_after(cur, text, style="List Bullet")


def pass_late_cadence(doc, name):
    """Runs AFTER typography, so every dash is already an en-dash."""
    # "RM" spelled out in client-facing copy.
    rm_pairs = [
        ("Weekly 1:1 with the RM " + EN + " Metro Vancouver " + EN
         + " 30 minutes",
         "Weekly 1:1 with the Regional Manager " + EN + " Metro Vancouver "
         + EN + " 45 minutes"),
        ("RM " + EN + " Metro Vancouver", "Regional Manager " + EN
         + " Metro Vancouver"),
        ("RM's standing first question", "Regional Manager's standing "
                                         "first question"),
        ("presented to the RM and Owner",
         "presented to the Regional Manager and Owner"),
        ("The RM asks it of", "The Regional Manager asks it of"),
        ("both RMs", "both Regional Managers"),
    ]
    # Uniform closing line on the standing-first-question bullet.
    prim_pairs = [
        # "Genesis cultural primitive." -> "This is a Genesis cultural
        # primitive." would be self-referential, so prepend only where the
        # sentence does not already carry the lead-in.
        (". Genesis cultural primitive.",
         ". This is a Genesis cultural primitive."),
        ("? Genesis cultural primitive.",
         "? This is a Genesis cultural primitive."),
        (RDQ + " Genesis cultural primitive.",
         RDQ + " This is a Genesis cultural primitive."),
    ]
    for p in iter_paragraphs(doc):
        for old, new in rm_pairs:
            replace_across_runs(p, old, new)
        if "standing first question" in p.text.lower():
            for old, new in prim_pairs:
                replace_across_runs(p, old, new)
            if ("cultural primitive" not in p.text
                    and "cultural commitment" not in p.text):
                tail = [r for r in p.runs if r.text.strip()]
                if tail:
                    tail[-1].text = (tail[-1].text.rstrip()
                                     + " This is a Genesis cultural "
                                       "primitive.")


def pass_spacing_nits(doc):
    pairs = [
        ("me?" + RDQ + "The same", "me?" + RDQ + " The same"),
        ('me?"The same', "me?" + RDQ + " The same"),
        ("Standard Operation Procedures (SOPs) standards",
         "Standard Operating Procedure (SOP) standards"),
        ("Let's a perception", "Lets a perception"),
        ("need to read a construction documents",
         "need to read construction documents"),
        (LDQ + "what should the Alberta Regional Manager look like" + LDQ,
         LDQ + "what should the Alberta Regional Manager look like" + RDQ),
        (LDQ + "what should the Alberta RM look like" + LDQ,
         LDQ + "what should the Alberta RM look like" + RDQ),
        ("Standing first question to each direct report: " + LDQ + "What do "
         "you need from me to get unblocked?" + LDQ,
         "Standing first question to each direct report: " + LDQ + "How can "
         "I support you in this role? What do you need from me?" + RDQ),
        ("Standing first question to each direct report: " + LDQ + "What do "
         "you need from me to get unblocked?" + RDQ,
         "Standing first question to each direct report: " + LDQ + "How can "
         "I support you in this role? What do you need from me?" + RDQ),
    ]
    for p in iter_paragraphs(doc):
        for old, new in pairs:
            replace_across_runs(p, old, new)
    # a "Reports to:" line always ends in a period
    for p in doc.paragraphs[:22]:
        t = p.text.rstrip()
        if t.startswith("Reports to:") and not t.endswith((".", ")")):
            tail = [r for r in p.runs if r.text.strip()]
            if tail:
                tail[-1].text = tail[-1].text.rstrip() + "."
    # collapse runs of empty paragraphs to at most one
    prev_blank = False
    for p in list(doc.paragraphs):
        blank = not p.text.strip()
        if blank and prev_blank:
            delete_para(p)
            continue
        prev_blank = blank



# ================================================================ round two
# Applied after Joshua's 2026-09-30 direction on the decision registry.

INTERIM_TEL = (
    "**Interim technical line.** The Technical & Engineering Lead seat is "
    "defined but not yet activated; its accountabilities are held on an "
    "interim basis by the Regional Manager " + EN + " Okanagan. Until the "
    "seat is separately assigned, cross-regional technical questions, "
    "standards ratification, and the technical development conversation "
    "route to the Regional Manager " + EN + " Okanagan."
)

RM_MV_REPORTS = (
    "**Direct reports:** Project Managers, the Senior Controls Technologist "
    "for Metro Vancouver, and the Service & Warranty Lead. The wider regional "
    "team " + EN + " Controls Technologists, Lead Forepersons, Controls "
    "Electricians, and Service Technicians " + EN + " reaches this seat "
    "through their own leaders rather than directly. The Regional Manager is "
    "accountable for the whole region; the reporting line runs through the "
    "Project Managers, the Senior Controls Technologist, and the Lead "
    "Forepersons."
)

RM_OK_REPORTS = (
    "**Direct reports:** Project Managers and the Senior Controls "
    "Technologist for the Okanagan. This seat also holds the Technical & "
    "Engineering Lead accountabilities on an interim basis, so cross-regional "
    "technical questions route here until that seat is separately assigned. "
    "The wider regional team " + EN + " Controls Technologists, Lead "
    "Forepersons, Controls Electricians, and Service Technicians " + EN +
    " reaches this seat through their own leaders rather than directly."
)

# Performance Review & Role Confirmation blocks for the six JDs that had none.
PRC_LEADER = {
    "Controls-Electrician-Apprentice.docx": ("Lead Foreperson", "Apprentice"),
    "Controls-Electrician-Journeyperson.docx": ("Lead Foreperson",
                                                "Controls Electrician"),
    "IT-Lead.docx": ("Office Manager", "IT Lead"),
    "Lead-Foreperson.docx": ("Project Manager", "Lead Foreperson"),
    "Project-Manager.docx": ("Regional Manager", "Project Manager"),
    "Service-Technician.docx": ("Project Manager", "Service Technician"),
}


def prc_block(leader, role):
    return [
        "**30-day check-in** " + EN + " " + leader + " and " + role +
        " review onboarding, first assignment, and orientation to Genesis "
        "standards.",
        "**90-day check-in** " + EN + " first-quarter performance against the "
        "Success Metrics scorecard, and what support is still missing.",
        "**Six-month role confirmation review** " + EN + " formal review at "
        "the end of Month 6 in seat. Outcome is one of: role confirmed "
        "(default expectation), role confirmed with development plan, or role "
        "not yet confirmed " + EN + " extended review. This is a fairness "
        "mechanism, not a probationary trap. Both parties walk in with "
        "prepared input.",
        "**Annual performance review** " + EN + " every October, against the "
        "full Success Metrics scorecard.",
    ]


def pass_performance_review(doc, name):
    """D1 - every seat gets a Performance Review & Role Confirmation section."""
    if name not in PRC_LEADER:
        return
    if find_heading(doc, "PERFORMANCE REVIEW & ROLE CONFIRMATION"):
        return
    anchor = find_heading(doc, "QUALIFICATIONS & EXPERIENCE")
    if anchor is None:
        return
    prev = anchor._p.getprevious()
    target = Paragraph(prev, anchor._parent) if prev is not None else anchor
    h = insert_para_after(target, "PERFORMANCE REVIEW & ROLE CONFIRMATION",
                          size=12)
    for r in h.runs:
        r.bold = True
    h.paragraph_format.space_before = Pt(14)
    h.paragraph_format.space_after = Pt(4)
    cur = h
    leader, role = PRC_LEADER[name]
    for text in prc_block(leader, role):
        cur = insert_para_after(cur, text, style="List Bullet")


def pass_round2_text(doc, name):
    """Everything that is a straight text substitution."""
    pairs = [
        # --- C3 / C1: Senior Controls Technologist reports to its own RM
        ("Reports to: Regional Manager " + EN + " Okanagan\n",
         "Reports to: the Regional Manager for the assigned region"),
        # --- D5: no personal names
        (LDQ + "go to Lance." + RDQ, LDQ + "go to the Regional Manager." + RDQ),
        (LDQ + "go to Lance" + RDQ, LDQ + "go to the Regional Manager" + RDQ),
        ("go to Lance", "go to the Regional Manager"),
        (LDQ + "go to Jake on this" + RDQ,
         LDQ + "go to the Project Manager on this" + RDQ),
        ("go to Jake on this", "go to the Project Manager on this"),
        ("with Trent, Derrick, and Nathan",
         "with the Owner and the Regional Manager " + EN + " Metro Vancouver"),
        ("with Trent and Derrick",
         "with the Owner and the Regional Manager " + EN + " Metro Vancouver"),
        (LDQ + "Helping keep Derrick afloat" + RDQ + " / general utility "
         "support " + EN + " Derrick's regional role and supporting structure "
         "are now defined",
         LDQ + "Helping keep the Metro Vancouver office afloat" + RDQ +
         " / general utility support " + EN + " the Regional Manager " + EN +
         " Metro Vancouver's role and supporting structure are now defined"),
        ("the decisions taken at the 2026-07-28 PM JD Review "
         "(Joshua / Derrick / Lance). Trent to confirm on his next visit.",
         "the decisions taken at the 2026-07-28 Project Manager job "
         "description review."),
        (LDQ + "I need Trevor to look at this." + RDQ,
         LDQ + "I need the Estimator to look at this." + RDQ),
        # --- D4: Service & Warranty Lead timeline starts 1 October 2026
        ("(FROM AUGUST 15, 2026)", "(FROM OCTOBER 1, 2026)"),
        ("Formal compensation discussion is scheduled for post-August 15, "
         "once the role has commenced and initial activity is observable.",
         "Formal compensation discussion follows the first quarter in seat, "
         "once initial activity is observable."),
        ("post-August 15", "the first quarter in seat"),
        ("the August 15 start date", "the October 1 start date"),
        ("August 15 start date", "October 1 start date"),
        # --- B2: Project Manager is hourly; rewrite the lead-in
        ("The Project Manager is a salaried operational seat. The structure "
         "is set out here; the numbers are confirmed in a dedicated "
         "compensation conversation.",
         "The Project Manager is paid hourly on Genesis's wage structure. "
         "The structure is set out below."),
        # --- C7 + Lead Estimator corrections
        ("one of four cross-regional functional leads carrying senior "
         "operational accountability",
         "one of the senior operational leadership team"),
        ("$1,500,00 project value", "$1,500,000 project value"),
        ("formal annual performance review by October 30 each year",
         "formal annual performance review by October 31 each year"),
        ("by client / consulting technologist / project type",
         "by client / consulting engineer / project type"),
        ("key mechanical contractors, consulting engineers, and building "
         "owners", "key general contractors, consulting engineers, and "
         "building owners"),
        ("BC and Alberta mechanical contractors, consulting engineers, and "
         "building owners", "BC and Alberta general contractors, consulting "
         "engineers, and building owners"),
        # --- TEL hyphen slip
        ("This seat is currently owned by the Regional Manager - Okanagan.",
         "This seat is currently owned by the Regional Manager " + EN +
         " Okanagan."),
        # --- D6 part 1: "PM" meaning preventative maintenance (S&W Lead only)
        ("the 10% discounted contract-labor rate for PM-signed clients",
         "the 10% discounted contract-labor rate for clients with a signed "
         "preventative-maintenance agreement"),
        ("10% standard PM-signed contract discount",
         "10% standard signed-contract discount"),
        ("Service / PM proposal", "Service / preventative-maintenance "
                                  "proposal"),
        ("Existing-client PM renewal touches",
         "Existing-client preventative-maintenance renewal touches"),
        ("every existing service / PM contract",
         "every existing service / preventative-maintenance contract"),
    ]
    for p in iter_paragraphs(doc):
        for old, new in pairs:
            replace_across_runs(p, old, new)

    # Senior Controls Technologist: region-generic reporting line.
    if name == "Senior-Controls-Technologist.docx":
        for p in doc.paragraphs[:16]:
            if p.text.strip().startswith("Reports to:"):
                set_para_text(
                    p,
                    "**Reports to:** the Regional Manager for the assigned "
                    "region (Okanagan or Metro Vancouver).",
                )
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                if "Interim technical line" not in "".join(
                        q.text for q in doc.paragraphs[:20]):
                    nxt = p
                    while nxt is not None and not nxt.text.strip().startswith(
                            "Cross-regional functional authority"):
                        follow = nxt._p.getnext()
                        nxt = (Paragraph(follow, p._parent)
                               if follow is not None else None)
                    target = nxt if nxt is not None else p
                    ip = insert_para_after(target, INTERIM_TEL)
                    ip.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                break

    # C2: Regional Manager direct-report lists name only true direct reports.
    if name == "Regional-Manager-Metro-Vancouver.docx":
        for p in doc.paragraphs[:20]:
            if p.text.strip().startswith("Direct reports:"):
                set_para_text(p, RM_MV_REPORTS)
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                break
    if name == "Regional-Manager-Okanagan.docx":
        for p in doc.paragraphs[:20]:
            if p.text.strip().startswith("Direct reports"):
                set_para_text(p, RM_OK_REPORTS)
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                break

    # D9: the boilerplate compensation-conversation bullet goes away.
    for p in list(iter_paragraphs(doc)):
        t = p.text.strip()
        if t.startswith("Compensation conversation timing:"):
            delete_para(p)
        elif t.startswith("Final compensation structure locked:"):
            delete_para(p)

    # D2: the Lead Foreperson 1:1 may include the Regional Manager. Written as
    # a non-self-referential swap on the tail of the sentence.
    if name == "Lead-Foreperson.docx":
        for p in iter_paragraphs(doc):
            replace_across_runs(
                p,
                "recurring. Schedule, blockers, crew, what is coming.",
                "recurring. Schedule, blockers, crew, and what is coming. "
                "The Regional Manager may attend.",
            )

    # D3: Service Technician gains a quarterly development conversation.
    if name == "Service-Technician.docx":
        h, body = section_body(doc, "CADENCE & SUPPORT COMMITMENTS")
        if h and not any("quarterly development" in p.text.lower()
                         for p in body):
            anchor = None
            for p in body:
                if p.text.strip().startswith("Monthly service review"):
                    anchor = p
            if anchor is not None:
                insert_para_after(
                    anchor,
                    "**Quarterly development conversation with the Project "
                    "Manager** " + EN + " tickets, certifications, and what "
                    "you want next. Separate from any service-call "
                    "conversation.",
                    style="List Bullet",
                )


ABBREV = [
    # compound forms first
    ("Weekly cross-regional RM sync", "Weekly cross-regional sync"),
    ("Cross-regional weekly RM sync", "Cross-regional weekly sync"),
    ("Cross-regional RM sync", "Cross-regional sync"),
    ("two-RM model", "two-Regional-Manager model"),
    ("the Alberta RM", "the Alberta Regional Manager"),
    ("Metro Vancouver RM", "Regional Manager " + EN + " Metro Vancouver"),
    ("RM-grade", "Regional-Manager-grade"),
    ("RM-level", "Regional-Manager-level"),
    ("PM-level", "Project-Manager-level"),
    ("after PM-to-PM negotiation fails", "after peer negotiation fails"),
    ("PM-to-PM negotiation", "peer negotiation"),
    ("PM-certificate candidate", "project-management-certificate candidate"),
    ("PM+Safety Officer", "Project Manager + Safety Officer"),
    ("PM+IT", "Project Manager + IT"),
    ("PM + Safety Officer", "Project Manager + Safety Officer"),
    ("PM-signed", "contract-signed"),
    ("Genesis PMs", "Genesis Project Managers"),
    ("peer PMs", "peer Project Managers"),
    ("peer PM", "peer Project Manager"),
    ("the PMs", "the Project Managers"),
    ("PMs", "Project Managers"),
    ("PM's", "Project Manager's"),
    ("client/GC", "client / general contractor"),
    ("GC's", "general contractor's"),
    ("RMs", "Regional Managers"),
]


def pass_abbreviations(doc):
    """D6 - RM, PM, and GC spelled out in full."""
    for p in iter_paragraphs(doc):
        for old, new in ABBREV:
            replace_across_runs(p, old, new)
        # bare tokens, word-boundary safe
        txt = "".join(r.text for r in p.runs)
        for token, full in (("RM", "Regional Manager"),
                            ("PM", "Project Manager"),
                            ("GC", "general contractor")):
            if not re.search(r"\b" + token + r"\b", txt):
                continue
            for m in set(re.findall(r".\b" + token + r"\b.", txt)) | \
                     set(re.findall(r"^\b" + token + r"\b.", txt)):
                pass
            # replace one occurrence at a time, re-reading the text each pass
            for _ in range(40):
                txt = "".join(r.text for r in p.runs)
                mo = re.search(r"\b" + token + r"\b", txt)
                if not mo:
                    break
                i, j = mo.span()
                lead = txt[max(0, i - 2):i]
                # sentence-initial gets a capital
                repl = full
                if i == 0 or lead.endswith((". ", "? ", "! ", "| ")):
                    repl = full[0].upper() + full[1:]
                _replace_span(p, i, j, repl)
            txt = "".join(r.text for r in p.runs)


def _replace_span(p, i, end, new):
    pos = 0
    first = True
    for r in p.runs:
        st, en = pos, pos + len(r.text)
        pos = en
        if st >= end or en <= i:
            continue
        if first:
            r.text = r.text[: i - st] + new + (r.text[end - st:]
                                               if en > end else "")
            first = False
        else:
            r.text = r.text[end - st:] if en > end else ""


def pass_reorder(doc, name):
    """D7 - two cosmetic section-order outliers."""
    if name == "Service-Technician.docx":
        # Transition Arc belongs after Success Metrics, as everywhere else.
        _move_section(doc, "TRANSITION ARC " + EN + " FIRST 90 DAYS",
                      after="SUCCESS METRICS")
    if name == "Technical-Engineering-Lead.docx":
        h = find_heading(doc, "FIRST 180 DAYS IN SEAT")
        if h:
            set_para_text(h, "TRANSITION ARC " + EN + " FIRST 180 DAYS",
                          size=12)
            for r in h.runs:
                r.bold = True
        # Growth Pathway is last in every other JD; move the two activation
        # sections ahead of it.
        _move_section(doc, "SEAT STATUS & ACTIVATION",
                      before="GROWTH PATHWAY")
        _move_section(doc, "WHAT TRANSFERS ON ACTIVATION",
                      before="GROWTH PATHWAY")


def _section_elements(doc, heading_text):
    """Heading paragraph element plus every element up to the next heading."""
    body = doc.element.body
    kids = list(body.iterchildren())
    start = None
    for idx, el in enumerate(kids):
        if not el.tag.endswith("}p"):
            continue
        para = Paragraph(el, doc)
        if para.text.strip().upper() == heading_text.upper():
            start = idx
            break
    if start is None:
        return []
    out = [kids[start]]
    for el in kids[start + 1:]:
        if el.tag.endswith("}p"):
            para = Paragraph(el, doc)
            runs = [r for r in para.runs if r.text.strip()]
            if runs and all(r.font.size == Pt(12) and r.bold for r in runs):
                break
        out.append(el)
    return out


def _move_section(doc, heading_text, after=None, before=None):
    els = _section_elements(doc, heading_text)
    if not els:
        return
    if after:
        target = _section_elements(doc, after)
        if not target:
            return
        anchor = target[-1]
        for el in els:
            anchor.addnext(el)
            anchor = el
    elif before:
        target = _section_elements(doc, before)
        if not target:
            return
        anchor = target[0]
        for el in els:
            anchor.addprevious(el)



# ============================================================ table rebuilds
# Blocks that must read identically across seats live in genesis_jd_tables.py.

def _replace_table(doc, old_tbl, headers, rows, widths):
    """Build a fresh table to the pack's format and swap it in place."""
    new_tbl = make_table(doc, headers, rows, col_widths_in=widths)
    old_tbl._tbl.addnext(new_tbl._tbl)
    old_tbl._tbl.getparent().remove(old_tbl._tbl)
    return new_tbl


def _section_tables(doc, heading_text):
    """Tables that sit between `heading_text` and the next 12pt-bold heading."""
    body = doc.element.body
    kids = list(body.iterchildren())
    start = None
    for idx, el in enumerate(kids):
        if el.tag.endswith("}p"):
            para = Paragraph(el, doc)
            if para.text.strip().upper() == heading_text.upper():
                start = idx
                break
    if start is None:
        return []
    out = []
    for el in kids[start + 1:]:
        if el.tag.endswith("}p"):
            para = Paragraph(el, doc)
            runs = [r for r in para.runs if r.text.strip()]
            if runs and all(r.font.size == Pt(12) and r.bold for r in runs):
                break
        elif el.tag.endswith("}tbl"):
            for t in doc.tables:
                if t._tbl is el:
                    out.append(t)
                    break
    return out


def _set_section_lead(doc, heading_text, paragraphs):
    """Replace the prose paragraphs between a heading and its first table."""
    h = find_heading(doc, heading_text)
    if h is None:
        return
    cur = h
    existing = []
    while True:
        nxt = cur._p.getnext()
        if nxt is None or not nxt.tag.endswith("}p"):
            break
        para = Paragraph(nxt, h._parent)
        runs = [r for r in para.runs if r.text.strip()]
        if runs and all(r.font.size == Pt(12) and r.bold for r in runs):
            break
        existing.append(para)
        cur = para
    for para in existing:
        delete_para(para)
    anchor = h
    for text in paragraphs:
        anchor = insert_para_after(anchor, text)
        anchor.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY


RM_FILES = {
    "Regional-Manager-Metro-Vancouver.docx": "metro",
    "Regional-Manager-Okanagan.docx": "okanagan",
}


def pass_rm_shared_tables(doc, name):
    """Both Regional Manager seats get one authority matrix and one
    competency table. The only difference is the additive oversight row."""
    which = RM_FILES.get(name)
    if which is None:
        return

    rows = list(T.RM_AUTHORITY_ROWS)
    extra = (T.RM_ROW_METRO_VANCOUVER if which == "metro"
             else T.RM_ROW_OKANAGAN)
    # insert the region-specific row after cross-region staff borrowing
    at = next((i for i, r in enumerate(rows)
               if r[0].startswith("Cross-region staff borrowing")), len(rows))
    rows.insert(at + 1, extra)

    _set_section_lead(doc, "AUTHORITY MATRIX", [
        T.RM_AUTHORITY_LEAD,
        T.RM_AUTHORITY_LEAD_2,
        T.RM_ADDITIVE_NOTE[which],
    ])
    tbls = _section_tables(doc, "AUTHORITY MATRIX")
    if tbls:
        _replace_table(doc, tbls[0], T.RM_AUTHORITY_HEADERS, rows,
                       [2.3, 2.1, 2.3])

    _set_section_lead(doc, "BEHAVIOURAL COMPETENCIES", [T.RM_COMPETENCY_LEAD])
    tbls = _section_tables(doc, "BEHAVIOURAL COMPETENCIES")
    if tbls:
        _replace_table(doc, tbls[0], T.RM_COMPETENCY_HEADERS,
                       T.RM_COMPETENCY_ROWS, [1.5, 2.6, 2.6])


def pass_it_boundary_table(doc, name):
    """The IT Lead / Office Manager boundary, one row per domain instead of
    two large blocks in a single row."""
    if name != "IT-Lead.docx":
        return
    target = None
    for t in doc.tables:
        head = " ".join(c.text for c in t.rows[0].cells).lower()
        if "office manager owns" in head:
            target = t
            break
    if target is None:
        return

    # the prose immediately above the table
    for p in doc.paragraphs:
        if p.text.strip().startswith("Genesis's technology responsibilities "
                                     "split"):
            set_para_text(p, T.IT_BOUNDARY_LEAD)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            break
    # the "simplest test" line is now folded into the lead-in
    for p in list(doc.paragraphs):
        if p.text.strip().startswith("The simplest test:"):
            delete_para(p)

    _replace_table(doc, target, T.IT_BOUNDARY_HEADERS, T.IT_BOUNDARY_ROWS,
                   [1.5, 2.6, 2.6])


# ---------------------------------------------------------------- driver

def main():
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else JD_DIR
    if not target.exists():
        raise SystemExit("Not found: %s" % target)
    files = sorted(target.glob("*.docx"))
    locked = []
    for f in files:
        try:
            fh = open(f, "r+b"); fh.close()
        except OSError:
            locked.append(f.name)
    if locked:
        raise SystemExit(
            "Refusing to run: %d file(s) are open in another program "
            "(Word / OneDrive). Close them and re-run.\n  %s"
            % (len(locked), "\n  ".join(locked)))
    for path in files:
        assert_no_legacy_segment(path)
        name = path.name
        doc = Document(str(path))

        pass_page_setup(doc, name)
        pass_subtitle(doc, name)
        pass_naming(doc)
        pass_boilerplate(doc)
        pass_compensation(doc, name)
        pass_cadence(doc, name)
        pass_review_cadence(doc)
        pass_confirmation_anchor(doc)
        pass_typography(doc)
        pass_late_cadence(doc, name)
        pass_round2_text(doc, name)
        pass_performance_review(doc, name)
        pass_abbreviations(doc)
        pass_reorder(doc, name)
        pass_rm_shared_tables(doc, name)
        pass_it_boundary_table(doc, name)
        pass_spacing_nits(doc)
        pass_colour(doc)
        pass_justify(doc)
        force_field_update(doc)

        doc.save(str(path))
        print("normalized  %s" % name)
    print("\n%d files normalized in place." % len(files))


if __name__ == "__main__":
    main()
