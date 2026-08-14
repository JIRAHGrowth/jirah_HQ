"""
Build the v5 Project Manager Job Description as a DOCX in Genesis canonical
format (mirrors Regional-Manager-Metro-Vancouver.docx exemplar).

Source: v4 baseline + decisions from 2026-07-28 PM JD Review
(Joshua / Derrick / Lance):
  - Client issue resolution: $100 → $300 per incident cap
  - Change orders: $10,000 PM authority
  - Project materials procurement: $10,000 per single transaction
  - Project tools: $1,000 per single transaction (safety tools, power tools, ladders)
  - Consumables removed from PM scope (foremen handle)
  - Bill of materials wording: "coordinated with technologists" (joint, not sole)
  - Procurement language: "as needed to meet project schedules or deadlines"
  - RFI closure target: 10 business days; biweekly PM follow-up cadence
  - Controls Technologist assignment: within 10 business days post-handoff

v4 established (2026-07-21 / prior): pod softening, hours efficiency,
post-IFC pricing to PM, safety officer optional add-on. v5 layers the
Jul 28 threshold + wording refinements on top.

Output:
  [Genesis]/07 - Deliverables/Drafts/Project-Manager-Job-Description-v5.docx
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
from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore

OUT_DIR = (
    ACTIVE_CLIENTS
    / "Genesis Systems"
    / "07 - Deliverables"
    / "Drafts"
)
OUT_PATH = OUT_DIR / "Project-Manager-Job-Description-v5.docx"
assert_no_legacy_segment(OUT_PATH)


EM = "—"
EN = "–"
LDQ = "“"
RDQ = "”"


# ---------------- formatting helpers (same pattern as RM-MV v2) ----------------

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

    # Footer: Page X of Y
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

    # === TITLE ===
    title(doc, "PROJECT MANAGER")
    subtitle(doc, "Genesis Controls  |  Operational Leadership Track  |  v5")

    # === ABOUT THE ROLE ===
    section(doc, "About the Role")
    body(doc,
         "The Project Manager is Genesis's primary operational seat " + EM + " single-point accountable for "
         "each project the PM runs, from post-award kickoff through substantial completion. This is a "
         "construction-management role in a controls and building-integration environment. The PM owns "
         "schedule, resource coordination, submittal quality, post-IFC pricing, project-level safety "
         "administration, and the client relationship with the GC, mechanical contractor, and consulting engineer.")
    body(doc,
         "Genesis is scaling toward its $25M revenue horizon. As the firm grows, this seat multiplies across "
         "regions (Kelowna, Metro Vancouver, Alberta) and tiers into Senior PM. The accountabilities below hold "
         "across that arc " + EM + " same operating standards whether the PM is running one large project today "
         "or a mixed portfolio in a future Alberta office.")
    body(doc,
         "This role suits an experienced controls tradesperson or a construction-trade-experienced project "
         "professional stepping into the office side of the business. It is deliberately **not** written for a "
         "pure office / PM-certificate candidate without field grounding " + EM + " Genesis PMs need to read a "
         "controls drawing set, spot what's missing, hold their own on a GC coordination call, and understand "
         "the trade well enough to price a change order without asking three people.")

    # === ABOUT GENESIS CONTROLS ===
    section(doc, "About Genesis Controls")
    body(doc,
         "Founded in 2013 inside a large electrical contracting firm and operating as an independent entity "
         "since 2017, Genesis Controls is one of British Columbia's fastest-growing controls and building "
         "integration companies. With expansion active in Metro Vancouver and Washington State and Alberta "
         "on the near horizon, Genesis serves hi-rise, commercial, institutional, residential, industrial, and "
         "healthcare clients. The firm's growth has been built on long relationships with general contractors, "
         "consulting engineers, and building owners across BC.")

    # === CORE VALUES ===
    section(doc, "Core Values")
    body(doc,
         "Outstanding customer service through professional excellence, guaranteed workmanship, innovative "
         "technology, competitive pricing, and efficient scheduling " + EM + " held to the highest standards of "
         "safety and environmental protection. Integrity, dedication, and ethical practice with clients, "
         "suppliers, and staff.")

    # === REPORTING & RELATIONSHIPS ===
    section(doc, "Reporting & Relationships")
    body(doc, "**Reports to:** Regional Manager (Metro Vancouver, Kelowna) " + EM +
         " or Owner where no Regional Manager is yet in place.", justify=False)

    subsection(doc, "Direct reports (within the pod)")
    bullet(doc,
           "**Lead Foreperson** " + EM + " operational authority within the pod, owns site execution, safety, "
           "crew direction, and schedule. Prospectively, time approval for the crew sits with the Lead "
           "Foreperson " + EM + " not the PM.")
    bullet(doc,
           "**Controls Electricians** (Journeypersons and Apprentices) " + EM + " assigned to the pod through "
           "the Lead Foreperson. The PM does not direct-schedule electricians. Apprentice pairings rotate "
           "between schooling periods so apprentices gain exposure to multiple foreperson working styles.")
    bullet(doc,
           "**Controls Technologist** " + EM + " partnered, not directed. The Technologist owns design and "
           "programming within their own lane; the PM holds them accountable for design completeness, submittal "
           "accuracy, and schedule alignment " + EM + " not for the technical approach itself.")

    subsection(doc, "Note on “pod”")
    body(doc,
         "Genesis is not yet large enough for rigid pod boundaries. Pods are named per-project (Lead Foreperson "
         "+ assigned crew + Technologist) and stay together across a project, but resources move across pods as "
         "load shifts. **Pod scope is measured by man-hour load, not project count.** A $1M+ project may occupy "
         "one pod for 9" + EN + "12 months; three $250K projects may live inside one pod for 6" + EN + "8 months. "
         "Typical FTE within an active pod: 8" + EN + "12. The PM is not capped at a fixed number of projects " +
         EM + " capacity is a rolling portfolio conversation with the Regional Manager.")

    subsection(doc, "Headquarters peer functions (Kelowna-based; do not report through this role)")
    bullet(doc, "**Office Manager** " + EM + " finance, A/P and A/R, payroll, group benefits, HR administration.")
    bullet(doc,
           "**Lead Estimator** " + EM + " pre-award estimating, subcontractor scope, bid strategy. The PM does "
           "**not** participate in pre-bid estimate reviews (that lane sits with the Senior Controls "
           "Technologist). The PM engages the Estimator at the post-award handoff meeting and for post-IFC "
           "pricing consultation where a full drawing reissue occurs.")
    bullet(doc,
           "**Technical PM (HQ)** " + EM + " sequence-of-operations review, programming oversight, cross-region "
           "technical quality. The Technical PM is a **technical resource**, not a management-escalation path. "
           "Management and resource concerns escalate through the Regional Manager.")

    subsection(doc, "Cross-pod peers")
    bullet(doc,
           "**Peer Project Managers** in the region " + EM + " cross-pod resource borrowing, crew transfers, "
           "and shared SOP standards are negotiated peer-to-peer at the Foreperson-to-Foreperson level. "
           "Escalation to the Regional Manager only when peer negotiation fails.")

    # === KEY RESPONSIBILITIES ===
    section(doc, "Key Responsibilities")

    subsection(doc, "Post-Award Handoff & Submittal Quality")
    bullet(doc,
           "Own the **post-award handoff meeting** " + EM + " Lead Estimator + Regional Manager + PM define "
           "project scope; the Technologist joins after scope is defined. This handoff replaces the old "
           "unstructured drift between contract award and break-ground.")
    bullet(doc, "Within **14 days (10 business days) of contract award**: Controls Technologist assigned, "
                "job book kicked off, project walk completed with the Lead Foreperson and Technologist.")
    bullet(doc,
           "Sign off on the submittal package before issuance " + EM + " completeness check, scope-vs-spec match, "
           "schedule alignment. The Technologist writes the submittal; the PM owns whether it goes out the door "
           "in shape.")
    bullet(doc,
           "**Procurement of materials** as needed to meet the project schedule and deadlines (e.g., parkade "
           "gas-detection layout and quantity, type of relays, length of temp sensors, and other consumable-type "
           "parts). Consumables sourced day-to-day by the Lead Foreperson sit outside PM procurement scope.")
    bullet(doc,
           "**Bill of materials** confirmed and **coordinated with the Technologist** before any ordering happens "
           "(e.g., CC routers, Optimizer and iSMA controllers, JACE device count, special BACnet gateways). "
           "PMs order to schedule; Technologists own the technical scope of the BOM.")

    subsection(doc, "Pod Execution & Site Delivery")
    bullet(doc,
           "Single accountable person for **schedule and hours efficiency** on each project in the pod. "
           "(Project profitability sits with the Regional Manager and Owner; the PM's focus is running the "
           "job cleanly against schedule and against estimated hours " + EM + " a well-run pod delivers margin "
           "as a downstream consequence, not as a top-of-mind stress point.)")
    bullet(doc, "Weekly schedule status updated; multi-day slips named to the RM before they cascade.")
    bullet(doc, "**Friday 11:00 AM pod schedule lock** met every week, no exceptions absent a named overriding event.")
    bullet(doc,
           "**On-site presence at least once every 1" + EN + "2 months** per active project, with more frequent "
           "visits during commissioning and substantial-completion phases. Not routine on-site management "
           "(that's the Lead Foreperson) " + EM + " but enough presence that the PM is not flying blind when the "
           "client calls.")
    bullet(doc, "Post-project debrief logged with three improvement notes within 14 days of substantial completion.")

    subsection(doc, "Client & GC Coordination")
    bullet(doc, "**Single Genesis face** for the GC, mechanical contractor, and consulting engineer on the project.")
    bullet(doc, "All RFI traffic routed through the PM unless explicitly delegated to the Technologist for a specific technical question.")
    bullet(doc, "All change orders reviewed by the PM before submission to the GC, regardless of who drafted them.")
    bullet(doc,
           "Attend weekly site coordination meetings (or send a briefed delegate); Technologist and Foreperson "
           "attend only on exception. The PM does not pull the Technologist into a 90-minute GC schedule review " +
           EM + " the PM attends, takes notes, returns to the pod with what changed.")

    subsection(doc, "Post-IFC Pricing & Change Management")
    bullet(doc,
           "**All change-order, RFI, and MSI pricing after IFC (Issued for Construction) is the PM's "
           "responsibility.** The Lead Estimator hands off pricing responsibility to the PM at IFC.")
    bullet(doc,
           "**Exception:** if a full drawing set is reissued (major redesign, scope re-baseline), pricing "
           "routes back to the Lead Estimator " + EM + " the PM re-engages after the reissue is priced.")
    bullet(doc,
           "Genesis provides the pricing system and matrix required for the PM to execute this efficiently. "
           "The PM should not be recreating tools each time.")

    subsection(doc, "Safety Administration (Project-Level)")
    bullet(doc,
           "Own **project-level safety administration** " + EM + " ensure toolbox meetings are being run, safety "
           "forms are completed, on-site personnel counts requested by the GC are delivered, and project-specific "
           "safety documentation (special-form requirements, orientations, WCB-mandated forms) is provided to "
           "the Lead Foreperson.")
    bullet(doc,
           "**On-site safety enforcement is the Lead Foreperson's accountability** (PPE, working-at-heights, "
           "stop-work). The PM ensures the paperwork side, information flow, and follow-through happen; the "
           "Foreperson enforces on-site behaviour.")
    bullet(doc,
           "**Optional PM+Safety Officer path:** as with the existing PM+IT hybrid held by another Genesis PM, "
           "select PMs with capacity and interest may hold an expanded safety-officer scope. This is added on "
           "where the individual has the credentials (OFA, CSO) and appetite " + EM + " it is not the default "
           "PM scope.")

    subsection(doc, "Forecast Discipline & Escalation")
    bullet(doc,
           "**Weekly Scorecard** to the Regional Manager " + EM + " **future state.** Formal scorecard cadence "
           "is being implemented as regional operating rhythms mature. Initial cadence is a bi-weekly informal "
           "check-in with the RM.")
    bullet(doc,
           "Contract risk, scope-change patterns, and cross-region conflicts escalated within 48 hours of "
           "identification " + EM + " never quarterly, never via crisis.")
    bullet(doc,
           "Pod-level escalation log maintained; engineering or foreperson concerns named to the RM in the "
           "next 1:1.")
    bullet(doc, "Standing first question to each direct report: " + LDQ + "What do you need from me to get unblocked?" + RDQ)

    # === AUTHORITY MATRIX ===
    section(doc, "Authority Matrix")
    body(doc,
         "The structure and thresholds below reflect the decisions taken at the 2026-07-28 PM JD Review "
         "(Joshua / Derrick / Lance). Trent to confirm on his next visit.")

    auth_rows = [
        ["Day-to-day pod scheduling, crew assignment, daily site decisions",
         "Full",
         "None within pod"],
        ["Post-IFC change orders, RFIs, MSIs " + EM + " pricing",
         "Full",
         "Full drawing reissue " + EM + " back to Lead Estimator"],
        ["Change order acceptance from the GC",
         "Up to **$10,000** per change order",
         "> threshold " + EM + " RM; joint with Lead Estimator on scope-crossing"],
        ["Project materials purchases (procurement to meet schedule)",
         "Up to **$10,000** per single transaction",
         "> threshold " + EM + " RM"],
        ["Project tools (safety tools, power tools, ladders, etc.)",
         "Up to **$1,000** per single transaction",
         "> threshold " + EM + " RM"],
        ["Technologist assignment to the pod",
         "Joint with Technical PM (HQ)",
         "None"],
        ["Hiring within approved pod headcount (Journeyperson, Apprentice)",
         "Recommend to RM",
         "RM approves"],
        ["Termination & disciplinary decisions, pod staff",
         "Joint with RM",
         "All cases consult RM first"],
        ["Subcontractor engagement on pod projects",
         "Within Lead Estimator's pricing/scope framework",
         "Outside framework " + EM + " joint with Lead Estimator"],
        ["Client issue resolution, customer concessions (quick-fix spend)",
         "Up to **$300** per incident",
         "> threshold " + EM + " RM. Not for gift cards or non-essential spend."],
        ["Cross-pod resource borrowing",
         "Joint with peer PM (Foreperson-to-Foreperson negotiation)",
         "Peer conflict unresolved " + EM + " RM"],
        ["Material legal, financial, or reputational exposure",
         "Owner-owned",
         "Immediate notification through RM"],
    ]
    make_table(
        doc,
        ["Decision Area", "PM Authority", "Escalation Trigger"],
        auth_rows,
        col_widths_in=[3.0, 2.0, 1.7],
    )

    # === SUCCESS METRICS ===
    section(doc, "Success Metrics")
    body(doc,
         "The PM is measured on the metrics below. Formal weekly Scorecard reporting is a **future-state "
         "cadence** that will be implemented as regional operating rhythms mature " + EM + " Day-1 rhythm is a "
         "bi-weekly informal check-in with the RM against these measures.")
    bullet(doc, "Submittal-package completeness on time " + EM + " target 100%.")
    bullet(doc, "Controls Technologist assigned within **10 business days** of contract award " + EM + " target ≥ 95%.")
    bullet(doc, "Post-award handoff meeting completed within **5 business days** of contract award " + EM + " target 100%.")
    bullet(doc, "Weekly pod schedule lock met by Friday 11:00 AM " + EM + " target Y each week.")
    bullet(doc, "Hours efficiency vs. estimate, by phase (rough-in · equipment · startup) " + EM + " tracked; deviation named to RM before month-end.")
    bullet(doc,
           "**Open RFIs > 10 business days " + EM + " target < 5.** PM touches base with the GC / mechanical "
           "contractor on a biweekly cadence on Genesis's open RFIs to prevent lingering items.")
    bullet(doc, "Cross-pod borrow requests resolved Foreperson-to-Foreperson " + EM + " target ≥ 75%.")
    bullet(doc, "Site visit cadence " + EM + " at least once every 1" + EN + "2 months per active project.")
    bullet(doc, "Post-IFC change/RFI/MSI pricing turnaround " + EM + " target within 5 business days of receipt.")
    bullet(doc, "Post-project debrief logged with 3 improvement notes within 14 days of substantial completion " + EM + " target 100%.")

    # === QUALIFICATIONS ===
    section(doc, "Qualifications & Experience")

    subsection(doc, "Required")
    bullet(doc, "Minimum 5 years in controls, BMS, mechanical trades, or a directly-related construction discipline " +
                EM + " with at least 2 years in a supervisory, foreperson, or coordination role.")
    bullet(doc, "Ability to read a controls drawing set and identify gaps, errors, and design ambiguities before they land on site.")
    bullet(doc, "Working knowledge of BC electrical and building codes, HVAC systems, and building automation fundamentals.")
    bullet(doc, "Post-IFC change-order pricing experience (or demonstrable ability to learn a pricing matrix and operate it independently).")
    bullet(doc, "Excellent written and verbal communication " + EM + " able to translate between field, engineering, and client/GC audiences.")
    bullet(doc, "Comfort with Microsoft Office suite and project-management platforms (SiteMax, Procore, Sage, or equivalent).")
    bullet(doc, "Valid BC driver's license and access to reliable transportation.")

    subsection(doc, "Preferred")
    bullet(doc, "Journeyperson Electrician certification, controls-trade credential, or equivalent hands-on field background.")
    bullet(doc, "Post-secondary in construction management, engineering, or a related field.")
    bullet(doc, "Prior estimating exposure " + EM + " particularly around change-order pricing and submittal review.")
    bullet(doc, "Safety credentials (OFA Level 1+, WHMIS, Fall Protection, Working at Heights). CSO or equivalent is a bonus for the optional PM+Safety Officer path.")
    bullet(doc, "OSHA-equivalent safety training or CSA-based construction safety certifications.")

    # === BEHAVIOURAL COMPETENCIES ===
    section(doc, "Behavioural Competencies")
    body(doc, "These behaviours are expected in role and form the spine of every coaching 1:1.")
    comp_rows = [
        ["**Owns the outcome, not the activity**",
         "Schedule slips; the PM has the recovery plan in the next check-in with the RM and the conversation "
         "moves to options. The pod runs the Friday 11:00 lock whether or not the PM is in the building.",
         LDQ + "I'm waiting on the GC." + RDQ + " " + LDQ + "The engineer didn't get back to me." + RDQ +
         " Names problems without naming what the PM is doing about them."],
        ["**Coaches the Foreperson and Technologist in their lanes**",
         "Walks the Foreperson through a Sunday-night crew decision instead of solving it. Lets the "
         "Technologist own design choices; challenges them only on schedule and submittal alignment.",
         LDQ + "It's faster if I just do it." + RDQ + " Pulls design or field decisions into the PM seat. The "
         "pod stops growing the people in it."],
        ["**Prices post-IFC change quickly and cleanly**",
         "MSI arrives Monday; priced and back to the GC by Friday. Uses the Genesis pricing matrix without "
         "recreating it. Loops in the Estimator only for reissue-level scope changes.",
         "Sits on change-order pricing. Waits for the Estimator to do it. " + LDQ + "I need Trevor to look at "
         "this." + RDQ + " when the tools to price it are already available."],
        ["**Forecasts up the chain proactively**",
         "Sees a change-order pattern after two incidents and names it to the RM before incident three lands "
         "on schedule. Brings recommendations, not open questions.",
         "Sits on a slipping schedule until it is too late to recover. Walks into the check-in with " + LDQ +
         "I have a few things to flag" + RDQ + " " + EM + " but no plan."],
        ["**Names the hard conversation early**",
         "Foreperson performance issue surfaced with the RM with a path forward. Client-relationship sourness "
         "flagged before it shows up in the next change-order fight.",
         "Lets the perception or conflict run for weeks. Calls a meeting *about* the issue without ever naming it."],
        ["**Escalates up, not sideways**",
         "Resource conflict goes to the RM after PM-to-PM negotiation fails. Technical question goes to the "
         "Technical PM (HQ). Management concern goes to the RM, not the Technologist.",
         "Escalates management problems sideways to a peer PM or to the Technologist."],
        ["**Calm under operational pressure**",
         "Commissioning emergency lands at 4:00 PM on a Friday; the pod sees the same demeanor as on a normal "
         "Tuesday morning.",
         "Visible reactivity. Pulls everyone into firefighting by tone. The pod's worst day starts in the PM's voice."],
        ["**Trade-fluent, not desk-only**",
         "Reads the drawing set. Spots what's missing. Priced a change last week without asking for help. "
         "Walked the site three weeks ago; knows what stage the building is at.",
         "Waits for the field to bring problems into the office. Loses context because the PM hasn't been on "
         "site in six months. Can't price a small change without escalating."],
    ]
    make_table(
        doc,
        ["Competency", "Looks Like", "Does Not Look Like"],
        comp_rows,
        col_widths_in=[1.9, 2.4, 2.4],
    )

    # === WORK ENVIRONMENT & TRAVEL ===
    section(doc, "Work Environment & Travel")
    bullet(doc, "Split between office and jobsite. Not a desk-only role; not a full-time on-site role.")
    bullet(doc, "Expected on-site cadence: at least once every 1" + EN + "2 months per active project, with heavier "
                "presence during commissioning and substantial-completion phases.")
    bullet(doc, "Weekly 1:1 with the Regional Manager. Bi-weekly informal check-in on Scorecard metrics until "
                "formal Scorecard cadence rolls out.")
    bullet(doc, "Occasional travel to Kelowna HQ for leadership reviews and to other Genesis regional offices as "
                "the company expands.")

    # === GROWTH PATHWAY ===
    section(doc, "Growth Pathway")
    body(doc,
         "The Project Manager sits at the core of Genesis's operational leadership pipeline. Strong performance "
         "leads to Senior PM scope (multi-pod oversight), Regional Manager candidacy, or specialized paths "
         "(Technical PM, Estimating leadership, PM + Safety Officer hybrid). This role's success shapes the "
         "operating standards that Genesis carries into Alberta and beyond " + EM + " the way the PM runs a "
         "project today is the prototype for how projects run at $25M revenue.")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    return OUT_PATH


if __name__ == "__main__":
    p = build()
    print(f"Wrote: {p}")
