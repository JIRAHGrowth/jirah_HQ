"""
Build the five Genesis binder sheets as standalone printable HTML.

One topic per document so each can be printed, punched and filed on its own:

    1. Accountability Map          title + butterfly spread (leadership | delivery)
    2. How Work Moves (RACI)       title + legend (left) facing the grid (right)
    3. Operating Cadence           title + one page
    4. Leadership Summit - Day 1   title + one page
    5. Leadership Summit - Day 2   title + one page

Pagination is set up for double-sided printing: page 1 is the title, pages 2 and
3 face each other across the binder gutter. See scripts/jirah_binder.py for why
these are portrait rather than landscape.

Content sources, all v2-accurate:
  - Accountability map, RACI legend and grid: Genesis-Org-Architecture-v2.docx
    (Service & Warranty Lead with Nathan named; the named-account estimating
    carve-out; the grid still flagged as unconfirmed).
  - Operating cadence: same document, Section 08.
  - Day 1 / Day 2 run sheets: build_genesis_leadership_summit.py, verbatim, so
    the binder sheet and the facilitator run sheet cannot drift apart.

Render each with:
    python scripts/html_to_pdf_jirah.py <html> <pdf>
"""

import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_binder import (  # type: ignore
    document, title_page, masthead, foot, table, note,
)

EM = "—"
EN = "–"
APOS = "’"
ARROW = "→"

OUT_DIR = (
    ACTIVE_CLIENTS / "Genesis Systems" / "07 - Deliverables" / "Drafts" / "Binder Sheets"
)
assert_no_legacy_segment(OUT_DIR)

FIRM = "Genesis Building Controls"
SUMMIT = "Leadership Summit " + EM + " 1" + EN + "2 October 2026, Kelowna"
FOOTER = "JIRAH Growth Partners " + EM + " prepared for Genesis Building Controls Ltd."


# ==========================================================================
# 1. ACCOUNTABILITY MAP  -  butterfly spread
# ==========================================================================

ACC_HEADERS = ["Seat", "Single-point accountable for", "Reports to", "Direct reports", "Primary measure"]
ACC_CLASSES = ["seat", "", "", "", ""]
ACC_WIDTHS = ["16%", "34%", "13%", "19%", "18%"]

ACC_LEADERSHIP = [
    ["Trent<small>Owner / GM</small>",
     "Firm direction, commercial policy, pricing, capital, brand, senior compensation, and net-new business development.",
     EM, "Derrick, Tanya, Lance, Trevor", "Revenue against the $10M milestone"],
    ["Derrick<small>RM " + EM + " Metro Vancouver</small>",
     "Metro Vancouver people, projects, service delivery, performance, and the trade bench.",
     "Trent", "Sr Controls Technologist, PM, Service & Warranty Lead",
     "Regional gross margin; WCB claim trend"],
    ["Tanya<small>Office Manager</small>",
     "That the numbers are right and the money moves " + EM + " receivables, payables, payroll, month-end close, statutory compliance, and HR administration across every region.",
     "Trent", "Admin bench as it forms", "Days-sales-outstanding"],
    ["Lance<small>RM " + EM + " Okanagan</small>",
     "Okanagan people, projects, performance, and the trade bench. Plus firm-wide technical standards as Technical Lead.",
     "Trent", "Sr Controls Technologist, PM",
     "Regional gross margin; inbound-call volume trend"],
    ["Trevor<small>Lead Estimator</small>",
     "The margin Genesis commits to at bid time, and which opportunities the firm pursues. All regions, subject to the named-account carve-out.",
     "Trent", "Estimators, all regions", "Margin-at-bid versus margin-at-close"],
    ["Nathan<small>Service & Warranty Lead</small>",
     "Service revenue Genesis is not yet capturing " + EM + " warranty conversion, existing-client expansion, and new service accounts.",
     "Derrick", "None at launch", "Service contracts signed"],
]

