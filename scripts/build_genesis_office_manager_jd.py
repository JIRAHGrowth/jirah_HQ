"""
Build the v2 Office Manager JD as a docx.

v2 = v1 + minor updates from the 2026-07-28 Trent walkthrough. Trent's
overall response to v1 was affirming ("no, I think this is good"); the
v2 delta is small and targeted:

  - Authority matrix: fill in the placeholder thresholds Trent named
      * Day-to-day AP: up to $100,000 per single transaction
      * Cross-border / cross-region cash movement: $25,000
  - Compensation review cadence flipped: annual = October, mid-year =
    April (v1 had it inverted; Trent explicitly called this out)
  - LTIP: note it's now active (rolled out July 2026), rather than
    "as Genesis formalizes"
  - Marketing / social media / BD-admin scope boundary: cite the
    2026-07-28 owner-owned decision inline

No structural or scope changes beyond the above.

Output:
  [Genesis]/07 - Deliverables/Drafts/Office-Manager-v2.docx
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
OUT_PATH = OUT_DIR / "Office-Manager-v2.docx"
assert_no_legacy_segment(OUT_PATH)

EM = "—"  # em dash
EN = "–"  # en dash
LDQ = "“"
RDQ = "”"


# ---------------------------------------------------------------------------
# Formatting helpers (mirror build_genesis_rm_jd_v2.py / build_genesis_estimator_jd.py)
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


def section(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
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
    parts = text.split("**")
    bold_flag = False
    for chunk in parts:
        if chunk == "":
            bold_flag = not bold_flag
            continue
        r = paragraph.add_run(chunk)
        r.font.name = "Calibri"
        r.font.size = Pt(10.5)
        r.bold = bold_flag
        bold_flag = not bold_flag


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
        r.font.name = "Calibri"
        r.font.size = Pt(10)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_shading(cell, "1F2937")
        set_cell_borders(cell, color="1F2937", sz="6")
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

    for ri, row in enumerate(rows):
        zebra = (ri % 2 == 1)
        for ci, val in enumerate(row):
            cell = table.rows[1 + ri].cells[ci]
            cell.text = ""
            p = cell.paragraphs[0]
            _add_runs(p, val)
            for run in p.runs:
                run.font.size = Pt(10)
                run.font.name = "Calibri"
            if zebra:
                set_cell_shading(cell, "F4F1EA")
            set_cell_borders(cell, color="D9D2C4", sz="4")
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP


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
# Content
# ---------------------------------------------------------------------------

def build():
    doc = Document()

    sec = doc.sections[0]
    sec.page_width = Inches(8.5)
    sec.page_height = Inches(11.0)
    sec.top_margin = Inches(1.1)
    sec.bottom_margin = Inches(0.8)
    sec.left_margin = Inches(0.9)
    sec.right_margin = Inches(0.9)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)

    page_footer(sec)

    # === HEADLINE ===
    title(doc, "OFFICE MANAGER")
    subtitle(doc, "Genesis Building Controls  |  Senior Back-Office Leadership  |  Kelowna Headquarters  |  v2")

    # === ABOUT THE ROLE ===
    section(doc, "About the Role")
    body(doc,
         "The Office Manager carries single-point accountability for Genesis Building Controls' back-office "
         "engine " + EM + " finance, cash flow, payroll, benefits, compliance, and HR administration. The role "
         "reports directly to the Owner and sits at Kelowna headquarters as a cross-region peer function "
         "serving every Genesis office.")
    body(doc,
         "This is the seat that keeps the numbers straight and the money moving. As Genesis executes against "
         "its $10M North Star and adds regional offices, this role scales from **single-office admin lead** "
         "into **HQ-based multi-region back-office lead** " + EM + " responsible for the systems, cadence, and "
         "controls that let three or more offices run on one set of books. Strong performance in this seat "
         "earns the pathway toward a formal **Controller / Finance Manager** role as Genesis crosses $10M and "
         "the admin bench formalizes underneath.")

    # === ABOUT GENESIS ===
    section(doc, "About Genesis Building Controls")
    body(doc,
         "Founded in 2013 inside a large electrical contracting firm and operating as an independent entity "
         "since 2017, Genesis Building Controls is one of British Columbia's fastest-growing controls and "
         "building integration companies. With expansion now active in Metro Vancouver, launch underway for "
         "Alberta, and Washington State on the horizon, Genesis serves hi-rise, commercial, institutional, "
         "residential, industrial, and healthcare clients. The firm's growth has been built on long "
         "relationships with mechanical contractors, consulting engineers, and building owners across BC.")

    # === CORE VALUES ===
    section(doc, "Core Values")
    body(doc,
         "Outstanding customer service through professional excellence, guaranteed workmanship, innovative "
         "technology, competitive pricing, and efficient scheduling " + EM + " held to the highest standards "
         "of safety and environmental protection. Integrity, dedication, and ethical practice with clients, "
         "suppliers, and staff.")

    # === REPORTING & RELATIONSHIPS ===
    section(doc, "Reporting & Relationships")
    body(doc, "**Reports to:** Owner / Chief Executive Officer.", justify=False)
    body(doc,
         "**Direct reports:** None at present. As the admin bench formalizes past the $10M milestone, junior "
         "bookkeeping or administrative support may report through this seat; that progression is named in "
         "the Growth Pathway.",
         justify=False)

    subsection(doc, "Headquarters peer functions (Kelowna-based, supporting all regions)")
    bullet(doc, "**Regional Manager " + EM + " Metro Vancouver** " + EM + " regional finance partnership on job costing, margin risk, cash flow, and regional hiring/onboarding administration.")
    bullet(doc, "**Regional Manager " + EM + " Alberta** (as filled) " + EM + " same partnership model, with added multi-province payroll, extra-provincial registration, and location-level P&L handling.")
    bullet(doc, "**Lead Estimator** " + EM + " bond and insurance coordination, contract administration on awarded projects, subcontractor onboarding.")
    bullet(doc, "**Technical PM / Project Managers** " + EM + " project-level cost reconciliation, invoicing triggers, holdback tracking, progress-billing timing.")

    subsection(doc, "External partners")
    bullet(doc, "**External Accountant** " + EM + " year-end financials, corporate tax return preparation, complex regulatory interpretation. The Office Manager is the day-to-day coordinator; the accountant is the tax and year-end owner.")
    bullet(doc, "**Banker** " + EM + " operating account, line of credit, treasury, deposits, cross-border banking as WA operations require.")
    bullet(doc, "**Insurance broker** " + EM + " liability, bonding, WCB across provinces, cross-border coverage.")
    bullet(doc, "**Benefits and payroll platform vendors** " + EM + " group benefits carrier, HRIS/payroll platform, retirement plan administrator.")

    # === CADENCE & SUPPORT COMMITMENTS ===
    section(doc, "Cadence & Support Commitments")
    body(doc,
         "The Office Manager works in close daily partnership with the Owner and the leadership team. The "
         "cadence is part of the role's design, not optional add-ons.")
    bullet(doc, "**Weekly 1:1 with the Owner** " + EM + " 45 minutes, recurring, agenda-driven. Cash position, receivables trend, payroll and compliance cadence, staffing and benefits, one strategic thread.")
    bullet(doc, "**Weekly cash flow briefing** " + EM + " Monday morning; short-form written summary to the Owner covering cash on hand, AR aging bands, AP due this week, and any exceptions requiring judgment.")
    bullet(doc, "**Monthly close and financial pack** " + EM + " calendar-locked cadence, delivered to the Owner within ten business days of month-end. Includes regional P&L view as regional operations are established.")
    bullet(doc, "**Quarterly leadership review** " + EM + " onsite at Kelowna headquarters with the full leadership team; back-office contribution to the quarterly business review.")
    bullet(doc, "**Standing first question:** " + LDQ + "How can I support you in this role? What do you need from me?" + RDQ + " The Owner asks it of the Office Manager. This is a Genesis cultural primitive.")

    # === KEY RESPONSIBILITIES ===
    section(doc, "Key Responsibilities")

    subsection(doc, "Finance & Cash Flow")
    bullet(doc, "Own accounts receivable end-to-end " + EM + " invoicing accuracy, aging discipline, collections cadence, holdback tracking. Days-sales-outstanding is a leading indicator of the health of this seat.")
    bullet(doc, "Own accounts payable end-to-end " + EM + " vendor onboarding, invoice review, approval routing, payment run cadence, subcontractor progress-payment coordination.")
    bullet(doc, "Manage daily cash position; produce the weekly cash flow briefing for the Owner. Flag margin erosion, scope creep, or cash risk early " + EM + " partner with Project Managers on the source, not on the symptom.")
    bullet(doc, "Own month-end close, monthly bank and credit-card reconciliations, and the monthly financial pack. Close on cadence, not on urgency.")
    bullet(doc, "Manage bank deposits, wire transfers, and treasury operations. Coordinate with the banker on operating line, LOC utilization, and treasury planning.")
    bullet(doc, "Coordinate with the external accountant on year-end, corporate tax return preparation, and any complex regulatory questions. The Office Manager is the day-to-day owner of the books; the accountant is the year-end and tax owner. That boundary is a scope protection for this seat.")

    subsection(doc, "Payroll & Benefits")
    bullet(doc, "Own bi-weekly payroll end-to-end across all Genesis offices " + EM + " time capture through payroll run, source deductions, direct deposit, and reconciliation.")
    bullet(doc, "Administer group benefits plan " + EM + " enrolments, changes, terminations, invoice reconciliation, employee support.")
    bullet(doc, "File and remit source deductions and payroll taxes on statutory cadence. **Cross-province and cross-border readiness** as Alberta and Washington State operations require it (see Regional Scaling Arc).")
    bullet(doc,
           "Administer the retirement / long-term incentive plan (RBC-administered, rolled out July 2026).")
    bullet(doc, "Own the leave and time-off administration in the HRIS; support Regional Managers on time-off approvals and scheduling implications.")

    subsection(doc, "Compliance & Reporting")
    bullet(doc, "File and pay **GST, EHT, WCB, and payroll taxes** on statutory cadence. Zero-tolerance for late filings; every filing scheduled in the compliance calendar with reminders leading in.")
    bullet(doc, "Maintain the compliance calendar covering all federal, provincial, and (as applicable) state and cross-border obligations across every jurisdiction Genesis operates in.")
    bullet(doc, "Manage corporate registrations and extra-provincial registrations. Coordinate agent-for-service arrangements as regional expansion requires.")
    bullet(doc, "Maintain insurance certificates, bonding coordination, and WCB clearance records across provinces.")
    bullet(doc, "Produce the monthly financial pack, quarterly location-level P&L views, and ad-hoc leadership requests. Reporting is on cadence; ad-hoc is by exception.")

    subsection(doc, "Systems & Data Integrity")
    bullet(doc, "Own the accounting system (QuickBooks) and its integration with SiteMax. **Owning the SiteMax-QuickBooks integration reconciliation is one of the highest-leverage activities in this seat** " + EM + " correct integration removes daily manual reconciliation, protects per-project labour cost attribution, and cleans margin visibility for Project Managers and the Owner.")
    bullet(doc, "Manage HR software and updates. Maintain data integrity across payroll, benefits, and time systems.")
    bullet(doc, "Maintain the corporate file system " + EM + " naming discipline, permissions, records retention, backup posture.")
    bullet(doc, "Partner with leadership on system evaluation and upgrades as Genesis scales " + EM + " the office manager is the operator voice in any accounting-platform or HRIS decision.")

    subsection(doc, "Multi-Region Back-Office")
    bullet(doc, "Serve as HQ back-office partner to every Regional Manager. One set of books; one payroll run; one benefits plan; one compliance calendar " + EM + " no matter how many offices Genesis operates.")
    bullet(doc, "Enable **location-level P&L** reporting as regions come online. Job costing, timesheets, and expense coding all carry a region tag; the monthly pack reports by region.")
    bullet(doc, "Handle multi-province payroll (BC, AB, and expansion provinces) and inter-jurisdictional tax filings on statutory cadence.")
    bullet(doc, "Own extra-provincial registration and cross-border banking readiness as Alberta launches and Washington State operations mature.")
    bullet(doc, "Provide Metro Vancouver administrative continuity until a regional office admin seat is added " + EM + " remote administrative partnership for the Metro Vancouver team is an in-role responsibility during this transition.")

    subsection(doc, "HR Administration")
    bullet(doc, "Own the HR administrative layer " + EM + " onboarding paperwork, offer-letter administration, personnel files, employment records, HRIS data integrity, offboarding administration.")
    bullet(doc, "Partner with the Owner and Regional Managers on hiring workflows " + EM + " job postings, applicant tracking, interview scheduling, background and reference checks, offer preparation. Interviews and hire/no-hire decisions are owned by line management; this seat runs the administrative process.")
    bullet(doc, "Maintain the employee handbook, HR policy binder, and mandatory-training records. Coordinate policy revisions with leadership and any external HR advisor as Genesis scales past the point where informal HR practice covers the firm.")
    bullet(doc, "Own compensation administration " + EM + " salary tables, salary review cycle administration, variable-pay calculations, and pay-equity record keeping across provinces.")

    # === SCOPE BOUNDARIES ===
    section(doc, "Scope Boundaries " + EM + " What This Seat Does Not Carry")
    body(doc,
         "Scope clarity protects a senior back-office role from being pulled sideways into work that either "
         "belongs somewhere else or dilutes the finance discipline this seat is built for. The following are "
         "explicitly out of scope for the Office Manager and named here so they can be assigned or resourced "
         "elsewhere.")
    bullet(doc, "**Corporate tax return preparation and year-end financials** " + EM + " owned by the external accountant; Office Manager is the coordinator.")
    bullet(doc, "**Field project accounting on individual jobs** " + EM + " owned by Project Managers; Office Manager is the reconciliation partner and the integration owner between SiteMax and QuickBooks.")
    bullet(doc, "**Hiring interviews, hire / no-hire decisions, and operational performance management** " + EM + " owned by the Owner and Regional Managers; Office Manager runs the administrative wrapper.")
    bullet(doc,
           "**Marketing, social media posting, and business-development administration** " + EM + " out of "
           "scope. Marketing / social media ownership sits with the Owner (confirmed 2026-07-28).")
    bullet(doc, "**Strategic HR policy authoring** " + EM + " out of scope beyond administrative maintenance; complex policy work is escalated to an external HR advisor or brought in-house through a future dedicated role.")

    # === AUTHORITY MATRIX ===
    section(doc, "Authority Matrix")
    body(doc,
         "The Office Manager carries the following authority. Thresholds confirmed with the Owner on "
         "2026-07-28.")

    auth_rows = [
        ["Day-to-day accounts payable payment approvals (approved vendor list, budgeted spend)",
         "Up to **$100,000** per single transaction",
         "> threshold " + EM + " Owner"],
        ["Non-recurring or non-budgeted payments",
         "None " + EM + " requires Owner approval",
         "All " + EN + " Owner"],
        ["Payroll processing and statutory tax filings",
         "Full " + EM + " on statutory cadence",
         "Cross-jurisdiction interpretation questions " + EN + " external accountant"],
        ["Bank reconciliations, month-end close, journal entries",
         "Full",
         "Material adjustments " + EN + " Owner + external accountant"],
        ["Employee benefits enrolments and changes",
         "Full within firm-standard plan",
         "New plan design or carrier changes " + EN + " Owner"],
        ["Expense reimbursements against approved policy",
         "Full",
         "Policy exceptions " + EN + " Owner"],
        ["HRIS user access, permissions, and system administration",
         "Full",
         "None"],
        ["Vendor onboarding to approved payables list",
         "Full within standard terms",
         "Non-standard terms or new credit lines " + EN + " Owner"],
        ["Subcontractor bonding and insurance verification",
         "Full",
         "Non-compliant subcontractor " + EN + " Lead Estimator + Owner"],
        ["Cash treasury movements between operating accounts",
         "Full within firm-standard limits",
         "Movements > **$25,000** or cross-border " + EN + " Owner"],
        ["Line of credit utilization decisions",
         "Recommend to Owner",
         "All " + EN + " Owner"],
        ["Hiring, termination, and disciplinary decisions",
         "Administrative only",
         "All decisions owned by Owner + Regional Manager"],
        ["Bank relationships, banker changes, LOC restructuring",
         "Owner-owned",
         "All"],
        ["Accounting-platform, HRIS, or payroll-vendor change",
         "Owner-owned; Office Manager is the operator voice",
         "All"],
        ["Material legal, financial, or reputational exposure",
         "Owner-owned",
         "Immediate notification"],
    ]
    make_table(
        doc,
        ["Decision Area", "Office Manager Authority", "Escalation Trigger"],
        auth_rows,
        col_widths_in=[2.8, 2.3, 1.6],
    )

    # === SUCCESS METRICS ===
    section(doc, "Success Metrics")
    body(doc, "The Office Manager's performance is reviewed monthly against:")
    bullet(doc, "**Days-sales-outstanding (DSO)** " + EM + " reducing and holding DSO against target; aging distribution across 30 / 60 / 90-day bands. AR trend is the primary financial signal for this seat.")
    bullet(doc, "**Accounts payable aging** " + EM + " on-time payment against agreed terms; vendor and subcontractor trust preserved.")
    bullet(doc, "**Month-end close on cadence** " + EM + " financial pack delivered within ten business days of month-end.")
    bullet(doc, "**Payroll accuracy and on-time rate** " + EM + " zero missed pay periods; correction rate against target.")
    bullet(doc, "**Statutory compliance filings on time** " + EM + " GST, EHT, WCB, source deductions, extra-provincial obligations, cross-border filings as applicable. Zero missed statutory deadlines.")
    bullet(doc, "**SiteMax-QuickBooks integration reconciliation** " + EM + " variance closed on the current-quarter target; manual reconciliation time reduced against baseline.")
    bullet(doc, "**Location-level P&L reporting** " + EM + " reliably produced by region as regions come online; regional coding discipline maintained across payroll, expenses, and job costing.")
    bullet(doc, "**Multi-jurisdiction readiness (leading indicator)** " + EM + " compliance calendar current for every jurisdiction Genesis operates in or is preparing to enter.")

    # === REGIONAL SCALING ARC ===
    section(doc, "Regional Scaling Arc")
    body(doc,
         "Genesis is executing against a $10M North Star with a multi-region operating model. This role "
         "scales in structured stages against the firm's growth milestones. The scaling arc names the trigger "
         "at each stage, what shifts inside this seat, and where the bench is expected to build underneath.")

    subsection(doc, "Current State " + EM + " Kelowna HQ + Metro Vancouver + Emerging WA Signal")
    bullet(doc, "One legal entity. One set of books. Payroll runs across Kelowna and Metro Vancouver; Metro Vancouver administrative continuity is provided remotely from Kelowna until a regional admin seat is added.")
    bullet(doc, "**Immediate priority:** close out the SiteMax-QuickBooks integration reconciliation so daily manual reconciliation is retired and per-project labour cost attribution is trustworthy.")
    bullet(doc, "**Immediate priority:** lock the monthly close calendar so the financial pack lands on cadence, not on urgency.")
    bullet(doc, "**Immediate priority:** compliance calendar built and shared with the Owner so every statutory obligation is on the same visible schedule.")

    subsection(doc, "Alberta Launch " + EM + " Multi-Province Readiness")
    bullet(doc, "**Extra-provincial registration in Alberta** " + EM + " Corporate Registry filing, Alberta agent-for-service arrangement, WCB Alberta account setup, provincial payroll registrations.")
    bullet(doc, "**Multi-province payroll** " + EM + " Alberta payroll integrated into the same payroll cycle as BC; provincial variance handled at source deduction, EHT-equivalents, and WCB.")
    bullet(doc, "**Location-level P&L** " + EM + " Alberta job costing and expense coding tagged from day one; Alberta P&L visible in the monthly financial pack from first billing month.")
    bullet(doc, "**Regional manager partnership** " + EM + " onboarding cadence with the Alberta Regional Manager on regional finance, hiring administration, and expense-approval routing.")
    bullet(doc, "**Banking readiness** " + EM + " Alberta operating requirements coordinated with the banker; treasury planning updated for regional cash needs.")

    subsection(doc, "$10M Milestone " + EM + " Admin Bench Expansion")
    bullet(doc, "As Genesis crosses $8M and heads to $10M, the admin function is expected to grow to a three- to four-person bench.")
    bullet(doc, "**Junior bookkeeping or administrative support** added underneath this seat " + EM + " AR/AP transactional processing handed down; the Office Manager focuses on close, controls, and multi-region complexity.")
    bullet(doc, "**HR administration** may be formalized as a dedicated coordinator seat depending on hiring pace and provincial complexity.")
    bullet(doc, "**Recommendation authority on hires within the admin bench** owned by the Office Manager; hire / no-hire decisions remain with the Owner.")

    subsection(doc, "Washington State " + EM + " Cross-Border Readiness")
    bullet(doc, "**Cross-border banking** " + EM + " USD operating account; treasury for cross-border receipts and payments; coordination with the banker on cross-border payment rails.")
    bullet(doc, "**US tax and payroll footprint** " + EM + " depending on how the WA operation is structured (Canadian entity operating cross-border, US subsidiary, or contractor model), the Office Manager coordinates with the external accountant and a US-side tax advisor on the appropriate compliance posture. **Structure is Owner-owned; day-to-day compliance is coordinated through this seat.**")
    bullet(doc, "**Sales-tax variance** " + EM + " WA state sales-tax treatment differs from BC / AB GST + PST; sales-tax accounting kept clean at the source, not at year-end.")
    bullet(doc, "**Cross-border insurance and bonding** " + EM + " coordinated with the insurance broker; certificates carried for every jurisdiction Genesis operates in.")

    # === COMPENSATION FRAMEWORK ===
    section(doc, "Compensation Framework")
    bullet(doc, "**Structure:** base salary plus performance variable.")
    bullet(doc, "**Variable tied to:** DSO discipline, statutory compliance on-time rate, month-end close cadence, and one strategic objective set annually (typically a systems, controls, or integration deliverable). Specific weighting confirmed at structure finalization.")
    bullet(doc, "**Benefits, professional development, and technology allowance:** included per Genesis policy; professional development covers accounting-designation studies, HR-designation studies (as applicable), payroll certification, and industry-relevant continuing education.")
    bullet(doc, "**Review cadence:** annual review in October; informal mid-year touch in April.")
    bullet(doc, "**Long-term incentive plan (LTIP):** active as of July 2026; this role is eligible.")
    bullet(doc, "**Final compensation structure locked:** within 14 days of role acceptance. The structure is in this document; the numbers are confirmed in a dedicated compensation conversation with the Owner.")

    # === PERFORMANCE REVIEW & ROLE CONFIRMATION ===
    section(doc, "Performance Review & Role Confirmation")
    bullet(doc, "**Monthly close-out review** " + EM + " Office Manager and Owner review the month against the Success Metrics scorecard. Cadence, not ceremony.")
    bullet(doc, "**Quarterly business review contribution** " + EM + " the back-office section of the quarterly leadership review is authored by the Office Manager.")
    bullet(doc, "**Annual performance review** " + EM + " every October, against the full Success Metrics scorecard and against progress along the Regional Scaling Arc.")
    bullet(doc, "**Growth-pathway conversation** " + EM + " once annually, tied to Genesis's revenue milestone progress and the incumbent's development against the Controller / Finance Manager growth pathway.")

    # === QUALIFICATIONS ===
    section(doc, "Qualifications & Experience")

    subsection(doc, "Required")
    bullet(doc, "Minimum **seven years of progressive experience** in accounting, bookkeeping, office management, or a back-office finance role, with at least three years in a lead or supervisory capacity.")
    bullet(doc, "Full-cycle accounting through month-end close and reconciliation. Demonstrated ability to own the books end-to-end for a growing services or construction-adjacent business.")
    bullet(doc, "Payroll processing experience across a multi-employee organization; working familiarity with source deductions, EHT, WCB, and statutory filing cadence.")
    bullet(doc, "Working knowledge of construction or services accounting " + EM + " progress billing, holdbacks, job costing, subcontractor payables, retention.")
    bullet(doc, "Proficiency with QuickBooks (or a comparable small-to-mid-market accounting platform) and comfort operating an integrated tech stack (SiteMax or equivalent field-operations platform, HRIS, payroll platform).")
    bullet(doc, "Strong written and verbal communication; ability to translate between the field team, leadership, and external partners (accountant, banker, brokers).")
    bullet(doc, "Exceptional organization, detail orientation, and judgment. Sound instincts on when to decide and when to escalate.")
    bullet(doc, "Valid Canadian driver's license and access to reliable transportation.")

    subsection(doc, "Preferred")
    bullet(doc, "Accounting designation or in-progress CPA studies; equivalent working credential (PCP, CPM, or similar) considered.")
    bullet(doc, "**Multi-province payroll and tax experience** across BC and AB; prior extra-provincial registration handling.")
    bullet(doc, "Prior experience running a back-office function through a multi-location expansion, ideally in construction, trades, or professional services.")
    bullet(doc, "Familiarity with cross-border (Canada / US) payroll, banking, or tax considerations " + EM + " Washington State exposure a plus.")
    bullet(doc, "Track record of building an admin bench underneath a lead seat " + EM + " hiring, developing, and delegating to a growing back-office team.")
    bullet(doc, "Experience partnering with an external accountant on year-end and tax without ceding day-to-day book ownership.")

    # === BEHAVIOURAL COMPETENCIES ===
    section(doc, "Behavioural Competencies")
    body(doc, "These behaviours are expected in role and form the spine of every coaching 1:1.")

    comp_rows = [
        ["**Runs on cadence**",
         "Close lands on the tenth. Payroll never late. Statutory filings on the compliance calendar. Weekly cash briefing on the Owner's desk Monday morning. Rhythm is protected even in a busy month.",
         "Close slides. Filings caught last minute. Cash briefing skipped " + LDQ + "because things are busy." + RDQ + " Cadence treated as optional under pressure."],
        ["**Owns the numbers**",
         "When the Owner asks a cash question, the answer arrives with confidence and a reference to the underlying record. Discrepancies are surfaced before they are asked about.",
         "Answers hedged. Numbers different from one meeting to the next. Discrepancies discovered by the Owner or the accountant, not by this seat."],
        ["**Escalates up, not sideways**",
         "Payment threshold breach, unusual variance, or compliance question goes to the Owner or the external accountant directly. The escalation path is clean and named.",
         "Non-standard payments processed under the wire. Tax questions guessed at internally. Escalation replaced with a workaround."],
        ["**Names the hard conversation early**",
         "Aging concerns raised the moment they cross the threshold, with a proposed action. AR conversations with clients happen early and professionally.",
         "AR aging quietly slides. Difficult client billing conversations deferred. First mention of a problem is when the LOC gets tight."],
        ["**Systems-minded**",
         "Manual reconciliation is treated as a signal, not a way of life. Integration gaps are named, prioritized, and closed. Every recurring workaround has a plan to retire it.",
         "Manual reconciliation absorbed as personal capacity. " + LDQ + "It's fine, I just do it every morning." + RDQ + " Integration gaps invisible to leadership."],
        ["**Calm under compliance pressure**",
         "Statutory deadlines hit; the demeanor matches a normal Tuesday. Every filing has a lead-time on the calendar. Zero fire-drills at quarter-end or year-end.",
         "Visible reactivity at filing time. Owner pulled in on compliance emergencies. Year-end runs on adrenaline and overtime."],
        ["**Builds and delegates**",
         "As the bench grows underneath, transactional work is genuinely delegated. Coaches junior admin staff. Trusts the next seat to run the routine work while this seat focuses on close, controls, and complexity.",
         "Hires help but keeps doing the same work personally. Delegation happens on paper. Team members underused; the Office Manager quietly running above capacity."],
        ["**Owner-mindset**",
         "Asks " + LDQ + "what does the back-office need to look like when Genesis is $10M?" + RDQ + " Recommends system upgrades, control improvements, and staffing additions before being asked. Brings solutions.",
         "Runs the current-state books competently but does not lift the head to see what the growing firm needs. Waits for direction on structural changes."],
    ]
    make_table(
        doc,
        ["Competency", "Looks Like", "Does Not Look Like"],
        comp_rows,
        col_widths_in=[1.7, 2.5, 2.5],
    )

    # === WORK ENVIRONMENT & TRAVEL ===
    section(doc, "Work Environment & Travel")
    bullet(doc, "Based at Genesis's Kelowna headquarters office.")
    bullet(doc, "Daily in-person collaboration with the Owner and the Kelowna leadership team.")
    bullet(doc, "**Remote administrative partnership** with Metro Vancouver (and Alberta as launch progresses) via daily / weekly video cadence and monthly on-site coordination as capacity requires.")
    bullet(doc, "**Periodic travel to Metro Vancouver** for onboarding, system rollouts, or admin transitions " + EM + " typically one to two days per quarter.")
    bullet(doc, "**Periodic travel to Alberta** during launch " + EM + " typically one to two visits during the first year, coordinated with the Owner and Alberta Regional Manager to establish local banking, compliance, and payroll practices.")
    bullet(doc, "Occasional travel for professional development (accounting or HR designation coursework, industry conferences).")

    # === GROWTH PATHWAY ===
    section(doc, "Growth Pathway")
    body(doc,
         "The Office Manager role sits on Genesis's back-office leadership track. Strong performance in this "
         "seat positions the incumbent for progression to **Controller / Finance Manager** as Genesis crosses "
         "$10M and the admin bench formalizes " + EM + " a promoted role, not an imported one. That "
         "progression names the seat's structural growth: a formal finance leader over a two- to three-person "
         "bench, with responsibility for multi-region controls, treasury planning, and finance-committee-grade "
         "reporting to the Owner and any future outside advisors or lenders.")
    body(doc,
         "The role's depth across finance, payroll, compliance, and multi-jurisdiction complexity makes it "
         "one of the foundational seats Genesis develops talent from as the firm grows past its $10M "
         "milestone. The Regional Scaling Arc is the practical proving ground for that progression.")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    return OUT_PATH


if __name__ == "__main__":
    p = build()
    print(f"Wrote: {p}")
