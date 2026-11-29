"""
Build the Genesis Decision-Making Tree, v1 - the "if this, then who" routing
register Joshua committed to at the Leadership Summit (Day 1 morning 03:17,
Day 2 afternoon 46:07).

Organized by trigger (what lands on someone's desk), not by seat. Every
branch routes to a decider, the people consulted and informed, the stage from
the Delegation Register, and the document the rule already lives in. Nothing
here is new authority: the register reads the Authority Matrix, the Delegation
Register, the Owner Accountability Document, the job descriptions, the SOP
library, the Operating Cadence v3 and the summit decisions, and puts them in
routing order. Where the room did not settle something, it is listed under
Open for January rather than invented.

Scope decisions (Joshua, 25 Nov 2026): leadership-team audience first, written
so it can go to the whole office without a rewrite; register now, visual map
after; this document is the master and the Owner Accountability "where to take
things" table points to it; the open thresholds stay open for the January
quarterly meeting.

Canonical Genesis Word format via scripts/jirah_docx.py.
"""

import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from docx.enum.section import WD_ORIENT
from docx.shared import Inches

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    EN, new_genesis_doc, title, subtitle, section, subsection, body, bullet,
    make_table, force_field_update,
)

# Landscape letter. The register tables carry six columns and need the
# width; the Genesis margins (0.9 left/right) are kept, giving 9.2 in usable.
# The shared footer is a centred "Page X of Y" with no logo or tab stops, so
# it needs no adjustment for the wider page.
PAGE_W, PAGE_H = 11.0, 8.5


def make_landscape(doc):
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width = Inches(PAGE_W)
    sec.page_height = Inches(PAGE_H)
    return doc

OUT_PATH = (
    ACTIVE_CLIENTS
    / "Genesis Systems"
    / "07 - Deliverables"
    / "Drafts"
    / "Genesis-Decision-Making-Tree-v1.docx"
)
assert_no_legacy_segment(OUT_PATH)

COLS = ["If this lands on your desk", "Then who decides", "Consulted",
        "Informed", "Stage", "Written in"]
WIDTHS = [2.2, 1.85, 1.5, 1.3, 1.0, 1.35]   # sums to 9.2 in

DWC = "Decide with consultation"
DAI = "Decide and inform"
REC = "Recommend"
OWN = "Owner"
OPEN = "Open " + EN + " January"

AUTH = "Authority Matrix GC-DOC-AUTH-001"


def section_break(doc, text):
    section(doc, text)
    doc.paragraphs[-1].paragraph_format.page_break_before = True


def branch(doc, heading, lead, rows):
    subsection(doc, heading)
    if lead:
        body(doc, lead)
    make_table(doc, COLS, rows, col_widths_in=WIDTHS)


# ---------------------------------------------------------------- branches