ACC_DELIVERY = [
    ["Senior Controls Technologist",
     "How a building behaves after handover, and how cleanly controls work travels from one project to the next.",
     "Regional Manager", "Controls Technologists in region", "Commissioning defect rate"],
    ["Project Manager",
     "Each project from post-award kickoff to substantial completion " + EM + " schedule, hours efficiency, submittal quality, change pricing, and the client relationship.",
     "Regional Manager", "Lead Foreperson", "Hours efficiency vs estimate; submittal completeness"],
    ["Estimator",
     "Priced bids produced to the Lead Estimator" + APOS + "s methodology and standards.",
     "Trevor", "None", "Bid response time; takeoff accuracy"],
    ["Controls Technologist",
     "Controls design and programming on assigned projects, to the documented standard.",
     "Sr Controls Technologist", "None", "On-spec delivery; rework rate"],
    ["Lead Foreperson",
     "Site execution, crew direction, safety on the tools, and crew time approval.",
     "Project Manager", "Electricians, apprentices", "Schedule adherence; safety incidents"],
    ["Controls Electrician",
     "Trade execution on assigned crews. Mentors apprentices and signs off their trade hours.",
     "Lead Foreperson", "None", "Installation quality; rework"],
    ["Apprentice", "Learning the trade and completing the apprenticeship.",
     "Lead Foreperson", "None", "Ticket progression; school completion"],
]


def build_accountability():
    p2 = (
        masthead("Accountability Map", "Tier 1 and Tier 2 " + EM + " ownership and the leadership team",
                 "Left of spread", ["Seats 1" + EN + "6 of 13"])
        + '<p class="lede">One sentence per seat, one primary measure per seat. If two seats could claim the same sentence, the structure is not finished.</p>\n'
        + table(ACC_HEADERS, ACC_LEADERSHIP, classes=ACC_CLASSES, widths=ACC_WIDTHS)
        + note("", "The named-account carve-out on estimating", [
            "The Lead Estimator is accountable for estimating in all regions. In practice a standing exception already runs: certain quoting profiles " + EM + " Bertram and Landmark among them " + EM + " route to Lance rather than sitting with Trevor.",
            "**The carve-out is by named account, not by volume.** Which accounts are on the list is confirmed at the monthly bid-strategy review. **Trevor remains accountable for the margin Genesis commits to on every bid**, including those Lance prices.",
        ])
        + foot(FOOTER, "Delivery and field seats continue overleaf " + ARROW)
    )
    p3 = (
        masthead("Accountability Map", "Tier 3 to Tier 5 " + EM + " delivery, technical and field execution",
                 "Right of spread", ["Seats 7" + EN + "13 of 13"])
        + '<p class="lede">The two regional lines are identical, so every seat below exists once in Metro Vancouver and once in the Okanagan.</p>\n'
        + table(ACC_HEADERS, ACC_DELIVERY, classes=ACC_CLASSES, widths=ACC_WIDTHS)
        + note("b", "Why the Lead Foreperson answers to two people", [
            "The Lead Foreperson reports to the **Project Manager for the work** " + EM + " which project, what schedule, what scope " + EM + " and to the **Regional Manager for the bench** " + EM + " who is on the crew, ticket progression, pay, and their annual review.",
            "That split exists because the work moves between projects but a career does not. A foreperson who changed managers every time a project ended would never have anyone accountable for developing them. **The same shape applies to the Controls Technologist**, who takes technical direction from the Senior Controls Technologist and project direction from the Project Manager.",
        ])
        + note("w", "One seat on this page is not yet filled", [
            "**No Service Technician is named in either region.** The job description is ready; the work is carried today by controls electricians alongside their project work. Until someone is named, service delivery rests on individuals rather than a function.",
        ])
        + foot(FOOTER, "Accompanies Organizational Architecture " + EM + " Section 03")
    )
    return document(
        "Genesis " + EM + " Accountability Map",
        title_page("Accountability Map",
                   "One sentence per seat, one measure per seat " + EM + " who answers for what across all thirteen seats at Genesis.",
                   [FIRM, "Organizational Architecture " + EM + " Section 03",
                    "Version 2 " + EM + " 30 September 2026"]),
        [(p2, "s1"), (p3, "s1")],
    )


