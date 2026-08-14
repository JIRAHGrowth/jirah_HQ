"""
Build the v1 Service & Warranty Coordinator Job Description as a DOCX
in Genesis canonical format (mirrors Regional-Manager-Metro-Vancouver.docx
exemplar). This is the role-level JD (posting-ready, candidate-facing) —
distinct from prior Nathan-specific offer/proposal letters in Old Deliverables.

Source: 2026-07-21 Service & Warranty call (Joshua / Derrick):
  - Reports to Regional Manager (Derrick), not Trent
  - Nathan sells the free assessment; Service Technician (Hayden) delivers it
    with Derrick/Charles ride-along in the ramp period
  - Nathan writes proposals himself using existing Excel matrix; RM QAs first several
  - Scheduling direct with Hayden; through RM for Mike (technician) initially
  - Phase 1 metric: contact 100% of Genesis database (~125+ businesses) in months 1–3
  - Phase 2 metric: defined post Phase 1 conversion data
  - Layer distinctions: PM (preventative, remote+quarterly) / Service (repair)
    / Warranty (contract trigger) / Retrofit (sales upgrade play)
  - Distributor relationships: Honeywell (Dan Bryan / Canada Controls), Johnson, Delta
  - Discount authority: 10% PM-signed baseline is standard; 5% additional = SWC,
    5–10% = RM, >10% = Owner
  - Multi-year >60mo stays Owner sign-off

Output:
  [Genesis]/07 - Deliverables/Drafts/Service-Warranty-Coordinator-Job-Description-v1.docx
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
OUT_PATH = OUT_DIR / "Service-Warranty-Coordinator-Job-Description-v1.docx"
assert_no_legacy_segment(OUT_PATH)


EM = "—"
EN = "–"
LDQ = "“"
RDQ = "”"


# ---------------- formatting helpers ----------------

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
    title(doc, "SERVICE & WARRANTY COORDINATOR")
    subtitle(doc, "Genesis Controls  |  Service Growth Track  |  v1")

    # === ABOUT THE ROLE ===
    section(doc, "About the Role")
    body(doc,
         "The Service & Warranty Coordinator is Genesis's dedicated front door for service opportunities, "
         "warranty-to-service conversion, and existing-client account development. As Genesis scales from a "
         "primarily new-construction contractor into a full service business, this seat carries responsibility "
         "for building the recurring service revenue stream that stabilizes the firm's financial base and "
         "deepens long-term client relationships.")
    body(doc,
         "The role is fundamentally a **coordination and sales role**, not a technical assessment role. The "
         "Coordinator sells the free site assessment, coordinates the Service Technician who delivers it, writes "
         "the resulting service proposals using Genesis's existing pricing matrix, and manages the client "
         "relationship end-to-end. On-site technical assessment is executed by the Service Technician, with "
         "Regional Manager or senior technologist support in the early rollout phase.")
    body(doc,
         "As the service business grows across Metro Vancouver, the Okanagan, and (eventually) Alberta, this "
         "seat is the prototype for future Service Coordinators in other regions " + EM + " with a clear "
         "pathway to Service Manager scope overseeing multiple regional Coordinators.")

    # === ABOUT GENESIS CONTROLS ===
    section(doc, "About Genesis Controls")
    body(doc,
         "Founded in 2013 inside a large electrical contracting firm and operating as an independent entity "
         "since 2017, Genesis Controls is one of British Columbia's fastest-growing controls and building "
         "integration companies. With expansion active in Metro Vancouver and Washington State and Alberta on "
         "the near horizon, Genesis serves hi-rise, commercial, institutional, residential, industrial, and "
         "healthcare clients. The firm's growth has been built on long relationships with general contractors, "
         "consulting engineers, and building owners across BC.")

    # === CORE VALUES ===
    section(doc, "Core Values")
    body(doc,
         "Outstanding customer service through professional excellence, guaranteed workmanship, innovative "
         "technology, competitive pricing, and efficient scheduling " + EM + " held to the highest standards "
         "of safety and environmental protection. Integrity, dedication, and ethical practice with clients, "
         "suppliers, and staff.")

    # === REPORTING & RELATIONSHIPS ===
    section(doc, "Reporting & Relationships")
    body(doc, "**Reports to:** Regional Manager " + EM + " Metro Vancouver.", justify=False)
    body(doc, "**Direct reports:** None initially. As the service business grows across regions, this seat "
              "is on-track to oversee Service Coordinators in the Okanagan and Alberta.", justify=False)

    subsection(doc, "Key operating partners")
    bullet(doc,
           "**Service Technician** (Hayden " + EM + " Metro Vancouver; Jack " + EM + " Kelowna) " + EM + " "
           "executes on-site assessments, quarterly preventative-maintenance visits, and service dispatch. The "
           "Coordinator schedules **directly** with the Service Technician after a sale is made.")
    bullet(doc,
           "**Regional Manager** " + EM + " first-response route for scheduling questions involving Controls "
           "Technicians (e.g., Mike), for technical scoping input on complex assessments, and for QA on the "
           "Coordinator's first several proposals.")
    bullet(doc,
           "**Project Manager (Charles) or Regional Manager** " + EM + " rides along with the Service "
           "Technician for the first several site assessments to transfer knowledge; this ride-along role "
           "fades as the Service Technician builds independent capability.")
    bullet(doc,
           "**Lead Estimator (Trevor)** " + EM + " consulted only for retrofit proposals that cross into "
           "new-construction scope. Day-to-day service pricing sits with the Coordinator using the existing "
           "Genesis service-pricing matrix.")
    bullet(doc,
           "**Office Manager (Tanya)** " + EM + " finance, A/R, invoicing, client-data management. Source of "
           "truth for the client database that this role works from.")
    bullet(doc,
           "**Owner (Trent Novakowski)** " + EM + " approves multi-year contracts beyond 60 months and "
           "discounts beyond Regional Manager authority.")

    subsection(doc, "External partners")
    bullet(doc,
           "**Distributor / manufacturer reps** " + EM + " Honeywell (Dan Bryan at Canada Controls), Johnson "
           "Controls, and Delta representatives. Regular touch signals to distributors that Genesis is "
           "expanding its service business and welcomes referrals.")

    # === KEY RESPONSIBILITIES ===
    section(doc, "Key Responsibilities")

    subsection(doc, "Warranty-to-Service Conversion")
    bullet(doc, "Contact every warranty-completing client no later than 60 days before warranty expiry.")
    bullet(doc, "Sell the free site assessment as the on-ramp to a preventative-maintenance agreement.")
    bullet(doc, "Write and issue the preventative-maintenance agreement proposal.")
    bullet(doc, "Achieve 100% contact rate with warranty-completing clients.")

    subsection(doc, "Existing Client Expansion")
    bullet(doc,
           "**Phase 1 (Months 1" + EN + "3):** Contact every client in the Genesis database " + EM + " full pass "
           "across ~125+ businesses. This is the role's non-negotiable priority for the first quarter, in place "
           "of a per-week outbound quota.")
    bullet(doc, "Identify retrofit / upgrade opportunities on existing client sites; propose upgrade scope; "
                "coordinate with the Lead Estimator if scope crosses into new-construction territory.")
    bullet(doc, "Track PM (preventative-maintenance) contract renewals; touch every renewal client within 60 "
                "days of renewal.")
    bullet(doc, "Maintain post-project client contact for clients who did not initially sign a PM agreement " +
                EM + " re-approach at 6, 12, and 24 months post-substantial-completion.")

    subsection(doc, "New Client Development")
    bullet(doc, "Outbound outreach " + EM + " calls, emails, and (Nathan's strength) in-person door-knocking " +
                EM + " to property managers, mechanical contractors, and building owners in the region.")
    bullet(doc, "Distributor and manufacturer relationships " + EM + " quarterly touch minimum with Honeywell "
                "(Dan Bryan at Canada Controls), Johnson Controls, and Delta reps.")
    bullet(doc, "Attend regional industry events with the Regional Manager (MCA, BOMA, property-manager "
                "associations, similar).")

    subsection(doc, "Proposal Writing & Estimating")
    bullet(doc,
           "Own proposal writing for all service, PM, and retrofit contracts using the existing Genesis "
           "service-pricing matrix (Excel-based, already built and refined).")
    bullet(doc,
           "Receive site-assessment data from the Service Technician; convert to a written proposal within "
           "5 business days.")
    bullet(doc, "QA with the Regional Manager for the first several proposals; then operate independently.")
    bullet(doc,
           "Ensure exclusions are clearly documented " + EM + " Genesis offers full programming coverage on "
           "Honeywell and Johnson systems; Delta and other third-party proprietary systems can be serviced "
           "for hardware replacement (thermostats, sensors, drop-in devices) but not for programming or "
           "sequence-of-operations changes.")

    subsection(doc, "Coordination & Scheduling")
    bullet(doc, "Coordinate **directly** with the Service Technician (Hayden / Jack) for site assessments and "
                "quarterly PM visits.")
    bullet(doc, "Route scheduling requests involving Controls Technicians (e.g., Mike) **through the Regional "
                "Manager** during the initial period of role rollout " + EM + " reflects the existing "
                "relationship dynamic; may relax to direct scheduling as trust builds.")
    bullet(doc, "Maintain the regional service dispatch calendar; coordinate cross-region if a Kelowna "
                "technician is needed in Metro Van (or vice versa).")

    subsection(doc, "Client Relationship Management")
    bullet(doc, "Own end-to-end client relationship for service accounts " + EM + " from first outreach "
                "through renewal.")
    bullet(doc,
           "**Boundary: know when to route to a technical voice.** When a client raises a technical question "
           "the Coordinator can't answer, the default response is: " + LDQ + "Great question " + EM + " that's "
           "exactly the kind of thing we want our Service Technician to look at on-site. Let me get you "
           "scheduled." + RDQ + " Do not improvise technical answers.")
    bullet(doc, "Post-visit follow-up: recommendations documented, next steps confirmed, invoicing coordinated "
                "with the Office Manager.")
    bullet(doc, "Escalate emerging client concerns to the Regional Manager before they surface as complaints.")

    subsection(doc, "SOP Development (Ramp Period)")
    bullet(doc,
           "During the first 3 months, record every site-assessment ride-along (via Fireflies or equivalent, "
           "with client consent) so that Genesis can build a Service Technician SOP from the pattern. This is "
           "how Hayden gets to independent capability faster " + EM + " and how future Service Technicians in "
           "other regions can be onboarded from documented material rather than ride-alongs alone.")

    # === AUTHORITY MATRIX ===
    section(doc, "Authority Matrix")
    body(doc,
         "The structure below is locked. Discount thresholds and hourly-rate baseline are under active review "
         "with the Owner; the structure holds regardless of where the numbers land.")

    auth_rows = [
        ["Free site-assessment commitment",
         "Full",
         "None"],
        ["Service proposal, one-off or single visit up to $10K",
         "Full " + EM + " sign and issue",
         "None"],
        ["Service / PM proposal, $10K" + EN + "$25K annual contract",
         "Recommend to RM; RM countersigns",
         "RM approval required"],
        ["Service / PM proposal, > $25K annual contract",
         "Recommend to RM; RM signs, Owner reviews first several",
         "Owner reviews initial contracts to calibrate the threshold"],
        ["Multi-year service contract > 60 months",
         "Recommend to RM",
         "Owner countersigns " + EM + " always"],
        ["Discount authority",
         "Up to 5% additional beyond the standard 10% PM-signed baseline",
         "5" + EN + "10% additional " + EM + " RM; > 10% " + EM + " Owner"],
        ["Retrofit / upgrade proposal (service-scope only)",
         "Recommend to RM; RM signs",
         "None if scope stays inside service"],
        ["Retrofit / upgrade proposal (crosses into new-construction scope)",
         "Recommend to RM; joint with Lead Estimator",
         "Estimator + RM co-sign"],
        ["Client resolution / customer concessions",
         "Up to $[X] per incident",
         "> threshold " + EM + " RM"],
        ["Distributor / manufacturer relationship investment (travel, events)",
         "Full within approved regional budget",
         "Budget-exceeding events " + EM + " RM"],
        ["New hires (future Service Coordinators in other regions)",
         "Recommend to RM",
         "RM + Owner"],
        ["Pricing changes to service rate, contract packaging",
         "Owner-owned",
         "All"],
        ["Material legal, financial, or reputational exposure",
         "Owner-owned",
         "Immediate notification through RM"],
    ]
    make_table(
        doc,
        ["Decision Area", "Coordinator Authority", "Escalation Trigger"],
        auth_rows,
        col_widths_in=[3.0, 2.0, 1.7],
    )
    body(doc,
         "**Note on the 10% standard discount:** Genesis's standard service rate is $135/hr. All clients who "
         "sign a PM (preventative-maintenance) agreement receive a **built-in 10% discount** on that rate "
         "(delivering $121/hr). The 5% discount authority in the matrix above is **additional to** the "
         "10% baseline, not a replacement for it. The standard rate itself and the layered-discount structure "
         "are under review with the Owner; thresholds may adjust.")

    # === SUCCESS METRICS ===
    section(doc, "Success Metrics")

    subsection(doc, "Phase 1 (Months 1" + EN + "3)")
    bullet(doc, "**100% of Genesis database contacted** " + EM + " full pass across all ~125+ businesses. This "
                "replaces a per-week outbound number for the first quarter " + EM + " Phase 1 is a coverage "
                "sprint, not a call-rate sprint.")
    bullet(doc, "100% of warranty-completing clients contacted within 60 days of warranty expiry.")
    bullet(doc, "Free site assessments booked and delivered " + EM + " tracked weekly (baseline being established).")
    bullet(doc, "Genesis service-pricing matrix operated independently by end of Month 3 (RM QA on first "
                "several proposals; independent by Month 3).")

    subsection(doc, "Phase 2 (Months 4+)")
    bullet(doc, "Outbound activity target set based on Phase 1 conversion data (leads engaged → assessments "
                "booked → contracts signed).")
    bullet(doc, "Service contract revenue growth (quarter-over-quarter, year-over-year).")
    bullet(doc, "PM contract renewal rate " + EM + " target > 90%.")
    bullet(doc, "New service accounts opened per quarter.")
    bullet(doc, "Retrofit / upgrade contracts closed per quarter.")
    bullet(doc, "Distributor relationship touch frequency " + EM + " Honeywell, Johnson, Delta " + EM + " at "
                "least once per quarter per distributor.")

    subsection(doc, "Ongoing")
    bullet(doc, "Client satisfaction (post-visit and post-renewal touchpoints).")
    bullet(doc, "Handoff quality " + EM + " Service Technician receives clean, complete pre-visit information "
                "for every booked assessment.")

    # === QUALIFICATIONS ===
    section(doc, "Qualifications & Experience")

    subsection(doc, "Required")
    bullet(doc, "Minimum 3 years in a sales, account management, or client-coordination role " + EM + " B2B "
                "services, construction-adjacent, or building industry preferred.")
    bullet(doc, "Excellent written and verbal communication; comfortable initiating cold contact and running "
                "a relationship-first conversation.")
    bullet(doc, "Strong organizational skills " + EM + " must be able to track dozens of active accounts, "
                "follow-ups, proposals, and renewals without dropping threads.")
    bullet(doc, "Comfort with Excel, CRM systems, and proposal-writing tools.")
    bullet(doc, "Discipline to route technical questions to the Service Technician rather than improvise "
                "answers " + EM + " the role's credibility depends on this boundary.")
    bullet(doc, "Valid BC driver's license.")

    subsection(doc, "Preferred")
    bullet(doc, "Prior exposure to building controls, HVAC, mechanical services, or facilities management.")
    bullet(doc, "Prior estimating or proposal-writing experience.")
    bullet(doc, "Existing network in Metro Vancouver commercial real estate, property management, or "
                "mechanical-contracting circles.")
    bullet(doc, "Comfort with meeting-recording tools (Fireflies or equivalent) for the ramp-period SOP-build.")

    # === BEHAVIOURAL COMPETENCIES ===
    section(doc, "Behavioural Competencies")
    body(doc, "These behaviours are expected in role and form the spine of every coaching 1:1.")
    comp_rows = [
        ["**Coverage discipline**",
         "By Month 3, every name in the database has been contacted with a purpose. Follow-ups are diarized. "
         "Nothing sits dormant.",
         "Cherry-picks the easy accounts. Same 20 clients keep getting called; the other 100 sit untouched."],
        ["**Routes technical questions to the technical voice**",
         "Client asks a technical question. Response: " + LDQ + "That's exactly what our Service Technician "
         "will look at on-site " + EM + " let's get you scheduled." + RDQ + " Sale advanced without bluffing.",
         "Improvises a technical answer to sound helpful. Gets it wrong. Client loses confidence. Or " + EM +
         " over-explains in careful, politician-style language and comes across as evasive."],
        ["**Owns the proposal end-to-end**",
         "Site-assessment data lands Monday; proposal issued by Friday. Uses the matrix. Loops the RM in only "
         "for QA on complex or edge-case work.",
         "Waits for someone else to write it. Escalates every proposal to the RM for approval that the matrix "
         "already covers."],
        ["**Builds distributor relationships**",
         "Quarterly check-in with Dan Bryan at Canada Controls. Attends Honeywell and Johnson events. "
         "Genesis is on the distributor's referral shortlist because the Coordinator kept the relationship warm.",
         "Distributor contact only when Genesis needs something. Relationship goes cold. Referrals go to competitors."],
        ["**Names the hard conversation early**",
         "Client concern flagged to the RM in the next 1:1 with a proposed response. Contract-renewal risk "
         "surfaced 90 days ahead of expiry, not 30 days after.",
         "Lets a client concern simmer. Renewal risk becomes a lost account without the RM ever hearing about it."],
        ["**Escalates up, not sideways**",
         "Technician scheduling conflict goes to the RM. Discount-authority question goes to the RM. Technical "
         "scoping question goes to the Service Technician. Each path is distinct and named.",
         "Escalates sideways to a peer. Pulls the Service Technician into management questions. Blurs lanes."],
        ["**Calm and warm under client pressure**",
         "Frustrated client on the phone; Coordinator listens, reframes, moves to action. Same demeanor as on "
         "a routine renewal call.",
         "Matches the client's tone. Gets defensive. Sells harder instead of listening."],
        ["**Builds operating cadence**",
         "Weekly review of the pipeline. Monthly review of the database pass. Calendar-driven, not reactive.",
         "Reactive scheduling. Fires drive the week. Same accounts keep getting the same emails."],
    ]
    make_table(
        doc,
        ["Competency", "Looks Like", "Does Not Look Like"],
        comp_rows,
        col_widths_in=[1.9, 2.4, 2.4],
    )

    # === WORK ENVIRONMENT & TRAVEL ===
    section(doc, "Work Environment & Travel")
    bullet(doc, "Metro Vancouver-based. Split between office, in-region client visits, and door-knocking / "
                "industry events.")
    bullet(doc, "Regular in-region travel for site assessments alongside the Service Technician (early phase) "
                "and for client relationship-management visits.")
    bullet(doc, "Occasional travel to Kelowna HQ for leadership reviews and cross-region coordination " +
                EM + " typically once per quarter.")
    bullet(doc, "Attendance at regional industry events (property-manager associations, mechanical-contractor "
                "networking, distributor events).")

    # === GROWTH PATHWAY ===
    section(doc, "Growth Pathway")
    body(doc,
         "As Genesis expands its service business into the Okanagan and Alberta, the Service & Warranty "
         "Coordinator role is the prototype for regional Service Coordinators in those markets. Strong "
         "performance in the first 12 months positions the incumbent for a **Service Manager** role " + EM + " "
         "overseeing regional Coordinators, owning the service P&L across regions, and shaping Genesis's "
         "service-line strategy as it grows past the current single-region scope.")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    return OUT_PATH


if __name__ == "__main__":
    p = build()
    print(f"Wrote: {p}")