A_PRICING = [
    ["A new-construction bid from a plan room or a general contractor",
     "Lead Estimator prices and signs, up to $1,500,000 project value. Above that the Owner co-signs.",
     "Regional Manager, for the capacity hold on any bid above $500,000 (can the region build it). Senior Controls Technologist for controls effort.",
     "Owner, in the weekly one-to-one. Regional Managers and Office Manager after the price goes out.",
     DWC + " now; " + DAI + " as the pattern settles",
     "Lead Estimator and Estimator job descriptions; " + AUTH + "; GC-SOP-ESTIMATING-001"],
    ["A full retrofit, or an integration job outside what Genesis has built before",
     "Lead Estimator prices. Technical and Engineering Lead (Lance, interim) holds the technical go or no-go.",
     "Senior Controls Technologist in the region.",
     "Regional Manager.",
     DWC,
     "Senior Controls Technologist and Technical and Engineering Lead job descriptions; summit Day 1"],
    ["A preventative-maintenance contract or a one-off service proposal",
     "Service and Warranty Lead signs up to $10,000. From $10,001 to $25,000 a year the Regional Manager countersigns. Above $25,000 the Regional Manager signs and the Owner reviews the first several.",
     "Estimating, when the scope is really a retrofit.",
     "Regional Manager, in the monthly service and warranty review.",
     DWC,
     "Service and Warranty Lead job description; GC-SOP-SERVICE-007"],
    ["A change order, request for information or site instruction on a live project after drawings are issued for construction",
     "Project Manager prices it in full and accepts up to $10,000 per change order. Above that, the Regional Manager, jointly with the Lead Estimator when the scope crosses into estimating.",
     "Lead Estimator, only when the pricing is unusual or outside the Project Manager's confidence.",
     "Lead Estimator on routine pricing. Regional Manager and Office Manager after the decision.",
     DAI,
     "Project Manager job description; GC-SOP-OFFICE-002; summit Day 1 afternoon"],
    ["A full drawing set reissued after award (major redesign or scope re-baseline)",
     "Back to the Lead Estimator. The Project Manager re-engages once the reissue is priced.",
     "Project Manager, for what has already been built.",
     "Regional Manager.",
     DWC,
     "Project Manager job description"],
    ["A client asking for a price with no drawings and no clear scope",
     "Nobody prices it yet. The person it landed on asks what exactly is being priced, then routes it by the rows above.",
     EN, EN, EN,
     "Summit Day 1 morning (the conversation that started this page)"],
]

B_BID = [
    ["Should we bid this?",
     "Lead Estimator, at or below the bid threshold. Strategic or relationship-flagged pursuits are joint with the Owner.",
     "Regional Managers (capacity and timing), Senior Controls Technologist (can we engineer it), the forecast. Criteria named in the room: capacity, pipeline timing, staffing, project fit, likelihood of award.",
     "Owner in the weekly one-to-one. Monthly bid-strategy review.",
     DWC,
     "Lead Estimator and Regional Manager job descriptions; summit Day 1 afternoon"],
    ["A contractor who keeps asking for prices and never awards",
     "Lead Estimator. Qualify first: are we a genuine contender or a price check? Then move them to no-response with the reason written down.",
     "Regional Manager, where the relationship is theirs.",
     "Owner.",
     DAI,
     "Summit Day 1 afternoon; Lead Estimator job description"],
    ["A bid that only works below target margin",
     OPEN + ". Proposed: a named exception, approved by the Owner with the reason written down.",
     EN, EN, OPEN,
     "Summit run sheet (proposed, not yet adopted)"],
    ["A bid that needs a regional capacity hold",
     "Regional Manager confirms the region can deliver before submission. Price stays the Lead Estimator's.",
     "Project Manager on current load.",
     "Lead Estimator.",
     DAI,
     "Estimator job description; Regional Manager job descriptions"],
]

C_AWARD = [
    ["The contract comes in",
     "The Lead Estimator's job ends at contract. The Project Manager is accountable from here. The Regional Manager names the pod (Project Manager, Senior Controls Technologist, Lead Foreperson) at award.",
     "Lead Estimator on scope, assumptions, contingency and change-order positioning.",
     "Office Manager, so the job number and systems exist.",
     DAI,
     "GC-SOP-PM-002; GC-SOP-OFFICE-005; Project Manager job description"],
    ["The bid-to-kickoff handoff",
     "Lead Estimator leads it; Project Manager receives it. Timing is open for January: five business days (job description) or two weeks (summit).",
     "Senior Controls Technologist, Lead Foreperson.",
     "Regional Manager.",
     DAI,
     "GC-SOP-PM-002; Lead Estimator job description; Operating Cadence v3 open items"],
    ["Submittals, drawings and requests for information",
     "Project Manager is accountable for the submittal package. The Senior Controls Technologist produces the drawings.",
     "Lead Estimator only on a scope question.",
     "Nobody routinely. The Lead Estimator is off submittal notifications.",
     DAI,
     "GC-SOP-PM-001; summit Day 1 afternoon"],
    ["Long-lead equipment to order at award (controllers, supervisors, gateways)",
     "Project Manager, inside purchasing authority. Goes to the money branch below.",
     "Office Manager at $20,000 and above.",
     "Regional Manager.",
     DWC,
     "GC-SOP-PM-010"],
]