# ==========================================================================
# 2. HOW WORK MOVES  -  legend facing the grid
# ==========================================================================

RACI_LEGEND = [
    ["A<small>Accountable</small>",
     "**One seat only.** The person who answers for the outcome, who decides when there is disagreement, and who cannot hand the answer to someone else. Being accountable is not the same as doing the work.",
     "The decision genuinely stops with him " + EM + " and so does the consequence. It does not mean he does the work or attends every conversation. **Most of the A" + APOS + "s against his name are intended to move.**"],
    ["R<small>Responsible</small>",
     "**Does the work.** Can be more than one seat. The people who actually produce the thing, run the process, or carry out the decision once it is made.",
     "He is contributing effort, not supervising it. On business development he is currently both A and R " + EM + " the clearest signal that the seat carries work that will eventually sit elsewhere."],
    ["C<small>Consulted</small>",
     "**Two-way, before the decision.** Their input is genuinely sought and they can expect to be heard. A real obligation on the accountable seat " + EM + " not a courtesy copy.",
     "He has a genuine say but the decision is not his. **This is the row type that makes delegation real** " + EM + " a firm where the Owner" + APOS + "s C quietly functions as an A has not delegated anything."],
    ["I<small>Informed</small>",
     "**One-way, after the decision.** Told what was decided and why, in time to be useful, but not asked first.",
     "The seat decides and tells him afterwards. That is the destination for most of the delegation register " + EM + " and the point at which a Regional Manager owns a profit centre rather than administering one."],
]

RACI_HEADERS = ["Process", "Trent", "Derrick", "Tanya", "Lance", "Trevor", "Sr Ctrl Tech", "PM", "Svc & Wty"]
RACI_ROWS = [
    ["Go / no-go on a bid", "C", "C", "", "C", "A", "C", "", ""],
    ["Bid pricing & methodology", "C", "I", "C", "I", "A", "C", "", ""],
    ["Regional capacity hold on a bid", "I", "A", "", "A", "C", "C", "C", ""],
    ["Post-award handoff", "", "R", "I", "R", "R", "C", "A", ""],
    ["Submittal package issuance", "", "I", "", "I", "I", "R", "A", ""],
    ["Bill of materials & procurement", "", "I", "C", "I", "I", "R", "A", ""],
    ["Change-order pricing after IFC", "", "I", "I", "I", "C", "", "A", ""],
    ["Controls standards & code review", "I", "C", "", "A", "C", "R", "I", ""],
    ["Platform / version upgrade", "C", "C", "C", "A", "I", "R", "", "I"],
    ["Crew assignment to a project", "", "A", "", "A", "", "", "R", ""],
    ["Trade hiring & ticket progression", "A", "R", "R", "R", "", "", "C", ""],
    ["Apprentice development", "", "A", "I", "A", "", "", "R", ""],
    ["Warranty " + ARROW + " service conversion", "I", "C", "C", "I", "", "I", "R", "A"],
    ["Service proposal & pricing", "C", "C", "C", "", "C", "C", "", "A"],
    ["Hiring " + EM + " posting to offer", "A", "R", "R", "R", "R", "C", "C", ""],
    ["Termination & discipline", "A", "C", "R", "C", "C", "C", "C", ""],
    ["Month-end close & financials", "C", "C", "A", "C", "I", "", "C", ""],
    ["Margin erosion / job-cost flag", "I", "A", "R", "A", "C", "", "R", ""],
    ["Jobsite safety " + EM + " regional", "I", "A", "R", "A", "", "", "R", ""],
    ["Cross-region resource borrowing", "I", "A", "", "A", "C", "C", "R", ""],
    ["Net-new business development", "A", "C", "", "C", "C", "", "", ""],
    ["Content production", "C", "C", "I", "", "", "", "", "A"],
    ["Publishing " + EM + " web & social", "C", "I", "A", "", "", "", "", "R"],
    ["Brand & marketing direction", "A", "I", "R", "I", "", "", "", "C"],
    ["Regional safety program", "C", "A", "C", "A", "", "", "R", ""],
]


