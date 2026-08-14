"""
Build the v5 Service & Warranty Coordinator (Nathan) Job Description as a DOCX
in Genesis canonical format.

This is the Nathan-personalized JD (distinct from the generic role-level JD in
build_genesis_swc_jd.py). Nathan is the incumbent; this JD is his role-shape
document and the base for his offer/position agreement.

Source: Nathan-v4 baseline (hand-crafted) + decisions from 2026-07-28
Trent x Joshua meeting and 2026-07-28 PM JD Review:
  - Add Genesis service-rate structure: $135/hr regular, $225/hr after hours
  - 10% standard PM-signed contract discount (fixed); SWC has +5% authority
  - Discount ladder: SWC +5% / RM +5-10% / Owner >+10%
  - Compensation: base + 5% commission on total project cost (not hourly rate)
  - Comp model developed collaboratively over ~90 days with Trent + Derrick + Nathan
  - Official role start date: August 15, 2026
  - Marketing / social media / website stays off role (owner picks up)

Output:
  [Genesis]/07 - Deliverables/Drafts/Service-Warranty-Coordinator-Nathan-v5.docx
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
OUT_PATH = OUT_DIR / "Service-Warranty-Coordinator-Nathan-v5.docx"
assert_no_legacy_segment(OUT_PATH)


EM = "—"
EN = "–"
LDQ = "“"
RDQ = "”"


# ---------------- formatting helpers (shared with other Genesis JDs) ----------------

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
    subtitle(doc, "Genesis Building Controls  ·  Service Revenue Track  ·  v5")

    # === ABOUT THE ROLE ===
    section(doc, "About the Role")
    body(doc,
         "The Service & Warranty Coordinator owns Genesis Building Controls' service-revenue engine in Metro "
         "Vancouver and the Okanagan. The role exists because service is currently a secondary thought " + EM +
         " and Genesis is leaving consistent, high-margin recurring revenue on the table as a result. This "
         "role's single job is to change that.")
    body(doc,
         "The work is built on a three-legged stool: (1) converting projects from warranty into paid service "
         "contracts before the line of communication with the stakeholder goes cold; (2) expanding service "
         "work inside Genesis's existing client base " + EM + " preventative maintenance, software maintenance "
         "agreements, retrofit support; and (3) opening new accounts through a " + LDQ + "free site assessment"
         + RDQ + " offer that surfaces real issues, real risks, and real upgrade opportunities at buildings "
         "whose owners don't yet know us.")
    body(doc,
         "The role reports to the Regional Manager " + EN + " Metro Vancouver. The incumbent brings years of "
         "inside knowledge of Genesis's systems, clients, and trade context. The role's design honors that by "
         "making the activity outward-facing instead of inward-facing, and by holding the role accountable for "
         "the revenue Genesis is currently missing.")
    body(doc,
         "**Official role start date: August 15, 2026** " + EM + " selected to accommodate in-person "
         "conversations with Trent, Derrick, and Nathan during Trent's next Vancouver visit and to align "
         "leadership availability before launch.")

    # === ABOUT GENESIS BUILDING CONTROLS ===
    section(doc, "About Genesis Building Controls")
    body(doc,
         "Founded in 2013 inside a large electrical contracting firm and operating as an independent entity "
         "since 2017, Genesis Building Controls is one of British Columbia's fastest-growing controls and "
         "building integration companies. With expansion now active in Metro Vancouver and preparing for "
         "Alberta, Genesis serves hi-rise, commercial, institutional, residential, industrial, and healthcare "
         "clients. The firm's growth has been built on long relationships with mechanical contractors, "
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
    body(doc, "**Reports to:** Regional Manager " + EN + " Metro Vancouver.", justify=False)
    body(doc, "**Direct reports:** None at launch.", justify=False)

    subsection(doc, "Primary internal partners")
    bullet(doc,
           "**Regional Manager " + EM + " Okanagan** " + EM + " for technical scoping, technologist "
           "availability, and service-tech scheduling. The Service & Warranty Coordinator sells the work; the "
           "Regional Manager owns the delivery.")
    bullet(doc,
           "**Owner** " + EM + " for pricing decisions, multi-year contract structure, and any deal that "
           "materially shifts regional capacity commitments.")
    bullet(doc,
           "**Lead Estimator (Kelowna)** " + EM + " for service proposals that require formal pricing buildup "
           "beyond the Coordinator's authority.")
    bullet(doc,
           "**Office Manager (Kelowna)** " + EM + " for service contract administration, billing setup, and "
           "software maintenance agreement renewals.")
    bullet(doc,
           "**Project Managers** " + EM + " at warranty-handoff stage, to identify which projects are "
           "highest-probability service-contract conversions.")

    # === CADENCE & SUPPORT ===
    section(doc, "Cadence & Support Commitments")
    body(doc, "This is a newly-defined role. The commitments to the incumbent are part of the role's design.")
    bullet(doc, "**Weekly 1:1 with the RM " + EN + " Metro Vancouver** " + EM + " 30 minutes, recurring. Pipeline review, blockers, deal-specific judgment calls.")
    bullet(doc, "**Monthly service-revenue review** " + EM + " Coordinator presents activity pipeline, win/loss patterns, and emerging market signals.")
    bullet(doc, "**Quarterly strategic review** " + EM + " joint session with Owner and Regional Manager covering capacity, pricing, and where service is the bottleneck.")
    bullet(doc, "**RM's standing first question:** " + LDQ + "How can I support you in this role? What do you need from me?" + RDQ)

    # === CURRENT SCOPE ACKNOWLEDGMENT ===
    section(doc, "Current Scope Acknowledgment " + EM + " What Stays, What Evolves, What Moves")
    body(doc,
         "The incumbent currently carries a portfolio of accountabilities that have accumulated over time. "
         "This section makes explicit what the repositioning means for each.")

    subsection(doc, "Carried forward into the new role")
    bullet(doc, "**Service proposals** " + EM + " preventative-maintenance contracts, software maintenance agreement renewals, service estimates. This is now the center of the role, not a side function.")
    bullet(doc, "**Project and service coordination** " + EM + " assisting the field team in scheduling, prioritizing, and executing service milestones. Stays, but specifically in support of converting and growing service revenue, not as general office coordination.")
    bullet(doc, "**Representation of Genesis at industry events, conferences, and networking functions** " + EM + " now framed explicitly as lead generation, not generalized brand awareness.")
    bullet(doc, "**Small estimating** " + EM + " service-side and SMA estimates only. Large new-construction and retrofit estimating remains consolidated in Kelowna.")

    subsection(doc, "Evolves " + EM + " same activity, sharper purpose")
    bullet(doc, "**Warranty-period stakeholder engagement** " + EM + " what is currently organic relationship maintenance during the warranty window becomes a deliberate conversion motion: scheduled stakeholder meetings, proposed service contract terms, and a " + LDQ + "what does the foundation of operating this building look like" + RDQ + " conversation before warranty closes.")
    bullet(doc, "**Service coordination judgment calls** " + EM + " the incumbent's existing sense for which jobs are warrantable vs. extras, which jobs need urgency, and which need patience, becomes the front line of the service-revenue qualification process.")

    subsection(doc, "Moves off the role")
    bullet(doc, "**Website updates, blog posts, and content creation.** Reassigned to the Owner or sunset. The cost of this work is the role's outbound activity not happening. (Confirmed at the 2026-07-28 Trent x Joshua meeting: marketing / social media ownership shifts to the Owner.)")
    bullet(doc, "**Office admin and logistics as a default catch-all.** Specific items remain on a case-by-case basis; " + LDQ + "general admin" + RDQ + " does not.")
    bullet(doc, "**Project permitting as a personal accountability.** Reassigned to the Regional Manager or Project Managers.")
    bullet(doc, LDQ + "**Helping keep Derrick afloat" + RDQ + " / general utility support** " + EM + " Derrick's regional role and supporting structure are now defined; cross-coverage runs through that structure, not through this role.")
    bullet(doc, LDQ + "**Implementation of vision and strategy of senior management" + RDQ + " as a written responsibility.** Every Genesis role does that; calling it out diluted the actual scope.")

    # === KEY RESPONSIBILITIES ===
    section(doc, "Key Responsibilities")

    subsection(doc, "1. Warranty-to-Service-Contract Conversion")
    bullet(doc,
           "Hold a structured stakeholder handoff conversation within the warranty window of every project of "
           "qualifying size " + EM + " frame the long-term operating reality of the building's controls system "
           "and present a service contract proposal before warranty expiration.")
    bullet(doc, "Build and maintain the warranty-conversion pipeline in the Genesis dashboard: every project in warranty, its stakeholder contact, the conversion conversation date, and conversion outcome.")
    bullet(doc, "Standardize the warranty-handoff offering " + EM + " preventative-maintenance terms, software maintenance agreement, response-time commitments, and the 10% discounted contract-labor rate for PM-signed clients.")
    bullet(doc, "**Target:** every qualifying project receives a service contract proposal before warranty closes. No project ages out of warranty without a documented conversation.")

    subsection(doc, "2. Existing Client Service Expansion")
    bullet(doc, "Own the active list of preventative-maintenance clients. Run the quarterly digital check-in cadence; deliver client-facing reports produced by technologists; flag action items requiring controls or mechanical follow-up; convert action items to scoped service work.")
    bullet(doc, "Drive software maintenance agreement renewal " + EM + " proactively track license windows, surface lapsed agreements, and re-engage clients before expiry.")
    bullet(doc, "Map existing clients with multi-property footprints (developers, property management companies, strata managers). Pursue cross-property expansion: " + LDQ + "we look after this building for you, what about the others" + RDQ)
    bullet(doc, "Coordinate with the Regional Manager on retrofit and upgrade scoping inside large existing accounts (Trinity Western University, Pure Sun Farms, and equivalents).")

    subsection(doc, "3. New Account Development " + EM + " Free Site Assessment Funnel")
    bullet(doc, "Identify and prioritize target sites in Metro Vancouver whose building systems are dated, under-supported, or operating outside current code " + EM + " including industrial facilities, commercial properties, and multi-property owners not currently served by Genesis. Starting with no remote access to the system for monitoring.")
    bullet(doc, "Lead outbound activity in person " + EM + " door-knocking, scheduled drop-ins, and warm-referral follow-ups " + EM + " to offer a complimentary on-site assessment of building controls condition.")
    bullet(doc, "Conduct (or coordinate the conducting of) the assessment, produce a written findings document, and convert findings into a scoped proposal for service contract, retrofit, or upgrade work.")
    bullet(doc, "Build the new account pipeline in the dashboard, separate from the estimating funnel.")

    subsection(doc, "4. Internal Coordination & Reporting")
    bullet(doc, "Maintain the service-revenue pipeline in the Genesis dashboard with weekly accuracy.")
    bullet(doc, "Coordinate weekly with the Regional Manager on technician and technologist capacity for sold and pending work.")
    bullet(doc, "Surface market intelligence " + EM + " pricing pressure, competitor activity, code changes, and demand signals " + EM + " in the monthly service-revenue review.")
    bullet(doc, "Represent Genesis at MCA, VRCA, BOMA, and other industry functions. Convert event presence to assessment-funnel opportunities and pipeline entries.")

    # === PRICING & DISCOUNT FRAMEWORK ===
    section(doc, "Pricing & Discount Framework")
    body(doc,
         "Locked at the 2026-07-28 Trent x Joshua meeting. Rates are fixed to protect against ad-hoc "
         "discounting confusion and to keep administration clean.")

    subsection(doc, "Contract labor rates")
    bullet(doc, "**Regular hours: $135/hr.**")
    bullet(doc, "**After hours: $225/hr.**")

    subsection(doc, "Discount ladder")
    bullet(doc, "**10% standard PM-signed contract discount** " + EM + " built into every preventative-maintenance agreement. Applied to the regular rate ($135/hr → $121.50/hr contract labor). This is the baseline for signed contracts, not a discretionary discount.")
    bullet(doc, "**Additional 5%** " + EM + " Coordinator authority on total contract value. Cannot alter hourly rates.")
    bullet(doc, "**Additional 5%–10%** " + EM + " Regional Manager approval.")
    bullet(doc, "**More than 10% additional** " + EM + " Owner approval.")
    body(doc,
         "The intent is a single, transparent discount ladder that avoids ad-hoc pricing confusion between "
         "clients and internal teams and keeps invoice reconciliation clean for the Office Manager.")

    # === AUTHORITY MATRIX ===
    section(doc, "Authority Matrix")
    body(doc,
         "Structure locked; thresholds reflect the 2026-07-28 pricing decision. Compensation-model "
         "thresholds evolve alongside the 90-day comp design work with Trent, Derrick, and Nathan.")

    auth_rows = [
        ["Free site-assessment commitment (in-territory)",
         "Full",
         "None"],
        ["Service proposal, one-off or single visit up to $10,000",
         "Full " + EM + " sign and issue",
         "None"],
        ["Service / PM proposal $10,001 " + EN + " $25,000/yr",
         "Recommend to RM; RM countersigns",
         "RM approval required"],
        ["Service / PM proposal > $25,000/yr",
         "Recommend to RM; RM signs, Owner reviews first several",
         "Owner reviews initial contracts to calibrate the threshold"],
        ["Multi-year service contract > 60 months",
         "Recommend to RM",
         "Owner countersigns " + EM + " always"],
        ["Discount authority (additional to the 10% PM-signed baseline)",
         "Up to +5% on total contract value",
         "+5% to +10% " + EM + " RM; > +10% " + EM + " Owner"],
        ["Hourly-rate changes",
         "None " + EM + " rates are locked",
         "Any change " + EM + " Owner"],
        ["Retrofit / upgrade proposal (service-scope only)",
         "Recommend to RM; RM signs",
         "None if scope stays inside service"],
        ["Retrofit / upgrade proposal (crosses into new-construction scope)",
         "Recommend to RM; joint with Lead Estimator",
         "Estimator + RM co-sign"],
        ["Client resolution / customer concessions (quick-fix spend)",
         "Up to **$300** per incident",
         "> threshold " + EM + " RM. Not for gift cards or non-essential spend."],
        ["Distributor / manufacturer relationship investment (travel, events)",
         "Full within approved regional budget",
         "Budget-exceeding events " + EM + " RM"],
        ["Marketing / social media / website changes",
         "None " + EM + " owned by the Owner",
         "All " + EM + " Owner"],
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

    # === SUCCESS METRICS ===
    section(doc, "Success Metrics")

    subsection(doc, "Phase 1 " + EM + " Activity Baseline (Months 1" + EN + "3)")
    body(doc,
         "Activity only. No revenue, conversion-rate, or close-rate KPIs are set in this phase. The first "
         "90 days are pure activity baselining " + EM + " the goal is to generate a clean dataset against which "
         "performance KPIs can be calibrated. Activity targets are the only commitment, and they are "
         "non-negotiable.")
    bullet(doc, "Outbound sales calls / site touches per week: target range 25–50/week, scaled by geographic coverage day.")
    bullet(doc, "Free site assessments delivered per week: [target set once Phase 1 activity data lands].")
    bullet(doc, "Warranty-handoff stakeholder conversations completed: 100% of qualifying projects entering warranty in the period.")
    bullet(doc, "Existing-client PM renewal touches: 100% of contracts within 60 days of renewal window.")
    bullet(doc, "Industry events / networking functions attended: minimum 1 per quarter with documented follow-up (email to RMs and Owner detailing new relationships or significant conversations).")

    subsection(doc, "Phase 2 " + EM + " Performance KPIs (Months 4+)")
    body(doc,
         "Set in a structured calibration conversation between the Coordinator and the Owner at the end of "
         "Month 3, using Phase 1 baseline data. Expected metrics:")
    bullet(doc, "Service contracts signed (count and dollar value).")
    bullet(doc, "Warranty-to-service-contract conversion rate.")
    bullet(doc, "Free site assessment to proposal conversion rate.")
    bullet(doc, "Proposal to signed-contract conversion rate.")
    bullet(doc, "Service revenue contribution to total revenue.")
    bullet(doc, "Customer retention on multi-year service contracts.")

    # === TRANSITION ARC ===
    section(doc, "Transition Arc " + EM + " First 90 Days (from August 15, 2026)")
    body(doc,
         "This role is being filled by internal repositioning. The arc reflects that " + EM + " short ramp on "
         "Genesis context, fast ramp on outbound activity, deliberate handoff of the legacy task portfolio.")

    subsection(doc, "First 30 Days")
    bullet(doc, "Buy-in conversation with the Owner " + EM + " role co-shaped, accountabilities agreed.")
    bullet(doc, "Handoff plan for legacy responsibilities (project permitting, generalized admin, marketing / social media) signed by Owner and Coordinator.")
    bullet(doc, "Service-revenue pipeline established in the Genesis dashboard, populated with every active warranty-window project and every existing service / PM contract.")
    bullet(doc, "First weekly activity target hit (sales calls / site touches per week " + EM + " see Success Metrics).")
    bullet(doc, "First three warranty-handoff stakeholder conversations completed and logged.")

    subsection(doc, "Days 30" + EN + "60")
    bullet(doc, "Free site assessment offer codified " + EM + " outreach script, on-site checklist, written findings template, follow-up proposal template " + EM + " all standardized and stored in the dashboard.")
    bullet(doc, "First five free site assessments delivered.")
    bullet(doc, "Multi-property owner / property-management cross-property mapping completed.")
    bullet(doc, "Legacy responsibilities fully transitioned off the role " + EM + " no website or blog work, no general admin catch-all.")

    subsection(doc, "Days 60" + EN + "90")
    bullet(doc, "First Phase 1 activity dataset complete " + EM + " three months of weekly activity recorded, segmented by outbound source (warranty, existing-client, new-account).")
    bullet(doc, "Calibration conversation with Owner " + EM + " Phase 2 performance KPIs set against the baseline.")
    bullet(doc, "First service contracts signed from net-new accounts originated by the role.")
    bullet(doc, "Compensation-model design conversation held with Trent, Derrick, and Nathan (see Compensation Framework below).")
    bullet(doc, "90-day role confirmation review (see Performance Review section).")

    # === COMPENSATION FRAMEWORK ===
    section(doc, "Compensation Framework")
    body(doc,
         "The compensation framework is designed collaboratively over the first 90 days. This is deliberate "
         "" + EM + " Genesis wants real workload and contract-volume data in hand before locking variable pay, "
         "and Nathan is a co-designer of the plan, not a recipient of it. Formal compensation discussion is "
         "scheduled for **post-August 15**, once the role has commenced and initial activity is observable.")
    bullet(doc, "**Structure:** base salary plus performance variable.")
    bullet(doc,
           "**Variable component: 5% commission on total signed project cost.** Applied to total contract "
           "value (across the life of multi-year agreements), not to hourly job rate. Aligns incentive with "
           "overall project value and long-term client-retention outcomes rather than short-term hour billing.")
    bullet(doc,
           "**Design collaboration:** Trent leads, with input from Derrick and Nathan. The variable-comp design "
           "is a joint conversation, not a top-down assignment. Retroactive adjustment to Aug 15 start date "
           "remains an option once the plan is finalized.")
    bullet(doc, "**Vehicle:** paid mileage.")
    bullet(doc, "**Phone:** $60 / month.")
    bullet(doc, "**Professional development:** leadership/management plan to be discussed as part of the 90-day comp conversation.")
    bullet(doc, "**Review cadence:** annual review in October; informal mid-year touch in April.")
    bullet(doc,
           "**Compensation conversation timing:** not raised in the initial role buy-in conversation. "
           "Compensation is its own conversation, scheduled separately, once the role shape is agreed and the "
           "first phase of activity data is in hand.")

    # === PERFORMANCE REVIEW ===
    section(doc, "Performance Review & Role Confirmation")
    bullet(doc, "**30-day check-in** " + EM + " Regional Manager " + EN + " Metro Vancouver and Coordinator review transition deliverables and legacy-task handoff completeness.")
    bullet(doc, "**90-day check-in** " + EM + " Regional Manager " + EN + " Metro Vancouver and Coordinator review the full Phase 1 activity dataset, calibrate Phase 2 KPIs, finalize the variable-comp plan with Trent and Derrick, and revisit the role title (see Growth Pathway).")
    bullet(doc, "**Six-month role confirmation review** " + EM + " formal review at the end of Month 6. Outcome is one of: role confirmed (default expectation); role confirmed with development plan; role not yet confirmed " + EM + " extended review. Fairness mechanism, not a probationary trap. Both parties walk in with prepared input.")
    bullet(doc, "**Annual performance review** " + EM + " every October, against the full Success Metrics scorecard.")

    # === QUALIFICATIONS ===
    section(doc, "Qualifications & Experience")

    subsection(doc, "Required")
    bullet(doc, "Working knowledge of building controls, BMS systems, HVAC, and the controls trade context sufficient to hold credible technical conversations with building owners, property managers, and facility staff during site assessments.")
    bullet(doc, "Demonstrated ability to manage multiple concurrent client relationships and proposal cycles independently, without daily oversight.")
    bullet(doc, "Comfort with outbound sales activity " + EM + " door-knocking, cold introductions, and direct stakeholder conversations " + EM + " and the discipline to maintain a daily / weekly activity cadence.")
    bullet(doc, "Strong written communication for proposals, assessment reports, and stakeholder follow-ups.")
    bullet(doc, "Valid Canadian driver's license and access to reliable transportation. The role is mobile across Metro Vancouver and the Fraser Valley, with remote and digital relationship management in other regions.")

    subsection(doc, "Preferred")
    bullet(doc, "Prior experience in BMS, HVAC, mechanical, or adjacent trade-services sales or service coordination.")
    bullet(doc, "Familiarity with preventative-maintenance contracts and software maintenance agreement structures.")
    bullet(doc, "Established Metro Vancouver network across mechanical contractors, property-management firms, and building-owner groups.")
    bullet(doc, "Comfort with CRM / pipeline tools and structured activity reporting.")

    # === BEHAVIOURAL COMPETENCIES ===
    section(doc, "Behavioural Competencies")
    bullet(doc, "**Self-direction.** The role does not have a daily checklist handed down. The incumbent owns their own activity cadence and is measured on it.")
    bullet(doc, "**Relational durability.** Service revenue compounds through relationships held over years, not deals closed in quarters. The incumbent plays the long game with stakeholders.")
    bullet(doc, "**Honest pipeline discipline.** The dashboard is the source of truth. No deal lives in the head; no conversation goes unlogged.")
    bullet(doc, "**Owner-mindset translation.** Genesis is a small company. Every outbound conversation represents the firm. The incumbent speaks for Genesis as if they owned it.")
    bullet(doc, "**Comfort with ambiguity at start, structure built over time.** Phase 1 is intentionally loose " + EM + " the incumbent helps build the structure (templates, scripts, cadences) that Phase 2 runs on.")

    # === WORK ENVIRONMENT & TRAVEL ===
    section(doc, "Work Environment & Travel")
    bullet(doc, "Based out of the Metro Vancouver office, but the role is field-mobile. Expected office time is roughly 30–40% of the week; the balance is on-site at customer and prospect locations.")
    bullet(doc, "Regular presence at customer sites across Metro Vancouver and the Fraser Valley.")
    bullet(doc, "Occasional travel to Kelowna headquarters for leadership reviews, training, and quarterly strategy sessions.")
    bullet(doc, "Industry event attendance " + EM + " minimum quarterly, sometimes outside standard business hours.")

    # === GROWTH PATHWAY ===
    section(doc, "Growth Pathway")
    body(doc,
         "The title Service & Warranty Coordinator is the launch title. It is intentionally a starting point. "
         "The role's evolution is tied to performance against Phase 2 KPIs and the broader growth of Genesis's "
         "service business:")
    bullet(doc, "Strong Phase 1 + Phase 2 performance repositions the title to **Service Account Manager** or **Manager " + EM + " Service & Warranty** at the 12-month review, with corresponding compensation step.")
    bullet(doc, "Continued strong performance into Year 2 opens the path to a regional service-revenue leadership role as Genesis adds service staff in Metro Vancouver and expands into Alberta.")
    bullet(doc, "The role is the prototype for service-revenue ownership at Genesis. The structure, playbooks, and cadences built here become the template for the Alberta region's service function and any future regional service function the firm adds.")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    return OUT_PATH


if __name__ == "__main__":
    p = build()
    print(f"Wrote: {p}")