D_MONEY = [
    ["Project materials to meet schedule",
     "Project Manager up to $10,000 per transaction. Above that, the Regional Manager.",
     "Office Manager on any bill-of-material purchase of $20,000 or more, for the cash-flow view. Not for the $300 or the $3,000 order.",
     "Regional Manager.",
     DWC,
     "GC-SOP-PM-010; summit Day 1 afternoon ($20,000 locked in the room)"],
    ["Parts, tools, materials or subcontractor services for the region",
     "Regional Manager up to $15,000 per transaction. Above that, the Owner.",
     "Office Manager above $20,000.",
     "Owner.",
     DWC,
     "Regional Manager job descriptions; Delegation Register"],
    ["Small spend on site",
     "Lead Foreperson up to $500 in consumables. Project Manager up to $1,000 in project tools. Service Technician up to $1,000 in parts to finish a call. Above each limit, the next seat up.",
     EN,
     "Project Manager.",
     DAI,
     "Lead Foreperson, Project Manager and Service Technician job descriptions"],
    ["Making it right with a client (goodwill, quick fixes, concessions)",
     "Service Technician: thirty minutes of goodwill work. Service and Warranty Lead up to $100. Project Manager up to $300. Regional Manager up to $5,000. Above that, the Owner.",
     EN,
     "Regional Manager.",
     DAI,
     "Job descriptions as named; " + AUTH],
    ["Paying an approved, budgeted invoice",
     "Office Manager up to $100,000 per transaction. Above that, the Owner. Anything unbudgeted is the Owner's at any amount.",
     EN,
     "Owner, in the weekly receivables and payables note.",
     DAI,
     "Office Manager job description; GC-SOP-OFFICE-009; Delegation Register"],
    ["Moving cash between accounts",
     "Office Manager up to $25,000. Above that, or cross-border, the Owner.",
     EN, "Owner.", DAI,
     "Office Manager job description"],
    ["Software, licences and subscriptions",
     "Senior Controls Technologist up to $250 per licence or annual contract. Above that, Regional Manager and Office Manager together. Technical and Engineering Lead up to $1,000 inside the engineering budget once confirmed.",
     "Controls Technologist recommends.",
     "Office Manager.",
     DWC,
     "Senior Controls Technologist, Controls Technologist and Technical and Engineering Lead job descriptions"],
    ["Computers and hardware inside the replacement plan",
     "IT Lead up to $2,500 per transaction. Above that, the Office Manager.",
     EN, "Office Manager.", DAI,
     "IT Lead job description"],
    ["Vehicles, leases, major capital, anything not in the budget",
     "Owner. Not delegated at any size.",
     "Office Manager, Regional Manager.",
     EN, OWN,
     "Delegation Register; Owner Accountability Document"],
]

E_SERVICE = [
    ["A service call, a warranty question or a client asking about a maintenance contract",
     "Service and Warranty Lead takes the intake and dispatches to the regional service technician.",
     "Senior Controls Technologist when remote access or programming is needed. Project Manager when it is a warranty item on a project not yet closed.",
     "Regional Manager, in the monthly service and warranty review.",
     DAI,
     "GC-SOP-SERVICE-002; GC-SOP-SERVICE-004; Service and Warranty Lead job description"],
    ["Is it warranty or is it billable?",
     "Service and Warranty Lead. Inside warranty it is project cost and the Project Manager is told. Outside warranty it is billable service.",
     "Project Manager.",
     "Office Manager, for billing.",
     DAI,
     "GC-SOP-SERVICE-004"],
    ["A service visit that turns into a retrofit",
     "Back to the pricing branch. Estimating prices it, not the service seat.",
     "Service and Warranty Lead on what was found on site.",
     "Regional Manager.",
     DWC,
     "Summit Day 1 morning"],
    ["A client asking for a discount on service",
     "Ten percent standard on signed contracts is fixed. The Service and Warranty Lead may add up to five percent more on total contract value. Hourly rates change only by the Owner.",
     EN,
     "Regional Manager.",
     DAI,
     "GC-SOP-SERVICE-007; Delegation Register"],
    ["A service request that reaches anyone else first",
     "Route it to the Service and Warranty Lead the same day. Do not dispatch around the seat.",
     EN, EN, EN,
     "Summit Day 1 morning"],
]