def build_raci():
    p2 = (
        masthead("How Work Moves", "The four letters, and what each one means for Trent",
                 "Left of spread", ["Read this before the grid"])
        + '<p class="lede">Every process on the facing page assigns each seat one of four roles. The distinctions look small on paper and matter enormously in practice.</p>\n'
        + table(["", "What it means", "What it means for Trent specifically"],
                RACI_LEGEND, classes=["seat", "", ""], widths=["13%", "43%", "44%"])
        + note("b", "One reading note", [
            "Several rows show **A against both Lance and Derrick**. That is not two accountable seats for one decision " + EM + " **each is accountable within their own region**. Regional decisions are made regionally. Where a decision genuinely spans both regions it moves up to Trent, or is negotiated between them, and the row says so.",
        ])
        + note("w", "Status of the grid opposite", [
            "**It is a working draft, not a confirmed register.** Confirming it seat by seat is scheduled for **Day 2 of the Summit**, alongside the role charters each leader writes in their own words " + EM + " which is the right room for it, because the letters only hold if the people named in them agree out loud.",
            "**Two qualifiers the letters do not show.** Trevor holds A on bid pricing for all regions, but named accounts route to Lance for pricing. And on business development Trent holds both A and R " + EM + " part of the R has already moved with the Service & Warranty Lead seat; the A has not.",
        ])
        + foot(FOOTER, "The grid faces this page " + ARROW)
    )
    p3 = (
        masthead("How Work Moves", "The processes that cross seat boundaries",
                 "Right of spread", ["25 processes " + EM + " draft for confirmation"])
        + table(RACI_HEADERS, RACI_ROWS, classes=["", "c", "c", "c", "c", "c", "c", "c", "c"],
                widths=["27%"] + ["9.125%"] * 8, table_class="raci")
        + foot(FOOTER, "Accompanies Organizational Architecture " + EM + " Section 04")
    )
    return document(
        "Genesis " + EM + " How Work Moves",
        title_page("How Work Moves",
                   "Who decides, who does the work, who is consulted and who is told " + EM + " across the twenty-five processes that cross seat boundaries.",
                   [FIRM, "Organizational Architecture " + EM + " Section 04",
                    "Version 2 " + EM + " 30 September 2026"]),
        [(p2, "s2"), (p3, "s2b")],
    )


# ==========================================================================
# 3. OPERATING CADENCE
# ==========================================================================

