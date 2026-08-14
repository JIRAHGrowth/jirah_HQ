"""
Build the Estimator JD as two docx variants, matching the locked Genesis
template (Calibri, 18pt centered title, 12pt bold all-caps section headers,
List Bullet style, navy header tables with zebra striping).

Two variants, single shared spine:
  - Estimator-Kelowna-v1.docx       (in-office, BC market)
  - Estimator-Alberta-Remote-v1.docx (remote, AB market, launch-onboarding arc)

Source material:
  - Lead Estimator-v2.docx  (approved exemplar — anchors the role family)
  - Estimator.pdf           (legacy Genesis source JD — IC craft content)
  - Controls-Technologist---REMOTE.pdf (legacy remote-work framing reference)

Reporting line: both variants report to Lead Estimator.
Alberta variant carries a dotted-line to the future Alberta Regional Manager
once that seat is filled; solid-line stays with Lead Estimator.

Output:
  [Genesis]/07 - Deliverables/Drafts/Estimator-Kelowna-v1.docx
  [Genesis]/07 - Deliverables/Drafts/Estimator-Alberta-Remote-v1.docx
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

EM = "—"  # em dash
EN = "–"  # en dash
LDQ = "“"
RDQ = "”"


# ---------------------------------------------------------------------------
# Formatting helpers (mirror build_genesis_senior_controls_technologist_jd.py)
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

def build_jd(variant):
    """variant: 'kelowna' or 'alberta'"""
    assert variant in ("kelowna", "alberta")
    is_ab = (variant == "alberta")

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
    title(doc, "ESTIMATOR")
    if is_ab:
        subtitle(doc, "Genesis Building Controls  |  Estimating Function  |  Alberta " + EM + " Remote")
    else:
        subtitle(doc, "Genesis Building Controls  |  Estimating Function  |  Kelowna Headquarters")

    # === ABOUT THE ROLE ===
    section(doc, "About the Role")
    body(doc,
         "The Estimator is the seat that turns Genesis Building Controls' opportunity flow into priced bids. "
         "Working under the Lead Estimator, the Estimator carries the day-to-day craft of estimating "
         + EM + " quantity takeoffs, pricing buildups, subcontractor coordination, and bid-package preparation "
         + EM + " across Genesis's project pipeline.")
    body(doc,
         "This role is the bench depth behind Genesis's bid table. The Lead Estimator owns firm-wide win rate, "
         "margin discipline, and pricing methodology; the Estimator runs the work that turns that methodology "
         "into submitted bids. Strong execution at this seat is what lets the Lead Estimator hold strategic "
         "focus on go / no-go judgment and standards instead of carrying every takeoff personally.")

    if is_ab:
        body(doc,
             "This seat anchors Genesis's estimating presence in Alberta as the regional launch establishes "
             "operations. It supports bids across the Alberta market, partners with the Lead Estimator on "
             "Alberta-specific consulting engineer and MC network development, and runs a structured first-"
             "90-days handoff that builds toward independent regional bid preparation under Lead Estimator "
             "co-sign. Once the Alberta Regional Manager seat is filled, the Estimator carries a dotted-line "
             "working relationship with that seat for regional capacity and project coordination; solid-line "
             "accountability remains with the Lead Estimator.")
    else:
        body(doc,
             "This seat is based at Genesis's Kelowna headquarters in direct daily collaboration with the "
             "Lead Estimator and the engineering team. It supports bids across the Okanagan and the broader "
             "BC market, with cross-regional support to Metro Vancouver and Alberta as bid volume and bid "
             "complexity warrant.")

    # === ABOUT GENESIS ===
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
    body(doc,
         "**Reports to:** Lead Estimator. Solid-line accountability for bid preparation, pricing methodology "
         "adherence, and standards-following sits with the Lead Estimator.",
         justify=False)
    if is_ab:
        body(doc,
             "**Dotted-line relationship:** Alberta Regional Manager, once that seat is filled. Coordination "
             "on regional capacity, field execution feasibility, and project handoff. Solid-line accountability "
             "remains with the Lead Estimator.",
             justify=False)
    body(doc,
         "**Direct reports:** None at hire. As Genesis scales the estimating bench, this seat may take on "
         "coaching or onboarding responsibilities for incoming junior estimating support; that progression is "
         "named in the role's growth pathway, not held as an open question.",
         justify=False)

    subsection(doc, "Primary internal partners")
    bullet(doc, "**Lead Estimator** " + EM + " daily working partner; the Lead Estimator owns standards, methodology, and final bid commitment. The Estimator runs bid preparation and brings pricing recommendations forward.")
    bullet(doc, "**Regional Project Managers (all regions)** " + EM + " partners at bid-to-kickoff handoff for awarded projects. Clean handoff is the protection between bid-stage pricing and field-execution margin.")
    bullet(doc, "**Senior Controls Technologist and engineering team** " + EM + " partners on sequence-of-operations input at bid time for technically demanding pursuits. Consulted on integration scope and engineering capacity before bid commitment.")
    bullet(doc, "**Service & Warranty Coordinator** " + EM + " partners on service-side proposals where coordination is needed between new-construction bids and existing service obligations.")
    bullet(doc, "**Office Manager** " + EM + " partners on bid-package financial review, bond and insurance coordination, and contract administration as bids move through award.")
    if is_ab:
        bullet(doc, "**Regional Manager " + EM + " Metro Vancouver / Okanagan** " + EM + " cross-regional peers; consulted as Alberta bid volume crosses into joint pursuits or shared consulting engineer relationships.")

    # === CADENCE & SUPPORT ===
    section(doc, "Cadence & Support Commitments")
    body(doc,
         "The Estimator works in close daily partnership with the Lead Estimator. The cadence is part of the "
         "role's design, not optional add-ons:")
    bullet(doc, "**Daily morning sync with the Lead Estimator** " + EM + " 15 minutes, active bids, blockers, judgment calls. Sets the day's bid-prep priorities.")
    bullet(doc, "**Weekly 1:1 with the Lead Estimator** " + EM + " 45 minutes, recurring, agenda-driven. Pricing judgment development, bid quality, standards adoption, career development.")
    bullet(doc, "**Weekly Genesis estimating stand-up** " + EM + " Lead Estimator chairs; all estimators across regions attend. Bid status, blockers, knowledge transfer, standards updates.")
    bullet(doc, "**Monthly bid-strategy review** " + EM + " Estimator attends as the bid-prep voice; surfaces regional market intel, supplier dynamics, and bid-quality observations.")
    bullet(doc, "**Standing first question:** " + LDQ + "How can I support you in this role? What do you need from me?" + RDQ + " The Lead Estimator asks it of the Estimator. This is a Genesis cultural primitive.")

    # === KEY RESPONSIBILITIES ===
    section(doc, "Key Responsibilities")

    subsection(doc, "Bid Preparation & Pricing")
    bullet(doc, "Prepare detailed bid packages on assigned pursuits, working to Genesis's pricing methodology, templates, and standards as set by the Lead Estimator.")
    bullet(doc, "Conduct quantity takeoffs from project drawings, specifications, and consulting engineer documentation. Accuracy and completeness at this stage protect bid integrity downstream.")
    bullet(doc, "Build labour, material, equipment, and subcontractor cost buildups using Genesis's pricing libraries and current rate structures.")
    bullet(doc, "Apply contingency, overhead, and markup discipline per the Lead Estimator's methodology; surface deviations or pressure points to the Lead Estimator before submission.")
    bullet(doc, "Present completed bid packages to the Lead Estimator for review and final pricing commitment. Bid commitment authority sits with the Lead Estimator on every bid.")
    bullet(doc, "Track bid response deadlines; protect on-time submission against the bid table.")

    subsection(doc, "Project Scope & Technical Review")
    bullet(doc, "Read project drawings, specifications, and consulting engineer documentation in depth. Identify scope assumptions, exclusions, and ambiguities; surface them to the Lead Estimator before they become commitment risk.")
    bullet(doc, "Conduct site visits and pre-bid walkthroughs as required by the project context.")
    bullet(doc, "Coordinate with the engineering team on sequence-of-operations input at bid time for technically demanding pursuits. Confirm integration scope and engineering capacity before bid commitment.")
    bullet(doc, "Document scope assumptions, exclusions, and qualifications in the bid so field execution is protected from carrying unpriced scope.")

    subsection(doc, "Subcontractor & Supplier Coordination")
    bullet(doc, "Issue requests for quote to approved subcontractors and suppliers within Genesis's vetted network.")
    bullet(doc, "Evaluate and compare subcontractor bids against scope, pricing benchmarks, and historical performance. Recommend selections to the Lead Estimator with rationale.")
    bullet(doc, "Negotiate within the parameters set by the Lead Estimator; escalate atypical scope, non-standard terms, or pricing outside guidelines.")
    bullet(doc, "Maintain accurate documentation of subcontractor pricing, assumptions, addenda, and revisions throughout the bid period.")

    subsection(doc, "Client & Consulting Engineer Communication")
    bullet(doc, "Field bid clarification questions from clients, general contractors, and consulting engineers on assigned bids. Respond on technical and scope questions; escalate commercial or strategic questions to the Lead Estimator.")
    bullet(doc, "Attend pre-bid meetings as Genesis's primary technical and pricing voice on assigned bids; bring the Lead Estimator in on strategic or relationship-flagged pursuits.")
    bullet(doc, "Document all clarifications, addenda, and questions issued during the bid period " + EM + " both for the bid package and for the post-close margin review.")
    bullet(doc, "Represent Genesis professionally with consulting engineers, mechanical contractors, and building owners. Reputation in this market travels.")

    subsection(doc, "Standards Adherence & Continuous Improvement")
    bullet(doc, "Work to Genesis's documented estimating standards, templates, pricing libraries, and takeoff conventions. The standards are owned at the Lead Estimator seat; the Estimator's job is to run them consistently across every bid.")
    bullet(doc, "Surface improvement opportunities " + EM + " pricing library updates, supplier additions, methodology refinements " + EM + " to the Lead Estimator at the weekly stand-up.")
    bullet(doc, "Contribute to post-close margin review on assigned bids. Variance is information; the Estimator participates in the loop that turns variance into better bids next time.")
    bullet(doc, "Maintain accurate records of bid pricing, revisions, and submitted packages in Genesis's bid archive.")

    subsection(doc, "Handoff to Project Management")
    bullet(doc, "Participate in bid-to-kickoff handoffs with the regional Project Manager on awarded projects. Walk through scope assumptions, contingency rationale, and change-order positioning.")
    bullet(doc, "Remain available to the project management team for post-award clarification on bid-stage assumptions. Continuity from bid to delivery protects margin.")

    # === AUTHORITY MATRIX ===
    section(doc, "Authority Matrix")
    body(doc,
         "Authority at this seat is centred on bid preparation, scope confirmation, and subcontractor "
         "coordination. Final pricing commitment, go / no-go decisions, and methodology authority sit with "
         "the Lead Estimator.")

    auth_rows = [
        ["Bid preparation " + EM + " takeoffs, cost buildups, package assembly",
         "Full " + EM + " to the Lead Estimator's standard",
         "None"],
        ["Bid submission and final pricing commitment",
         "None " + EM + " Lead Estimator review and co-sign required on every bid",
         "All bids " + EN + " Lead Estimator"],
        ["Pricing methodology, contingency, markup, overhead application",
         "Apply firm standard as set by Lead Estimator",
         "Deviations or judgment calls " + EN + " Lead Estimator"],
        ["Subcontractor selection from approved vendor list",
         "Full",
         "New subcontractor relationships " + EN + " Lead Estimator"],
        ["Subcontractor bid evaluation and recommendation",
         "Full",
         "Non-standard scope or pricing " + EN + " Lead Estimator"],
        ["Bid clarification responses " + EM + " technical and scope",
         "Full",
         "Commercial, strategic, or relationship-flagged " + EN + " Lead Estimator"],
        ["Site visits and pre-bid walkthrough attendance",
         "Full",
         "None"],
        ["Change-order positioning and exclusions language in bid",
         "Apply firm standard",
         "Atypical scope " + EN + " Lead Estimator"],
        ["Go / no-go recommendation on assigned pursuits",
         "Full " + EM + " recommend with rationale",
         "Final go / no-go owned by Lead Estimator"],
        ["Client or GC commercial commitments beyond scope",
         "None",
         "All " + EN + " Lead Estimator"],
        ["Discount authority on bid pricing",
         "None",
         "All " + EN + " Lead Estimator"],
        ["Bid archive and pricing record-keeping",
         "Full",
         "None"],
    ]
    make_table(
        doc,
        ["Decision Area", "Estimator Authority", "Escalation Trigger"],
        auth_rows,
        col_widths_in=[2.8, 2.3, 1.6],
    )

    # === SUCCESS METRICS ===
    section(doc, "Success Metrics")
    body(doc, "The Estimator's performance is reviewed monthly against:")
    bullet(doc, "**Bid response time** " + EM + " submission against client deadline; trend over rolling quarter. Late bids are a leading indicator of preparation breakdown.")
    bullet(doc, "**Bid quality** " + EM + " accuracy of takeoffs, completeness of cost buildups, clarity of scope assumptions and exclusions. Measured through Lead Estimator review and post-close margin variance.")
    bullet(doc, "**Standards adherence** " + EM + " bids prepared to firm methodology, templates, and quality gates. Pricing logic consistent across the Estimator's bid output.")
    bullet(doc, "**Throughput** " + EM + " bid volume completed against capacity targets. Pace matters; rushed bids and missed bids both hurt the firm.")
    bullet(doc, "**Margin-at-close vs margin-at-bid (assigned bids)** " + EM + " variance on completed projects the Estimator priced. Joint review with the Lead Estimator. Names where bid pricing held and where it slipped.")
    bullet(doc, "**Subcontractor relationship management** " + EM + " quality of vendor responses, fairness of treatment, on-time quotes coming back. Suppliers remember how they are treated at the bid table.")
    bullet(doc, "**Standards contribution** " + EM + " improvement opportunities surfaced and adopted into firm estimating practice. The bench raises the standards too, not just the Lead Estimator.")
    if is_ab:
        bullet(doc, "**Alberta network development** " + EM + " consulting engineer and MC relationships established and active. Measured by named relationships, repeat bid invitations, and consulting engineer engagement cadence.")

    # === QUALIFICATIONS ===
    section(doc, "Qualifications & Experience")

    region_market = "Alberta market" if is_ab else "British Columbia market"
    region_network = "Alberta" if is_ab else "BC"

    subsection(doc, "Required")
    bullet(doc, "Minimum 3 years of estimating experience in building controls, BMS, mechanical contracting, electrical contracting, or an adjacent construction trade.")
    bullet(doc, "Working knowledge of construction methods, materials, and labour costs in the **" + region_market + "**, including familiarity with regional code, supplier landscape, and consulting engineer practices.")
    bullet(doc, "Proficiency in reading and interpreting construction blueprints, specifications, and consulting engineer drawings.")
    bullet(doc, "Strong analytical and mathematical skills; rigorous attention to detail on takeoffs and pricing buildups.")
    bullet(doc, "Proficiency with estimating software (Procore, Bluebeam, Sage Estimating, or equivalent) and bid-package management tools.")
    bullet(doc, "Clear written and verbal communication; ability to translate between field, engineering, and client audiences.")
    bullet(doc, "Negotiation skills and sound judgment on subcontractor-bid evaluation.")
    bullet(doc, "Valid Canadian driver's license and access to reliable transportation.")
    if is_ab:
        bullet(doc, "Demonstrated ability to work independently in a remote setting while maintaining strong communication discipline with a head-office team.")

    subsection(doc, "Preferred")
    bullet(doc, "Post-secondary education in construction management, engineering, or related field.")
    bullet(doc, "Prior controls-trade or BMS estimating experience.")
    bullet(doc, "Established network of mechanical contractors, consulting engineers, and building owners in **" + region_network + "**.")
    bullet(doc, "Familiarity with project management and job-costing platforms (SiteMax, Procore, Sage Estimating, or equivalent) used by Genesis's downstream delivery teams.")
    bullet(doc, "Experience working within a multi-region or multi-office estimating function.")
    bullet(doc, "Track record of building pricing accuracy through post-close margin discipline.")

    # === BEHAVIOURAL COMPETENCIES ===
    section(doc, "Behavioural Competencies")
    body(doc, "These are the behaviours expected in role and the spine of every coaching 1:1.")

    comp_rows = [
        ["**Runs to the standard**",
         "Bids are prepared to Genesis's documented methodology, templates, and quality gates " + EM + " consistently. New pricing libraries are adopted. Standards are followed even when the bid clock is tight.",
         "Improvises methodology under deadline. Re-derives pricing logic per bid. Treats standards as suggestions when convenient."],
        ["**Surfaces concerns early**",
         "Scope ambiguities, pricing pressure, and supplier risks are raised to the Lead Estimator in the next daily sync " + EM + " not in the bid-day rush. The Lead Estimator sees the problem with time to act, not time to scramble.",
         "Buries known scope gaps to keep the bid moving. Discovers problems on submission day. " + LDQ + "I figured I could work around it" + RDQ + " mindset."],
        ["**Holds pricing discipline under pressure**",
         "When the bid clock compresses, pricing buildup integrity is protected. Contingency stays where the methodology puts it. Pressure points are surfaced; not absorbed silently into margin.",
         "Drops contingency to make the bid clock. Trims margin to match a competitor's signal without surfacing the trade-off. Treats " + LDQ + "price to win" + RDQ + " as a reflex."],
        ["**Calm under bid pressure**",
         "Submission deadlines land; the demeanor on bid day matches a normal Tuesday. Clear-headed under pressure. Hands off clean bid packages even on tight cycles.",
         "Visible reactivity under deadline. Pulls the Lead Estimator into firefighting by tone. Hands off rushed, gappy bid packages because " + LDQ + "we ran out of time" + RDQ + "."],
        ["**Closes the margin loop**",
         "Post-close margin review is participated in actively on assigned bids. Variance is named, owned, and turned into a methodology insight. Repeat-mistakes are caught in the second-time-around, not the fifth.",
         "Bid, win, move on. Treats the bid as the deliverable instead of the post-close margin as the deliverable. The same pricing miss recurs across bids before anyone names it."],
        ["**Treats suppliers as long-term partners**",
         "Subcontractors and suppliers are managed professionally " + EM + " fair treatment, clear scope, timely responses. Trust travels across bids. Genesis's bid table earns priority response from quality subs because of how the Estimator runs the relationship.",
         "Pings subs for prices then ghosts them. Plays vendors against each other for short-term gain. Burns a relationship for one bid."],
        ["**Genesis-mindset**",
         "Asks " + LDQ + "is this bid right for Genesis?" + RDQ + " not just " + LDQ + "can I price this in time?" + RDQ + " Recommends go / no-go with firm-level reasoning. Reads the trade-off between volume and margin in the firm's current cycle.",
         "Treats every bid as an isolated event. Misses the trade-off between volume now and margin discipline later. Walks into Lead Estimator meetings with bid lists to be triaged, not recommendations."],
    ]
    make_table(
        doc,
        ["Competency", "Looks Like", "Does Not Look Like"],
        comp_rows,
        col_widths_in=[1.7, 2.5, 2.5],
    )

    # === WORK ENVIRONMENT & TRAVEL ===
    section(doc, "Work Environment & Travel")
    if is_ab:
        bullet(doc, "Home-based in Alberta. Greater Edmonton or Greater Calgary preferred for proximity to the dominant Alberta MC and consulting engineer markets; other Alberta locations considered.")
        bullet(doc, "Quarterly travel to Kelowna headquarters for in-person bid-strategy reviews, leadership offsite participation, and team alignment " + EM + " typically 2" + EN + "3 days per visit.")
        bullet(doc, "Site visits and pre-bid walkthroughs across Alberta as bids require.")
        bullet(doc, "Periodic travel within Alberta for project-specific consulting engineer engagement and relationship development.")
        bullet(doc, "Industry event attendance " + EM + " MCA Alberta, ASHRAE Alberta chapters, and equivalent regional functions " + EM + " at consulting engineer and MC level.")
    else:
        bullet(doc, "Based at Genesis's Kelowna headquarters office.")
        bullet(doc, "Daily in-person collaboration with the Lead Estimator and the engineering team.")
        bullet(doc, "Regular site visits and pre-bid walkthroughs across the Okanagan and the broader BC market as bids require.")
        bullet(doc, "Periodic travel to Metro Vancouver for joint bid strategy with the Regional Manager " + EM + " Metro Vancouver and the project team " + EM + " typically 1" + EN + "2 days per quarter.")
        bullet(doc, "Occasional travel to Alberta in support of the regional launch and joint bid strategy with the Alberta Estimator.")
        bullet(doc, "Industry event attendance " + EM + " VRCA, MCABC, ASHRAE, and equivalent regional functions " + EM + " at consulting engineer and MC level.")

    # === REMOTE WORK STANDARDS (Alberta only) ===
    if is_ab:
        section(doc, "Remote Work Standards")
        body(doc,
             "This role is structured for remote work in Alberta with regular Kelowna engagement. The "
             "expectations below are part of the role's design, not optional add-ons.")
        bullet(doc, "**Home office:** dedicated, quiet workspace with reliable high-speed internet and capacity for confidential bid material handling. Genesis provides primary workstation, monitors, and required software licenses; equipment list confirmed in offer letter.")
        bullet(doc, "**Daily availability window:** aligned to Pacific Time business hours for overlap with Kelowna HQ. Mountain Time hours adjusted accordingly to maintain a minimum five-hour overlap with HQ working hours each day.")
        bullet(doc, "**Daily communication cadence:** 15-minute morning sync with the Lead Estimator (Microsoft Teams or equivalent); attendance at the weekly Genesis estimating stand-up; weekly 1:1 with the Lead Estimator.")
        bullet(doc, "**Confidentiality and data handling:** confidential bid documents, pricing libraries, subcontractor pricing, and client material handled exclusively on Genesis-issued equipment over secured access.")
        bullet(doc, "**In-person engagement:** quarterly travel to Kelowna HQ (2" + EN + "3 days per visit); periodic Alberta-side site visits and consulting engineer engagement as bids require; in-person attendance at Genesis's quarterly leadership reviews.")
        bullet(doc, "**Expense reimbursement:** travel, mileage, professional dues, and approved development per Genesis policy. Detailed in offer letter.")

    # === FIRST 90 DAYS (Alberta only) ===
    if is_ab:
        section(doc, "First 90 Days " + EM + " Alberta Launch")
        body(doc,
             "This role is being hired into the launch of Genesis's Alberta operation. The first 90 days run "
             "as a structured onboarding under the Lead Estimator's direct coaching, with progression from "
             "supervised to independent regional bid preparation. The Alberta launch context " + EM + " "
             "building consulting engineer and MC network relationships, mapping Alberta-specific code and "
             "supplier landscape " + EM + " runs in parallel to the technical onboarding.")

        subsection(doc, "First 30 Days")
        bullet(doc, "Daily working sessions with the Lead Estimator on Genesis's pricing methodology, takeoff conventions, and bid-package templates.")
        bullet(doc, "Shadow the Lead Estimator's current pursuits to learn Genesis's pricing logic in practice.")
        bullet(doc, "Estimating archive review " + EM + " completed bids, post-close margin reviews, standards documentation.")
        bullet(doc, "Cadence installed " + EM + " daily sync, weekly 1:1, weekly Genesis estimating stand-up attendance.")
        bullet(doc, "Minimum one week in Kelowna for in-person ramp; specific cadence and duration confirmed at hire.")
        bullet(doc, "Begin mapping the Alberta consulting engineer, MC, and supplier network.")

        subsection(doc, "Days 30" + EN + "60")
        bullet(doc, "Begin preparing assigned bids under the Lead Estimator's direct supervision and co-review.")
        bullet(doc, "Co-attend pre-bid meetings and consulting engineer engagements alongside the Lead Estimator where geography permits.")
        bullet(doc, "First subcontractor bid evaluation runs delivered to the Lead Estimator with rationale and recommendation.")
        bullet(doc, "Standards adherence reviewed against first wave of prepared bids.")
        bullet(doc, "Document Alberta-specific code, supplier, and subcontractor variances against Genesis's BC operating context " + EM + " feeds back into firm estimating standards.")

        subsection(doc, "Days 60" + EN + "90")
        bullet(doc, "Independent bid preparation with Lead Estimator co-sign for commitment.")
        bullet(doc, "First post-close margin review delivered on an assigned bid (joint with Lead Estimator).")
        bullet(doc, "Established cadence of communication with Kelowna HQ confirmed and running.")
        bullet(doc, "One go / no-go recommendation owned by the Estimator that the Lead Estimator accepts as Genesis's posture on the pursuit.")
        bullet(doc, "First Alberta-side pre-bid meeting attended independently as Genesis's voice on a bid; report-out to the Lead Estimator.")
        bullet(doc, "Alberta consulting engineer network engagement underway " + EM + " named relationships, scheduled engagements.")

    # === COMPENSATION FRAMEWORK ===
    section(doc, "Compensation Framework")
    bullet(doc, "**Structure:** base salary plus performance variable.")
    bullet(doc, "**Variable tied to:** bid throughput against capacity targets, margin-at-bid quality on assigned pursuits, and standards adherence. Specific weighting confirmed at structure finalization.")
    bullet(doc, "**Phone / professional development:** included; specifics confirmed at structure finalization. Professional development allowance covers estimating-software training, industry conferences, and relevant certifications.")
    if is_ab:
        bullet(doc, "**Remote work allowance:** home office stipend and equipment provisioning per Genesis policy. Quarterly travel to Kelowna HQ funded by Genesis.")
    bullet(doc, "**Review cadence:** annual, October; informal mid-year touch in April.")
    bullet(doc, "**Long-term incentive eligibility:** as Genesis formalizes a multi-year incentive plan, this role is eligible.")

    # === PERFORMANCE REVIEW & ROLE CONFIRMATION ===
    section(doc, "Performance Review & Role Confirmation")
    if is_ab:
        bullet(doc, "**30-day check-in** " + EM + " Lead Estimator and Estimator review onboarding deliverables (cadence installed, methodology learned, first bids shadowed, Kelowna in-person ramp complete).")
        bullet(doc, "**90-day check-in** " + EM + " Lead Estimator and Estimator review the full onboarding arc against milestones; first independent bid preparation and first post-close margin review.")
        bullet(doc, "**Six-month role confirmation review** " + EM + " formal review six months from start date. Outcome is one of: role confirmed (default expectation), role confirmed with development plan, role not yet confirmed " + EM + " extended review. This is a fairness mechanism, not a probationary trap. Both parties walk in with prepared input.")
    bullet(doc, "**Annual performance review** " + EM + " every October, against the full Success Metrics scorecard.")

    # === GROWTH PATHWAY ===
    section(doc, "Growth Pathway")
    body(doc,
         "The Estimator role sits on Genesis's pre-construction and estimating track. Strong performance in "
         "this seat positions the incumbent for progression to **Senior Estimator** " + EM + " taking on more "
         "complex pursuits, contributing to standards development, and beginning to coach incoming junior "
         "estimating support " + EM + " and on a longer horizon, toward the Lead Estimator seat itself as "
         "Genesis scales the estimating function across regions. The role's depth across bid preparation, "
         "subcontractor management, and consulting engineer engagement makes it one of the foundational seats "
         "Genesis develops talent from as the firm grows past $10M revenue.")

    return doc


def build():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    out_kelowna = OUT_DIR / "Estimator-Kelowna-v1.docx"
    out_alberta = OUT_DIR / "Estimator-Alberta-Remote-v1.docx"
    assert_no_legacy_segment(out_kelowna)
    assert_no_legacy_segment(out_alberta)

    doc_k = build_jd("kelowna")
    doc_k.save(out_kelowna)

    doc_a = build_jd("alberta")
    doc_a.save(out_alberta)

    return out_kelowna, out_alberta


if __name__ == "__main__":
    paths = build()
    for p in paths:
        print(f"Wrote: {p}")