F_BILLING = [
    ["Progress billing on a project",
     "Project Manager: labour hours and material against estimate reported by the 10th, billing by the 15th. Regional Manager accountable for margin.",
     "Office Manager on the invoice package each client requires.",
     "Office Manager receives and issues.",
     DAI,
     "GC-SOP-PM-003; GC-SOP-OFFICE-003; Operating Cadence v3"],
    ["Time-and-material billing",
     "Office Manager, on a fixed deadline immediately after progress billing.",
     "Project Manager and Lead Foreperson for hours and materials.",
     "Regional Manager.",
     DAI,
     "Summit Day 2 (Office Manager commitment); GC-SOP-OFFICE-001"],
    ["A deductive change order or a credit owed to the client",
     "Project Manager captures it and sends it to the Office Manager before the next billing.",
     EN,
     "Regional Manager.",
     DAI,
     "GC-SOP-OFFICE-002"],
    ["Month-end close and the monthly financial update",
     "Office Manager to the Owner. A draft is acceptable; the date is not negotiable.",
     "External accountant on tax and allocation questions.",
     "Leadership team, through the regional view.",
     DAI,
     "GC-SOP-OFFICE-009; Operating Cadence v3"],
    ["A receivable that is aging",
     "Office Manager raises it with a proposed action the moment it crosses the threshold. The Project Manager makes the client call; the Regional Manager steps in if it stalls.",
     "Project Manager.",
     "Owner, weekly.",
     DAI,
     "Office Manager job description; weekly receivables and payables note"],
]

G_PEOPLE = [
    ["Hiring trade and field staff inside the approved headcount",
     "Regional Manager recommends; Owner decides. Moves to the Regional Manager deciding after consultation once the role-confirmation review passes and two consecutive quarters hit the regional margin target.",
     "Project Manager on the need.",
     "Office Manager, for onboarding and payroll.",
     REC + " today",
     "Delegation Register; Regional Manager job descriptions"],
    ["Hiring a Project Manager, Senior Controls Technologist or Service Technician",
     "Owner decides; Regional Manager recommends.",
     "Lead Estimator or Technical and Engineering Lead as the seat requires.",
     "Office Manager.",
     REC,
     "Delegation Register"],
    ["Adding a seat that is not in the plan; senior pay; the pay structure",
     "Owner. Not delegated.",
     "Regional Managers, Office Manager.",
     EN, OWN,
     "Delegation Register; Owner Accountability Document"],
    ["Discipline, up to and including a final written warning",
     "Regional Manager jointly with the Owner today. Moves to the Regional Manager after consultation on the same condition as hiring.",
     "Office Manager, for the record and the compliance check (Rascal HR).",
     EN,
     "Joint today",
     "Delegation Register"],
    ["Letting someone go",
     "Owner, with the Regional Manager. Moves one full stage behind hiring, on purpose.",
     "Office Manager; external HR counsel through Rascal where needed.",
     EN, OWN,
     "Delegation Register"],
    ["An apprentice's hours, schooling and pay step",
     "Office Manager tracks hours and school completion and triggers the pay step. Project Manager schedules work and school around the load. Regional Manager is accountable for the apprentice's development.",
     "Lead Foreperson on readiness.",
     "Owner, when a pay step lands.",
     DAI,
     "Summit Day 1 afternoon; Office Manager and Project Manager job descriptions"],
    ["A vacation request",
     "The person's own leader approves: Regional Manager for project and field staff, Lead Estimator for estimators, Office Manager for office staff. Requests for the following year go in between 15 November and 31 December and are looked at together.",
     "Project Manager on coverage.",
     "Office Manager, for the record.",
     DAI,
     "Vacation Policy, effective 15 November 2026"],
    ["A performance or development conversation",
     "The person's own leader: Regional Manager, Lead Estimator or Office Manager for their direct reports. The annual touch point is in October; career conversations happen when they are needed, not on a calendar.",
     "Owner, on a career move.",
     "Office Manager, for the file.",
     DAI,
     "Annual Review Reviewer Guide and Form (draft); Operating Cadence v3"],
    ["Pay, benefits, expenses or employment records",
     "Office Manager. Rascal HR for compliance questions.",
     EN,
     "Regional Manager where it affects a crew.",
     DAI,
     "Owner Accountability Document; Office Manager job description"],
    ["A problem with your own manager",
     "Owner, directly.",
     EN, EN, OWN,
     "Owner Accountability Document"],
    ["Something you believe is unsafe, unethical or illegal",
     "Owner, directly, always. This one never routes through anyone and never waits.",
     EN, EN, OWN,
     "Owner Accountability Document"],
    ["Someone saying they would consider moving to Calgary",
     "Owner holds the one-to-one, to separate real commitment from willingness to consider.",
     "Regional Manager on backfill before anyone moves.",
     "Lead Estimator, if the seat is estimating.",
     OWN,
     "Summit Day 2 (Owner commitment)"],
]