CADENCE_ROWS = [
    ["Owner one-to-ones", "Weekly, 45 min each", "Trent",
     "With Derrick, Tanya, Lance and Trevor separately. Agenda-driven."],
    ["Cross-regional sync", "Weekly, 30" + EN + "45 min", "Trent",
     "Trent with both Regional Managers. Shared standards, staff transfers, resource borrowing."],
    ["Cash-flow briefing", "Weekly, Monday, written", "Tanya",
     "Cash on hand, receivables aging, payables due, exceptions needing judgement."],
    ["Engineering sync", "Weekly, 30 min", "Sr Controls Technologist",
     "Active programming, sequence-of-operations review, integration milestones."],
    ["Estimating stand-up", "Weekly", "Trevor",
     "Bid status, blockers, judgement calls, knowledge transfer across regions."],
    ["Regional stand-up", "Daily or weekly by region", "Derrick · Lance",
     "Crew assignment becomes a stand-up artifact rather than a series of individual calls."],
    ["Project schedule lock", "Weekly, Friday 11:00", "Project Manager",
     "Next week" + APOS + "s plan agreed and visible before the weekend."],
    ["Regional business review", "Monthly", "Derrick · Lance",
     "Regional performance against the scorecard, presented to Trent."],
    ["Bid-strategy review", "Monthly", "Trevor",
     "Pipeline, win rate, margin at bid versus margin at close. Also where the named-account carve-out list is confirmed."],
    ["Month-end close", "Monthly, within 10 business days", "Tanya",
     "Financial pack including the regional view."],
    ["Service-revenue review", "Monthly", "Service & Warranty Lead",
     "Pipeline, win and loss patterns, market signals."],
    ["Engineering scorecard", "Monthly", "Sr Controls Technologist",
     "On-time and on-spec delivery, defect rate, bench development."],
    ["Quarterly leadership meeting", "Quarterly, 1" + EN + "2 days, Kelowna", "Trent",
     "Trent, both Regional Managers, the Office Manager and the Lead Estimator. Business review, **bid pipeline against capacity**, and the delegation register."],
    ["Development conversations", "Quarterly", "Every people-leader",
     "Career and development, held separately from project conversations."],
    ["Owner regional visits", "Every six weeks, min. 2 days", "Trent",
     "Leadership presence in the region that is not head office."],
    ["Annual review", "**October**, complete by the 31st", "Every manager",
     "Full scorecard. Every seat at Genesis, on one clock."],
    ["Mid-year touch", "**April**, informal", "Every manager",
     "Course correction. No scorecard."],
]


def build_cadence():
    p2 = (
        masthead("Operating Cadence", "The meeting rhythm the structure runs on",
                 "One page", ["17 standing commitments"])
        + '<p class="lede">These are commitments built into the roles, not optional extras. The structure only works if the meetings actually happen.</p>\n'
        + table(["Cadence", "Rhythm", "Owner", "Purpose"], CADENCE_ROWS,
                classes=["seat", "", "lead", ""], widths=["19%", "20%", "17%", "44%"])
        + note("", "What this asks of the Owner", [
            "Four weekly one-to-ones plus the cross-regional sync is roughly **three hours and forty minutes a week** of fixed, recurring time " + EM + " before six monthly reviews, the six-weekly regional visits, and the quarterly cycle.",
            "That is a real commitment and it is deliberately written into the roles rather than left to goodwill. It is also the honest test of whether this structure is workable: **the cadence is what makes delegation safe, because it is where the Owner stays close enough to let go.**",
        ])
        + note("b", "Booking it is a Day 2 session", [
            "The operating rhythm block on Day 2 of the Summit fixes days and times against this table and agrees the escalation path. **A rhythm that is not in the calendar is an intention.**",
        ])
        + foot(FOOTER, "Accompanies Organizational Architecture " + EM + " Section 08")
    )
    return document(
        "Genesis " + EM + " Operating Cadence",
        title_page("Operating Cadence",
                   "The weekly, monthly, quarterly and annual rhythm that keeps the structure running " + EM + " and makes delegation safe.",
                   [FIRM, "Organizational Architecture " + EM + " Section 08",
                    "Version 2 " + EM + " 30 September 2026"]),
        [(p2, "s3")],
    )


# ==========================================================================
# 4 & 5. SUMMIT DAY SHEETS
# ==========================================================================

