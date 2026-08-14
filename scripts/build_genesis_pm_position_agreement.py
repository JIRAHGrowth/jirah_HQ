"""
Build the v3 Project Manager Position Agreement as a DOCX,
using the canonical Genesis format (Calibri, dark-header tables,
plain Word style — mirrors Derrick / RM-MV exemplars).

Source content: Project-Manager-Position-Agreement-v2.html
(Old Deliverables), with structure aligned to EOS-style Position
Agreement (5 Roles + GWC + Scorecard + Authority + Cadence +
Competencies + What It Is Not + Signature).

Output:
  [Genesis]/07 - Deliverables/Drafts/Project-Manager-Position-Agreement-v3.docx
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
OUT_PATH = OUT_DIR / "Project-Manager-Position-Agreement-v3.docx"
assert_no_legacy_segment(OUT_PATH)


EM = "—"
EN = "–"
LDQ = "“"
RDQ = "”"


# ---------------- formatting helpers ----------------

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


def title(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(18)


def subtitle(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.italic = True
    r.font.name = "Calibri"
    r.font.size = Pt(11)
    r.font.color.rgb = RGBColor(0x59, 0x59, 0x59)


def section(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text.upper())
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(12)


def subsection(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(text)
    r.bold = True
    r.font.name = "Calibri"
    r.font.size = Pt(11)


def body(doc: Document, text: str, justify: bool = True) -> None:
    p = doc.add_paragraph()
    if justify:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    _add_runs(p, text)


def bullet(doc: Document, text: str) -> None:
    p = doc.add_paragraph(style="List Bullet")
    _add_runs(p, text)


def _add_runs(paragraph, text: str) -> None:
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


def make_table(doc: Document, headers: list[str], rows: list[list[str]],
               col_widths_in: list[float] | None = None) -> None:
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


def signature_block(doc: Document, role_label: str, printed_name: str = "") -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("_" * 40 + "        " + "_" * 30 + "        " + "_" * 14)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)

    p2 = doc.add_paragraph()
    p2.paragraph_format.space_after = Pt(0)
    for label, gap in [
        (role_label, "        "),
        (printed_name if printed_name else "Printed Name", "        "),
        ("Date", ""),
    ]:
        rr = p2.add_run(label + gap)
        rr.bold = True
        rr.font.name = "Calibri"
        rr.font.size = Pt(9.5)


# ---------------- build doc ----------------

def build() -> Path:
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

    # === TITLE ===
    title(doc, f"PROJECT MANAGER {EM} POSITION AGREEMENT")
    subtitle(doc, "Genesis Building Controls Ltd.  |  Operational Leadership Track  |  v3")

    # === PURPOSE & SCOPE ===
    section(doc, "Purpose & Scope")
    body(doc,
         "This Position Agreement defines the accountabilities, success metrics, authority, and "
         "operating standards for the Project Manager seat at Genesis Building Controls. It is "
         "reviewed during the interview process and signed as part of role acceptance. It is "
         "revisited annually at the October performance review and at any material change to the "
         "seat's scope or authority.")
    body(doc,
         "The Project Manager is Genesis's primary operational seat. As the firm scales toward its "
         "$25M revenue horizon, this seat multiplies across regions and tiers into Senior PM as pod "
         "load grows. The accountabilities below are written to hold across that arc " + EM + " the "
         "same five Roles, Scorecard, and authority structure apply whether a PM is running one pod "
         "today or three pods in a future Alberta office.")

    # === ROLE SNAPSHOT ===
    section(doc, "Role Snapshot")
    body(doc, "**Reports to:** Regional Manager (or Owner, where no RM yet).", justify=False)
    body(doc, "**Pod scope:** 1" + EN + "3 active projects  ·  ~8" + EN + "12 FTE.", justify=False)
    body(doc, "**Location:** Kelowna  ·  Metro Vancouver  ·  Alberta (future).", justify=False)
    body(doc, "**Status:** Full-time, salaried.", justify=False)

    # === REPORTING & RELATIONSHIPS ===
    section(doc, "Reporting & Relationships")

    subsection(doc, "Reports to")
    bullet(doc,
           "**Regional Manager** where one is in place (Metro Vancouver). Where no Regional Manager "
           "exists yet (Kelowna, the Alberta launch), the PM reports directly to the Owner until a "
           "Regional Manager is appointed for that region.")

    subsection(doc, "Direct reports " + EM + " within the pod")
    bullet(doc,
           "**Lead Foreperson** " + EM + " operational authority within the pod. The Foreperson owns "
           "site execution; the PM holds the Foreperson accountable for the schedule, the crew, and safety.")
    bullet(doc,
           "**Controls Electricians** (Journeypersons and Apprentices) " + EM + " assigned to the pod "
           "through the Foreperson. The PM does not schedule electricians directly; assignments and "
           "day-to-day direction flow through the Foreperson.")
    bullet(doc,
           "**Controls Technologist** " + EM + " partnered, not directed. The Technologist's technical "
           "authority on design and programming sits inside their own lane. The PM holds them "
           "accountable for design completeness, submittal accuracy, and schedule alignment " + EM +
           " not for the technical approach itself.")

    subsection(doc, "Headquarters peer functions (Kelowna-based; do not report through this role)")
    bullet(doc,
           "**Office Manager** " + EM + " finance, A/P and A/R, payroll, group benefits, HR administration.")
    bullet(doc,
           "**Lead Estimator** " + EM + " pre-award estimating, subcontractor scope, bid review. The "
           "PM participates in the 30-minute pre-bid estimate review with the Estimator and "
           "Technologist; the PM does not own the estimate.")
    bullet(doc,
           "**Technical Project Manager (HQ)** " + EM + " sequence-of-operations review, programming "
           "oversight, cross-region technical quality. The Technical PM is a technical resource to "
           "the regional PM, not an escalation path for management decisions. Management and "
           "resource concerns escalate through the Regional Manager.")

    subsection(doc, "Cross-pod peers")
    bullet(doc,
           "**Peer Project Managers** in the region " + EM + " cross-pod resource borrowing, crew "
           "transfers, and shared SOP standards are negotiated peer-to-peer. The escalation path is "
           "to the Regional Manager only when peer-to-peer negotiation fails.")

    # === THE FIVE ROLES ===
    section(doc, "The Five Roles (Position Accountabilities)")
    body(doc,
         "This seat is defined by five accountabilities. These are what the PM owns and is judged "
         "on. Tasks live underneath; they do not appear here.")

    # Role 1
    subsection(doc, "1. Pod outcomes end-to-end " + EM + " margin, schedule, client retention")
    body(doc,
         "The PM is the single accountable person for each project in their pod hitting margin and "
         "schedule, and for the client wanting to work with Genesis again. Not " + LDQ + "manages" + RDQ +
         " " + EM + " owns the outcome. When margin slips, the PM names it and brings the recovery "
         "plan. When a schedule moves, the PM reframes the impact and brings the options.")
    body(doc, "**Looks like:**", justify=False)
    bullet(doc, "Pod margin reviewed weekly against estimate by phase (rough-in · equipment · startup).")
    bullet(doc, "Schedule status updated weekly; multi-day slips named to the RM before they cascade.")
    bullet(doc, "Client touchpoints owned end-to-end " + EM + " kickoff, mid-job check-ins, commissioning handoff.")
    bullet(doc, "Post-project debrief logged with three improvement notes within 14 days of substantial completion.")

    # Role 2
    subsection(doc, "2. Single external face for the GC, mechanical contractor, and consulting engineer")
    body(doc,
         "The PM is the Genesis contact the GC and mechanical contractor call. The Technologist and "
         "Foreperson are informed-not-involved on routine client communication. The PM does not pull "
         "the Technologist into a 90-minute GC schedule review " + EM + " the PM attends, takes "
         "notes, returns to the pod with what changed.")
    body(doc, "**Looks like:**", justify=False)
    bullet(doc, "All RFI traffic flows through the PM unless explicitly delegated to the Technologist for a specific question.")
    bullet(doc, "Change orders are reviewed by the PM before submission to the GC, regardless of who drafted them.")
    bullet(doc, "The PM attends weekly site coordination meetings (or sends a briefed delegate); Technologist and Foreperson attend only on exception.")
    bullet(doc, "The PM names the client-side personalities and working dynamic in their weekly 1:1 with the RM.")

    # Role 3
    subsection(doc, "3. Pod-level resource allocation and cross-pod borrow conflict resolution")
    body(doc,
         "Within the pod, the PM decides who works where. Outside the pod, the PM resolves resource "
         "borrows with peer PMs before they escalate " + EM + " Foreperson-to-Foreperson, never PM-"
         "grabs-someone-else's-apprentice. The PM is also accountable for the pod's schedule lock "
         "on Friday morning for the following week.")
    body(doc, "**Looks like:**", justify=False)
    bullet(doc, "Friday 11:00 AM pod schedule lock met every week, no exceptions absent a named overriding event.")
    bullet(doc, "Cross-pod borrow requests handled by PMs before Sunday night, in writing.")
    bullet(doc, "Apprentice and journeyperson assignments visible to the Foreperson; no PM-direct-to-apprentice scheduling.")
    bullet(doc, "Pod manning plan reviewed against the project schedule at each Friday lock.")

    # Role 4
    subsection(doc, "4. Submittal-quality gate " + EM + " award → break-ground design phase")
    body(doc,
         "The phase between contract award and break-ground is where end-of-project chaos is built "
         "or prevented. The PM owns this gate. Within five business days of contract award, the PM "
         "has named the assigned Technologist, kicked off the job-book design, walked the project "
         "scope with the Foreperson, and confirmed the submittal package is on a path to be complete "
         "and accurate. The PM does not write the submittal " + EM + " the Technologist does " + EM +
         " but the PM owns whether the submittal package goes out the door in shape.")
    body(doc, "**Looks like:**", justify=False)
    bullet(doc, "Controls Technologist assigned within 5 business days of contract award.")
    bullet(doc, "Job book locked within the target window agreed with the Technologist at kickoff.")
    bullet(doc, "Submittal package signed off by the PM before issuance " + EM + " completeness check, scope-vs-spec match, schedule alignment.")
    bullet(doc, "Pre-kickoff project walk with Foreperson and Technologist completed before crew mobilization.")
    bullet(doc, "Bill of materials confirmed by the Technologist before any ordering happens.")

    # Role 5
    subsection(doc, "5. Forecast discipline and clean escalation")
    body(doc,
         "The PM produces a weekly pod Scorecard for the Regional Manager (or Owner where no RM). "
         "The PM does not absorb engineering or foreperson problems silently. Contract risk, capital "
         "spend, and cross-region conflicts are escalated up the chain through the RM, then to the "
         "Owner " + EM + " never absorbed sideways, never left to surface in a crisis. This is the "
         "role that prevents the PM seat from becoming the next bottleneck, and it is the most "
         "easily missed because absorbing problems feels heroic in the moment.")
    body(doc, "**Looks like:**", justify=False)
    bullet(doc, "Weekly Scorecard delivered to the RM by Monday end-of-day.")
    bullet(doc, "Contract risk, scope-change patterns, and capital spend escalated within 48 hours of identification " + EM + " never quarterly, never via crisis.")
    bullet(doc, "Pod-level escalation log maintained; engineering or foreperson concerns named to the RM in the next 1:1.")
    bullet(doc, "The standing first question to each direct report: " + LDQ + "What do you need from me to get unblocked?" + RDQ)

    # === WEEKLY SCORECARD ===
    section(doc, "Weekly Scorecard")
    body(doc,
         "Seven metrics, reviewed weekly, that the PM controls. Lagging financials and quarterly "
         "KPIs are NOT on this Scorecard " + EM + " they live on the company Scorecard. A trend on "
         "any single metric " + EM + " not a single miss " + EM + " is the signal worth a coaching conversation.")

    sc_rows = [
        ["01", "**Submittal-package completeness on time**",
         "% of submittals fully assembled, accuracy-checked, and issued by target date.",
         "100%"],
        ["02", "**Technologist assigned within 5 business days of award**",
         "Cycle time from contract award to Technologist named on the job book.",
         "≥ 95% within 5 days"],
        ["03", "**Active pods within margin target %**",
         "Rolling pod-margin variance vs. estimate, by phase (rough-in · equipment · startup).",
         "All pods within ±[X]%"],
        ["04", "**Open RFIs > 48 hours old**",
         "Count of RFIs sitting unanswered for more than 48 hours.",
         "< 3"],
        ["05", "**Cross-pod borrow requests resolved Foreperson-to-Foreperson**",
         "% of cross-pod borrow requests handled at the Foreperson level without PM intervention.",
         "≥ 75%"],
        ["06", "**Weekly schedule lock met by Friday 11:00 AM**",
         "Did the pod hit the Friday 11:00 AM schedule lock for the following week? Binary Y/N.",
         "Y"],
        ["07", "**Pod scorecard delivered to RM by Monday EOD**",
         "Was the weekly Scorecard delivered to the Regional Manager on time? Binary Y/N.",
         "Y"],
    ]
    make_table(
        doc,
        ["#", "Metric", "Definition", "Target"],
        sc_rows,
        col_widths_in=[0.4, 1.9, 3.2, 1.2],
    )

    # === FIT TEST ===
    section(doc, "Fit Test " + EM + " Get It, Want It, Capacity")
    body(doc,
         "Three short questions, used in hiring, in performance conversations, and in the annual "
         "role-confirmation review. The questions are simple. The discipline is in answering them honestly.")

    gwc_rows = [
        ["**Get it**",
         "Do they understand the role, the work, and the culture?",
         "Can they read a controls drawing set and spot what's missing? Can they call BS on a bad "
         "change order before it lands in margin? Can they sit in a GC meeting and own the room "
         "without bluffing? **Interview test:** walk the candidate through a real Genesis bid "
         "package with three deliberate errors. They have 20 minutes. Where do they look first? "
         "What do they catch?"],
        ["**Want it**",
         "Do they actually want this seat, long-term, on their own steam?",
         "Many strong technologists get promoted to PM and discover they hate the people-and-"
         "process work. They want to be back at the bench solving controls problems. **Interview "
         "question:** " + LDQ + "Tell me about the last project where you spent 80% of your time "
         "coordinating people, not doing the work yourself. Was that energizing or draining?" + RDQ +
         " Listen for the answer behind the answer."],
        ["**Capacity**",
         "Do they have the time, skill, and emotional bandwidth to do this seat at the next level we need?",
         "Holding 1" + EN + "3 jobs at once without losing detail; handling GC-side pressure "
         "without absorbing it; growing into Senior PM scope over three to five years. **Probe:** "
         "has the candidate already done this volume cleanly elsewhere? Have they led people who "
         "outrank them in technical skill? Do they have the calendar discipline to run the weekly "
         "Scorecard without prompting?"],
    ]
    make_table(
        doc,
        ["Test", "Standard question", "What it looks like at Genesis"],
        gwc_rows,
        col_widths_in=[0.9, 2.0, 3.8],
    )

    # === AUTHORITY MATRIX ===
    section(doc, "Authority Matrix")
    body(doc,
         "The structure below is locked. Numerical thresholds (marked $[X]) will be confirmed with "
         "the Owner and entered within 14 days of role acceptance. The structure is the load-bearing "
         "element; the numbers are the live variable.")

    auth_rows = [
        ["Day-to-day pod scheduling, crew assignment, daily site decisions",
         "Full",
         "None within pod"],
        ["Operational purchases (parts, tools, consumables for the pod)",
         "Up to $[X] per single transaction",
         "> threshold → RM (or Owner where no RM)"],
        ["Change order acceptance from the GC",
         "Up to $[X] per change order",
         "> threshold → RM, joint with Lead Estimator"],
        ["Technologist assignment to the pod",
         "Joint with Technical PM (HQ)",
         "None"],
        ["Hiring within approved pod headcount (Journeyperson, Apprentice)",
         "Recommend to RM",
         "RM approves"],
        ["New roles outside the approved plan",
         "Recommend through RM",
         "Owner-owned"],
        ["Termination & disciplinary decisions, pod staff",
         "Joint with RM",
         "All cases consult RM first"],
        ["Project commitments / contract authority (new project signature)",
         "Joint with RM",
         "Always RM countersignature"],
        ["Subcontractor engagement on pod projects",
         "Within Lead Estimator's pricing/scope framework",
         "Outside framework → joint with Lead Estimator"],
        ["Client issue resolution, customer concessions",
         "Up to $[X] per incident",
         "> threshold → RM"],
        ["Cross-pod resource borrowing",
         "Joint with peer PM",
         "Conflict not resolved peer-to-peer → escalate to RM"],
        ["Bid strategy, go/no-go on new opportunities",
         "Recommend to Lead Estimator + RM",
         "Owner-owned, joint decision"],
        ["Pricing changes, service packaging, commercial policy",
         "Owner-owned",
         "All"],
        ["Vehicle purchases, office leases, major capital",
         "Owner-owned",
         "All"],
        ["Material legal, financial, or reputational exposure",
         "Owner-owned",
         "Immediate notification through RM"],
    ]
    make_table(
        doc,
        ["Decision area", "PM authority", "Escalation trigger"],
        auth_rows,
        col_widths_in=[2.9, 2.0, 1.8],
    )

    # === PERFORMANCE REVIEW & CADENCE ===
    section(doc, "Performance Review & Cadence")
    bullet(doc, "**Weekly 1:1 with the Regional Manager** (or Owner where no RM) " + EM + " 30 minutes, recurring, Scorecard-anchored.")
    bullet(doc, "**Monthly pod performance review** " + EM + " PM presents pod-level performance to the RM, including margin trend, schedule adherence, and team development notes.")
    bullet(doc, "**Quarterly regional leadership offsite** " + EM + " full regional leadership team in one room.")
    bullet(doc, "**30-day check-in** for new PMs (internal promotion or external hire) " + EM + " RM and PM review onboarding progress and immediate-priorities calibration.")
    bullet(doc, "**90-day formal performance touchpoint** " + EM + " Scorecard performance reviewed; pod load and authority thresholds calibrated.")
    bullet(doc, "**Annual performance review every October** " + EM + " against the full Scorecard, the Fit Test (Get It · Want It · Capacity), and the Behavioural Competencies below.")

    # === BEHAVIOURAL COMPETENCIES ===
    section(doc, "Behavioural Competencies")
    body(doc, "These behaviours are expected in role and form the spine of every coaching 1:1.")

    comp_rows = [
        ["**Owns the outcome, not the activity**",
         "Pod margin slips; the PM has the recovery plan in the next 1:1 with the RM and the "
         "conversation moves to options. The pod runs the schedule lock every Friday whether or not "
         "the PM is in the building.",
         LDQ + "I'm waiting on the GC." + RDQ + " " + LDQ + "The engineer didn't get back to me." +
         RDQ + " Names problems without naming what the PM is doing about them."],
        ["**Coaches the Foreperson and Technologist in their lanes**",
         "Walks the Foreperson through a Sunday-night crew decision instead of solving it. Lets the "
         "Technologist own design choices and challenges them only on schedule alignment.",
         LDQ + "It's faster if I just do it." + RDQ + " Pulls design or field decisions into the PM "
         "seat. The pod stops growing the people in it."],
        ["**Forecasts up the chain proactively**",
         "Sees a change-order pattern after two incidents and names it to the RM before incident "
         "three lands in margin. Brings recommendations, not open questions.",
         "Sits on a slipping schedule until it is too late to recover. Walks into the weekly 1:1 "
         "with " + LDQ + "I have a few things to flag…" + RDQ],
        ["**Names the hard conversation early**",
         "Foreperson performance issue surfaced in the next 1:1 with the RM with a path. Client-"
         "relationship sourness flagged before it shows up in the next change-order fight.",
         "Lets the perception or the conflict run for weeks. Calls a meeting *about* the issue "
         "without ever naming it."],
        ["**Escalates up, not sideways**",
         "Resource conflict goes to the RM after PM-to-PM negotiation fails. Technical question "
         "goes to the Technical PM (HQ). The two paths are distinct and named.",
         "Escalates management problems sideways to a peer in another office or to the Technologist."],
        ["**Calm under operational pressure**",
         "Commissioning emergency lands at 4:00 PM on a Friday; the pod sees the same demeanor as "
         "on a normal Tuesday morning.",
         "Visible reactivity. Pulls everyone into firefighting by tone. The pod's worst day starts "
         "in the PM's voice."],
        ["**Protects pod capacity**",
         "Says no to commitment dates that would force unsustainable overtime. Refuses to absorb "
         "new scope without renegotiating the rest.",
         "Absorbs every additional ask. " + LDQ + "We'll figure it out." + RDQ + " The pod runs hot "
         "and people burn out."],
        ["**Builds operating cadence**",
         "Standing meetings actually run on the calendar. The Friday schedule lock is hit every "
         "week. Tomorrow's plan is visible by Friday afternoon.",
         "Reactive scheduling. Fires drive the day. Standing meetings get skipped when " + LDQ +
         "things are busy." + RDQ],
    ]
    make_table(
        doc,
        ["Competency", "Looks like", "Does not look like"],
        comp_rows,
        col_widths_in=[1.9, 2.4, 2.4],
    )

    # === WHAT THIS ROLE IS NOT ===
    section(doc, "What This Role Is Not")
    body(doc, "Genesis's success in scaling depends on clear lanes. The PM is not:")
    bullet(doc,
           "**The technical authority on controls design or programming.** The Controls Technologist "
           "owns design and programming within their own lane.")
    bullet(doc,
           "**The on-site lead.** The Lead Foreperson owns site execution, day-to-day crew "
           "direction, and safety stop-work authority.")
    bullet(doc,
           "**The estimator.** Pre-award estimating and pricing live with the Lead Estimator and "
           "the Estimating team. The PM participates in the 30-minute pre-bid estimate review but "
           "does not own the estimate.")
    bullet(doc,
           "**The IT or operating-system champion.** The IT Coordinator role holds that lane in "
           "partnership with the external IT provider.")
    bullet(doc,
           "**A service dispatcher or service-route holder.** Service work is dispatched through "
           "the Service track. The PM is involved only when warranty or service issues require pod "
           "coordination.")
    bullet(doc,
           "**The escalation absorber.** When problems are not being solved at the right level, "
           "the PM names that fact to the Regional Manager rather than personally absorbing the work.")

    # === SIGNATURE & ACCEPTANCE ===
    section(doc, "Signature & Acceptance")
    body(doc,
         "By signing below, the incumbent accepts the accountabilities, success metrics, authority, "
         "and operating standards defined in this Position Agreement. The Owner countersigns on "
         "behalf of Genesis Building Controls Ltd. This Agreement supersedes any prior verbal or "
         "written role descriptions for the Project Manager seat and is revisited annually at the "
         "October performance review.")

    signature_block(doc, "Project Manager (Signature)")
    signature_block(doc, "Owner — Genesis Building Controls Ltd. (Signature)",
                    printed_name="Trent Novakowski")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    return OUT_PATH


if __name__ == "__main__":
    p = build()
    print(f"Wrote: {p}")