H_BORROW = [
    ["A project needs people the region does not have this week",
     "The two Project Managers coordinate. The Regional Managers settle anything contested in the weekly cross-regional sync.",
     "Technical and Engineering Lead when it is a technologist. Lead Estimator only when logistics such as trailer movement are affected.",
     "Owner, in the cross-regional sync.",
     DAI,
     "Summit Day 1 afternoon; Operating Cadence v3"],
    ["A foreperson being asked to work in another region",
     "Regional Manager of the home region. Forepersons stay anchored; cross-region moves are temporary relief, not reassignment.",
     "Project Manager.",
     "Office Manager, for travel and pay.",
     DWC,
     "Summit Day 1 morning"],
]

I_SAFETY = [
    ["An unsafe condition on site",
     "Anyone stops the work. Absolute, no threshold, never questioned. Then the Lead Foreperson, then the Regional Manager.",
     EN,
     "Project Manager the same day.",
     "Everyone",
     "Every field job description; GC-SOP-SAFETY-001; Owner Accountability Document"],
    ["The safety program: manual, training, certificates, toolbox records",
     "Regional Manager is accountable until a Safety Officer addendum is signed in each region. Project Managers execute it on site.",
     "Lead Foreperson.",
     "Owner.",
     DWC,
     "Delegation Register; summit Day 1 afternoon"],
    ["An incident or near miss",
     "Lead Foreperson reports to the Project Manager and the Regional Manager the same day. The Regional Manager informs the Owner.",
     EN,
     "Office Manager, for WorkSafeBC and the record.",
     DAI,
     OPEN + ": reporting line proposed here, not yet written anywhere"],
    ["A client or general contractor asking for safety documentation",
     "Project Manager supplies it from the regional program.",
     "Regional Manager if it does not exist yet.",
     EN, DAI,
     "GC-SOP-FIELD-001"],
]

J_UNSURE = [
    ["It is not on this page",
     "Start with your own leader. If it would create an obligation (money, a hire, a contract, a promise to a client) it is the Owner's until it is written here.",
     EN, EN, EN,
     "Owner Accountability Document"],
    ["Two seats both think they own it",
     "Functional ownership decides: the seat whose job description carries the accountability. Consensus is not required.",
     EN,
     "Owner, if it recurs.",
     EN,
     "Summit Day 2 morning"],
    ["You decided, and it turns out it should have been someone else's call",
     "Tell them. A correction is a learning moment for next time, not a reversal of the decision.",
     EN, EN, EN,
     "Summit Day 1 morning"],
    ["You are consulted today and want to move to informing",
     "Raise it in your weekly one-to-one with the Owner. The stage moves when the Delegation Register condition is met, not when the question stops being asked.",
     EN, EN, EN,
     "Delegation Register"],
]