DAY1_ROWS = [
    ["08:00 " + EN + " 08:30", "Opening: MetaCards", "Joshua",
     "Every voice in the room inside ten minutes, and an honest read on what people are carrying in."],
    ["08:30 " + EN + " 08:50", "The map", "Joshua + Trent",
     "Shared understanding of the two days, the three intended outcomes, and the rules of the room."],
    ["08:50 " + EN + " 09:35", "Where Genesis came from", "Trent",
     "The narrative. Why flat worked, why it stopped, what changes, and how Trent" + APOS + "s own role changes."],
    ["09:35 " + EN + " 10:20", "The commissioning", "Trent",
     "Four leaders named out loud, mandate and measure stated, signed job description handed over. **The highest-leverage block of the two days.**"],
    ["10:20 " + EN + " 10:35", "Break", "", ""],
    ["10:35 " + EN + " 11:10", "The next twelve to twenty-four months", "Trent",
     "The $10M destination said out loud, Alberta made concrete, and ten minutes of real questions."],
    ["11:10 " + EN + " 12:15", "Walking the seats", "Joshua, all",
     "The structure read together. Nathan" + APOS + "s seat introduced. Awkward cases surfaced onto a parked list rather than into month two."],
    ["12:15 " + EN + " 13:00", "Lunch", "", "Catered on site. The group does not scatter."],
    ["13:00 " + EN + " 14:15", "The puzzle", "Joshua",
     "The first genuinely honest conversation of the two days, and shared language for how this group behaves under a problem it has not seen."],
    ["14:15 " + EN + " 14:30", "Break", "", ""],
    ["14:30 " + EN + " 15:30", "First team", "Joshua",
     "The identity shift named, then made real through an hour of uninterrupted personal history."],
    ["15:30 " + EN + " 16:00", "Trent" + APOS + "s open questions", "Trent + Joshua",
     "Trent" + APOS + "s own list worked: settled now, routed to a Day 2 block, or parked with an owner and a date."],
    ["Evening", "Dinner and shared activity", "",
     "The camaraderie block. No agenda, no flip charts, no prompts."],
]


DAY2_ROWS = [
    ["08:00 " + EN + " 09:30", "Six Types of Working Genius", "Joshua",
     "A team map on the wall, the structural gaps named, and three concrete applications " + EM + " meeting design, delegation, and friction."],
    ["09:30 " + EN + " 09:45", "Break", "", ""],
    ["09:45 " + EN + " 11:00", "How this business makes money", "Trent + Tanya",
     "One job walked bid to close, the roll-up to region and company, every seat" + APOS + "s scoreboard defined, and Trent" + APOS + "s honest account of strategic below-margin bids."],
    ["11:00 " + EN + " 12:00", "Role charters", "Joshua",
     "One page per leader in their own words, presented and challenged. Overlaps and gaps caught in the room."],
    ["12:00 " + EN + " 13:00", "The handoff", "Trent + Joshua",
     "A transfer schedule: every item currently running through Trent with a name, an authority stage, and a date. **The primary written artifact of the summit.**"],
    ["13:00 " + EN + " 13:45", "Lunch", "", "Catered on site."],
    ["13:45 " + EN + " 14:45", "Squares and paths", "Joshua",
     "A physical rehearsal of shared memory, record-keeping, and when to stop and confer. Sets up the operating rhythm session directly."],
    ["14:45 " + EN + " 15:25", "Operating rhythm and communication plan", "Joshua + Trent",
     "The meeting stack decided with days and times, the escalation path agreed, and the all-staff message scoped with a sender and a deadline."],
    ["15:25 " + EN + " 15:40", "Ninety-day commitments", "All",
     "Top three per leader, said out loud, written on one shared page."],
    ["15:40 " + EN + " 16:00", "Closing MetaCards", "Joshua",
     "How each person is leaving, set against how they walked in."],
]


def rest_rows(rows):
    """Flag the non-working blocks so they recede on the page.

    Derived from the session name rather than a hand-kept index list - that list
    had drifted by one and was greying out the commissioning block, which is the
    single most important item on Day 1.
    """
    out = []
    for r in rows:
        session = r[1].strip().lower()
        out.append("rest" if session in ("break", "lunch") or r[0].strip() == "Evening" else "")
    return out