NEVER = [
    "Anything with material legal, financial or reputational exposure.",
    "Adding a role that is not in the approved plan.",
    "Senior compensation and the firm-wide pay structure.",
    "Pricing and commercial policy, including the service rate card.",
    "Opening a region or a new line of business.",
    "Vehicle purchases, office leases and major capital.",
    "Membership of the leadership team.",
]

OPEN_ITEMS = [
    ["Is the Project Manager's $10,000 change-order limit final?",
     "In the Project Manager job description and the Authority Matrix; the matrix still lists it as unconfirmed. At the summit the answer was \"depends on the size and how comfortable they are.\"",
     "Trent"],
    ["Do we adopt the below-target-margin exception?",
     "Proposed in the summit run sheet: a named exception approved by the Owner with the reason written down. Not in any job description or the matrix; not discussed in the room.",
     "Trent and Trevor"],
    ["Do the Regional Managers review purchase orders above $5,000 or above $10,000?",
     "Open in the Authority Matrix.",
     "Trent"],
    ["Who signs owner approval above the Office Manager's $100,000 limit and the $25,000 treasury limit when Trent is unavailable?",
     "Open in the Authority Matrix.",
     "Trent"],
    ["Post-award handoff timing: five business days or two weeks?",
     "Project Manager job description says five business days; the summit said within two weeks or sooner.",
     "Derrick, Lance, Trevor"],
    ["Who owns safety, and at what allocation?",
     "Regional Managers until a Safety Officer addendum is signed. A candidate has raised his hand; allocation not set. Incident reporting line proposed on this page.",
     "Trent and Lance"],
    ["How is win rate measured?",
     "Two gates: Genesis carried on the price, and the mechanical contractor winning the job. The student bid log is the first version.",
     "Trevor"],
    ["Where are threshold changes raised?",
     "Weekly one-to-ones, the monthly leadership reviews, or direct to Trent. Open in the Authority Matrix.",
     "Trent"],
]


def build():
    doc = make_landscape(new_genesis_doc())
    title(doc, "DECISION-MAKING TREE")
    subtitle(doc, "If this, then who  |  Draft v1 for the leadership team  |  "
                  "Genesis Building Controls  |  December 2026")

    section(doc, "WHAT THIS PAGE IS FOR")
    body(doc, "At the Leadership Summit the question came up in the middle of the "
              "pricing conversation: if this lands on my table, then what? And if it "
              "goes there, then who? Genesis now has the pieces that answer it: the "
              "Authority Matrix, the Delegation Register, the Owner Accountability "
              "Document, sixteen job descriptions, the SOP library and the Operating "
              "Cadence. Each of them is organized by seat or by decision type. None of "
              "them is organized by what actually arrives. This page is.")
    body(doc, "Every branch below starts with the thing that landed, and routes it: "
              "who decides, who has to be consulted before they do, who is told "
              "afterwards, what stage of authority the decision sits at today, and "
              "the document where the rule is already written. Nothing here creates "
              "new authority. Where the leadership team has not settled a rule, it is "
              "listed under Open for January rather than guessed at.")
    body(doc, "This page is the master. Where the Owner Accountability Document's "
              "\"where to take things\" table and this page differ, this page wins "
              "and that table will be updated to point here.")

    subsection(doc, "The three stages")
    make_table(
        doc,
        ["Stage", "What it means"],
        [["Recommend", "The seat builds the case and brings a recommendation. The Owner decides."],
         ["Decide with consultation", "The seat decides, but must talk to the named person first. Consultation is mandatory, not a courtesy."],
         ["Decide and inform", "The seat decides and tells the named person afterwards."],
         ["Owner", "Not delegated. Comes to Trent at any size."]],
        col_widths_in=[2.0, 7.2],
    )
    body(doc, "Most consultations on this page are meant to become notifications "
              "over time. The stage moves when the condition in the Delegation "
              "Register is met, and it is reviewed every October.")

    subsection(doc, "The seats")
    make_table(
        doc,
        ["Seat", "Held by"],
        [["Owner", "Trent"],
         ["Office Manager", "Tanya"],
         ["Lead Estimator", "Trevor"],
         ["Regional Manager, Metro Vancouver", "Derrick"],
         ["Regional Manager, Okanagan, and interim Technical and Engineering Lead", "Lance"],
         ["Service and Warranty Lead", "Nathan"],
         ["Project Manager, Senior Controls Technologist, Lead Foreperson", "One of each per pod, named at award"]],
        col_widths_in=[5.0, 4.2],
    )

    section_break(doc, "THE BRANCHES")
    branch(doc, "A. A pricing request arrives",
           "The branch that started this page. The first question is always the "
           "same: what exactly is being priced, and at what point in the job?",
           A_PRICING)
    branch(doc, "B. A bid decision",
           "Selectivity became permission at the summit. Repeated bids to contractors "
           "who never award consume the capacity growth depends on.",
           B_BID)
    branch(doc, "C. A project is awarded",
           "The pod is named at award, not discovered when a shop-drawing request "
           "reveals that nobody has started.",
           C_AWARD)
    branch(doc, "D. Money goes out",
           "Two tables sit behind this branch in the Authority Matrix: who can create "
           "an obligation, and who can release payment. The Office Manager's limits "
           "are a control on spend, not a peer to the regional limits.",
           D_MONEY)
    branch(doc, "E. A service request arrives",
           "Service requests route through the Service and Warranty Lead, then to the "
           "regional service technician and the technical people they need.",
           E_SERVICE)
    branch(doc, "F. Billing and month end",
           "Month-end close is separate from project progress billing. The two were "
           "pulled apart at the summit on purpose.",
           F_BILLING)
    branch(doc, "G. People",
           "Hiring, discipline and termination sit on the delegation ladder and move "
           "stage by stage. Everything else in this branch is already in place.",
           G_PEOPLE)
    branch(doc, "H. Borrowing people across regions", None, H_BORROW)
    branch(doc, "I. Safety", None, I_SAFETY)
    branch(doc, "J. Not sure who", None, J_UNSURE)

    section_break(doc, "WHAT ALWAYS COMES BACK TO TRENT")
    body(doc, "Some things are not delegated at any size Genesis grows to. They are "
              "repeated here so that no branch above is read as an exception.")
    for item in NEVER:
        bullet(doc, item)

    section(doc, "OPEN FOR JANUARY")
    body(doc, "Eight questions the leadership team has not settled. The branches above "
              "carry them as open rather than filling in a number nobody agreed to. "
              "The quarterly leadership meeting in January opens against this list.")
    make_table(doc, ["Question", "Where it sits today", "Who settles it"],
               OPEN_ITEMS, col_widths_in=[3.0, 4.8, 1.4])

    section(doc, "HOW THIS PAGE IS KEPT")
    bullet(doc, "Reviewed every October alongside the Authority Matrix and the "
                "Delegation Register, when thresholds are checked against actual spend.")
    bullet(doc, "A change to any row is raised at the monthly leadership review or in "
                "the weekly one-to-one with the Owner, and written here before it is "
                "acted on.")
    bullet(doc, "The job descriptions carry the thresholds. This page carries the "
                "routing. Where they disagree, the job description is corrected, not "
                "this page quietly worked around.")
    bullet(doc, "A one-page visual map follows this register, built from the same "
                "branches, once the leadership team has agreed the rows.")
    bullet(doc, "Release to the whole office follows the January meeting, in the "
                "same words.")

    force_field_update(doc)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    print("Wrote:", OUT_PATH)


if __name__ == "__main__":
    build()