DAY_HEADERS = ["Time", "Session", "Lead", "What it has to produce"]
DAY_CLASSES = ["time", "seat", "lead", ""]
DAY_WIDTHS = ["13%", "23%", "13%", "51%"]


def build_day1():
    p2 = (
        masthead("Day One " + EM + " Identity and Structure",
                 "The " + "“" + "why" + "”" + " and the " + "“" + "who" + "”",
                 "1 October 2026", ["Coffee 07:45 · start 08:00"])
        + '<p class="lede">Day one establishes that this team exists, why it exists, and what each person has been asked to carry.</p>\n'
        + table(DAY_HEADERS, DAY1_ROWS, classes=DAY_CLASSES, widths=DAY_WIDTHS,
                row_classes=rest_rows(DAY1_ROWS))
        + note("w", "One thing to get right on the day", [
            "Four seats are commissioned; **Nathan is in the room and is not one of them.** That is correct " + EM + " the commissioning is for the seats reporting directly to Trent " + EM + " but it will be read as standing unless it is framed.",
            "Trent names it before he starts: there are four seats on the leadership team, and there is one new seat everyone is going to hear about this morning. **Nathan" + APOS + "s role then gets its own fifteen minutes at 11:10.**",
        ])
        + foot(FOOTER, SUMMIT)
    )
    return document(
        "Genesis " + EM + " Summit Day One",
        title_page("Day One",
                   "Identity and structure " + EM + " establishing that this leadership team exists, why it exists, and what each person has been asked to carry.",
                   [FIRM, SUMMIT, "Run sheet · Day 1 of 2"]),
        [(p2, "s2")],
    )


def build_day2():
    p2 = (
        masthead("Day Two " + EM + " Money, Mandates and Mechanics",
                 "The " + "“" + "how" + "”",
                 "2 October 2026", ["Start 08:00 · close 16:00"])
        + '<p class="lede">Day two opens with the money, because the role charters and the handoff both need that vocabulary to mean anything. There is no formal afternoon break ' + EM + ' squares and paths is on your feet and does the same job.</p>\n'
        + table(DAY_HEADERS, DAY2_ROWS, classes=DAY_CLASSES, widths=DAY_WIDTHS,
                row_classes=rest_rows(DAY2_ROWS))
        + note("b", "The prerequisite that has to land before the day", [
            "**Every attendee completes the Working Genius assessment online at least a week out.** Ten minutes, roughly thirty dollars a person. Results come to Joshua so the team map is built and on the wall before anyone walks in.",
        ])
        + note("", "What the day has to leave behind", [
            "**The handoff schedule is the primary written artifact of the summit** " + EM + " every item currently running through Trent, with a name, an authority stage and a date against it.",
            "Two other pages leave the room with it: **one role charter per leader** in their own words, and **the ninety-day commitments** on a single shared sheet. The next quarterly leadership meeting opens against them.",
        ])
        + foot(FOOTER, SUMMIT)
    )
    return document(
        "Genesis " + EM + " Summit Day Two",
        title_page("Day Two",
                   "Money, mandates and mechanics " + EM + " how the business makes money, what each leader owns in their own words, and what moves off Trent" + APOS + "s desk.",
                   [FIRM, SUMMIT, "Run sheet · Day 2 of 2"]),
        [(p2, "s2")],
    )


# ==========================================================================

SHEETS = [
    ("Genesis-Accountability-Map.html", build_accountability),
    ("Genesis-How-Work-Moves-RACI.html", build_raci),
    ("Genesis-Operating-Cadence.html", build_cadence),
    ("Genesis-Summit-Day-1.html", build_day1),
    ("Genesis-Summit-Day-2.html", build_day2),
]


def build():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for name, fn in SHEETS:
        path = OUT_DIR / name
        assert_no_legacy_segment(path)
        path.write_text(fn(), encoding="utf-8")
        print(f"Wrote: {path}")


if __name__ == "__main__":
    build()
