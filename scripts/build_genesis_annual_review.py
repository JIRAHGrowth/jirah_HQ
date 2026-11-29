"""
Build the Genesis Annual Review package: the review form plus the reviewer's guide.

Two outputs, one script, because the guide describes how the form is used and
the two must not drift apart.

Source: Trent + Joshua engagement review, 3 Nov 2026, 13:02-19:09 (the
performance-review block), the Leadership Summit Day 2 afternoon decision that
"annual reviews stay formal" (2 Oct 2026, 06:27), the October review cadence
locked in Operating Cadence v3 and the JD pack (BUILD-NOTES: annual review in
October, complete by the 31st, every seat on one clock), and the Success
Metrics sections of the sixteen approved job descriptions.

What Trent asked for, in his words (3 Nov):
  - Employee-led. "Make it more directed at them doing the talking than me."
  - Order: what have you liked, what have you not liked, what would you like
    to see change, next year / three years / five years.
  - Known issues reserved for the end.
  - Struggles: if it can be removed and passed to someone who likes it, pass
    it; if it is part of the job, work through it together.
  - Interests drive training, responsibility changes and promotions.
  - KPIs enter "as a soft part of the conversation rather than a firm part."
  - Today it is all verbal with OneNote jottings; the ask is a standard
    document that blends the new job descriptions and KPIs with that practice.

Editorial rules:
  1. Plain language, second person on the form (vacation policy precedent).
     En-dash only, straight apostrophes, curly double quotes (BUILD-NOTES).
  2. No personal names. The guide's examples are anonymised.
  3. The form is the employee's document. Reviewer-only guidance lives in the
     guide, not in the form. The one reviewer-facing note on the form (where to
     find the measures) is written so the employee can read it too.
  4. Measures are a reference list copied from the seat's job description, with
     two free-text columns (how you see it / how your reviewer sees it). No
     rating scale. That is the "soft" that Trent asked for.
  5. Wage, title, vehicle and seat changes are recommendations to the Owner,
     consistent with the delegation ladder (recommend / decide with
     consultation / decide and inform). The form says so.
  6. The six-month role-confirmation review for new seats keeps its own format
     in the job description; this is not that.

Genesis canonical Word format via scripts/jirah_docx.py.
"""

import os
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from docx.enum.table import WD_ROW_HEIGHT_RULE
from docx.enum.text import WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    EN, FONT, LDQ, RDQ, RULE, TABLE_PT,
    new_genesis_doc, genesis_footer, title, subtitle, section, subsection,
    body, bullet, make_table, force_field_update, set_cell_borders,
)

DRAFTS = ACTIVE_CLIENTS / "Genesis Systems" / "07 - Deliverables" / "Drafts"
FORM_PATH = DRAFTS / "Genesis-Annual-Review-Form-v1.docx"
GUIDE_PATH = DRAFTS / "Genesis-Annual-Review-Reviewer-Guide-v1.docx"
for _p in (FORM_PATH, GUIDE_PATH):
    assert_no_legacy_segment(_p)

TEXT_WIDTH = 6.7  # letter width 8.5 less 0.9 + 0.9 margins

PRIMITIVE = LDQ + "How can I support you in this role? What do you need from me?" + RDQ


# ----------------------------------------------------------------- helpers

def start_doc():
    doc = new_genesis_doc(footer=False)
    genesis_footer(doc.sections[0])
    normal = doc.styles["Normal"]
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.05
    return doc


def keep_with_next_last(doc):
    doc.paragraphs[-1].paragraph_format.keep_with_next = True


def page_break(doc):
    p = doc.add_paragraph()
    p.add_run().add_break(WD_BREAK.PAGE)


def no_split(row):
    tr_pr = row._tr.get_or_add_trPr()
    tr_pr.append(OxmlElement("w:cantSplit"))


def answer_box(doc, height_in=1.1):
    """A single bordered cell for a written answer, at least height_in tall."""
    table = doc.add_table(rows=1, cols=1)
    table.autofit = False
    cell = table.rows[0].cells[0]
    cell.width = Inches(TEXT_WIDTH)
    set_cell_borders(cell, color=RULE, sz="4")
    row = table.rows[0]
    row.height = Inches(height_in)
    row.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
    no_split(row)
    # a little air after the box
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return table


def blank_table(doc, headers, n_rows, col_widths_in, row_height_in=0.38):
    rows = [[""] * len(headers) for _ in range(n_rows)]
    table = make_table(doc, headers, rows, col_widths_in=col_widths_in)
    for r in table.rows[1:]:
        r.height = Inches(row_height_in)
        r.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
        no_split(r)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return table


def question(doc, number, text, height_in=1.1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(f"{number}.  ")
    r.bold = True
    r.font.name = FONT
    r.font.size = Pt(10.5)
    r2 = p.add_run(text)
    r2.bold = True
    r2.font.name = FONT
    r2.font.size = Pt(10.5)
    answer_box(doc, height_in)


def signature_line(doc, label):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("_" * 44 + "        " + "_" * 18)
    r.font.name = FONT
    r.font.size = Pt(10.5)
    p2 = doc.add_paragraph()
    p2.paragraph_format.space_after = Pt(4)
    r = p2.add_run(label + " (signature)" + " " * 46 + "Date")
    r.font.name = FONT
    r.font.size = Pt(9)


# -------------------------------------------------------------------- form

def build_form():
    doc = start_doc()

    title(doc, "ANNUAL REVIEW")
    subtitle(
        doc,
        "Genesis Building Controls Ltd.  |  October review cycle  |  "
        "Draft v1 for review",
    )

    details = make_table(
        doc,
        ["", ""],
        [
            ["Employee", ""],
            ["Seat (job title)", ""],
            ["Region", ""],
            ["Reviewer", ""],
            ["Time in current seat", ""],
            ["Date of last review", ""],
            ["Date of this conversation", ""],
        ],
        col_widths_in=[2.2, 4.5],
    )
    # No header row wanted on the details block: shrink it to nothing visible.
    hdr = details.rows[0]
    hdr.height = Inches(0.02)
    hdr.height_rule = WD_ROW_HEIGHT_RULE.EXACTLY
    for r in details.rows[1:]:
        r.height = Inches(0.34)
        r.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
        no_split(r)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

    section(doc, "How this works")
    body(
        doc,
        "This is your conversation. You talk first, about the year you have "
        "had, what you liked, what you did not, and where you want to go. Your "
        "reviewer listens, then shares how they see the year, and then the two "
        "of you agree what changes.",
    )
    body(
        doc,
        "Your job description lists what your seat is measured on. You will "
        "look at that list together as a reference point for the conversation. "
        "It is not a score. The regular check-ins through the year are where "
        "the numbers get managed. This is where you get heard.",
    )
    body(
        doc,
        "Nothing in this document should be a surprise. If something has gone "
        "wrong during the year you will already have talked about it. This is "
        "the place to step back and look at the whole year, and the next few.",
    )

    section(doc, "Part 1 " + EN + " Before the conversation")
    body(
        doc,
        "**You fill this in.** Send it to your reviewer at least three working "
        "days before you meet. Short answers are fine. Honest answers are "
        "better than polished ones.",
    )
    question(doc, 1, "Looking back on the last year, what have you liked most about your work?")
    question(doc, 2, "What have you liked least, or found hardest?")
    question(doc, 3, "If you could change one thing about your role, your tools, or how we work, what would it be?")
    question(doc, 4, "Is there anything you are good at that we are not using?", 0.9)
    question(doc, 5, "What do you want to learn next? Training, a certification, a piece of software, a part of the business you have not seen.", 0.9)
    question(doc, 6, "Where do you want to be in one year? In three? In five? " + LDQ + "Doing this, and better at it" + RDQ + " is a complete answer.", 1.3)
    question(doc, 7, "What do you need from your reviewer, or from Genesis, to do your best work?", 0.9)

    # ---- Part 2 starts on a fresh page: it is filled in by the reviewer later.
    page_break(doc)
    section(doc, "Part 2 " + EN + " The conversation")
    body(
        doc,
        "**Your reviewer writes this part**, during the conversation or just "
        "after it, and you both read it before you sign. It should read the "
        "way the conversation went.",
    )

    subsection(doc, "2.1  Last year's commitments")
    keep_with_next_last(doc)
    body(
        doc,
        "What was agreed at the last review, and what happened. Leave this "
        "blank for a first review.",
    )
    keep_with_next_last(doc)
    blank_table(
        doc,
        ["Commitment from last year", "Done, in progress, or dropped", "Note"],
        3,
        [2.9, 1.7, 2.1],
    )

    subsection(doc, "2.2  What is working")
    keep_with_next_last(doc)
    body(
        doc,
        "Your view and your reviewer's view of what went well this year, and "
        "what you want more of.",
    )
    keep_with_next_last(doc)
    answer_box(doc, 1.4)

    subsection(doc, "2.3  What is hard, and what we do about it")
    keep_with_next_last(doc)
    body(
        doc,
        "For each thing that is hard or not working, decide together: can it "
        "move to someone who likes that work, can it be changed, or is it part "
        "of the job we work through? Then name the next step.",
    )
    keep_with_next_last(doc)
    blank_table(
        doc,
        ["What is hard or not working", "Move it, change it, or work through it", "Agreed next step"],
        4,
        [2.4, 1.9, 2.4],
        0.45,
    )

    subsection(doc, "2.4  What the seat is measured on")
    keep_with_next_last(doc)
    body(
        doc,
        "The Success Metrics list from your job description goes in the first "
        "column. The other two columns are for the conversation: how you think "
        "the year went against each one, and how your reviewer sees it. Talk "
        "about trends and about where you want to get better. No ratings.",
    )
    keep_with_next_last(doc)
    blank_table(
        doc,
        ["Measure (from the job description)", "How you see it", "How your reviewer sees it"],
        8,
        [2.5, 2.1, 2.1],
    )

    subsection(doc, "2.5  Where you want to go")
    keep_with_next_last(doc)
    body(
        doc,
        "Your one, three and five year answers from Part 1, what it would take "
        "to get there, and your reviewer's honest read of the path. Growing in "
        "the seat you have counts just as much as moving to a new one.",
    )
    keep_with_next_last(doc)
    answer_box(doc, 1.4)

    subsection(doc, "2.6  Your reviewer's items")
    keep_with_next_last(doc)
    body(
        doc,
        "Anything your reviewer needs to raise that has not already come up. It "
        "comes last so that the rest of the conversation is yours. Each item "
        "comes with a way forward, not just a concern.",
    )
    keep_with_next_last(doc)
    answer_box(doc, 1.2)

    # ---- Part 3
    section(doc, "Part 3 " + EN + " What we agreed")
    keep_with_next_last(doc)
    body(
        doc,
        "Everything that changes as a result of this conversation, in one "
        "place. Training, responsibilities that move, support your reviewer "
        "owes you, things you have taken on. Each line has a name and a date.",
    )
    keep_with_next_last(doc)
    blank_table(
        doc,
        ["Commitment", "Who", "By when", "Checked at"],
        7,
        [3.3, 1.2, 1.1, 1.1],
    )

    subsection(doc, "Wage, title, vehicle or seat changes")
    keep_with_next_last(doc)
    body(
        doc,
        "Any change to wage, title, vehicle or seat is recorded here as your "
        "reviewer's recommendation. The Owner confirms it, and it takes effect "
        "on the date the Owner confirms, not on the date of this conversation. "
        "If nothing is recommended, write " + LDQ + "none" + RDQ + ".",
    )
    keep_with_next_last(doc)
    answer_box(doc, 0.9)

    section(doc, "After the conversation")
    keep_with_next_last(doc)
    body(
        doc,
        "Your reviewer will bring the commitments in Part 3 to your regular "
        "check-ins through the year. Next October opens with that page. You "
        "both sign below. You get a copy, and a copy goes to your personnel "
        "file in Rascal.",
    )
    body(
        doc,
        "The question your reviewer will ask you at every check-in, and should "
        "have asked you today: " + PRIMITIVE,
    )

    signature_line(doc, "Employee")
    signature_line(doc, "Reviewer")

    force_field_update(doc)
    FORM_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(FORM_PATH)
    print("Wrote:", FORM_PATH)


# ------------------------------------------------------------------- guide

# Success measures by seat, condensed from the approved job descriptions
# (07 - Deliverables/Final/Job Descriptions/, October 2026). Measure names only;
# definitions and targets stay in the job description. The Technical &
# Engineering Lead seat is defined but not activated (held by the Regional
# Manager - Okanagan), so it is not listed.
MEASURES = [
    ("Regional Manager (both regions)", [
        "Regional gross margin against target",
        "Project on-time and on-budget completion rate",
        "Service response time and first-visit resolution rate",
        "Regional employee retention and voluntary turnover",
        "Field utilization and overtime trend",
        "Safety incident rate, WCB claim trend, near-miss reporting participation",
        "Regional revenue contribution toward the $10M company-wide milestone",
        "Okanagan only: inbound email and call volume trend; cross-regional technical-quality measures",
    ]),
    ("Lead Estimator", [
        "Win rate, overall and by client, consulting engineer and project type",
        "Bid response time against client deadline",
        "Margin-at-bid against target by project type",
        "Margin-at-close versus margin-at-bid on completed projects",
        "Strategic pursuit conversion",
        "Pipeline coverage as a multiple of regional revenue capacity",
        "Go / no-go discipline, with reasons documented",
        "Estimator-team development: retention, bench depth, standards transfer",
        "Won-work value toward the $10M company-wide milestone",
    ]),
    ("Office Manager", [
        "Days-sales-outstanding and aging distribution",
        "Accounts payable aging and on-time payment",
        "Month-end close within ten business days",
        "Payroll accuracy and on-time rate",
        "Statutory filings on time, every jurisdiction",
        "SiteMax to QuickBooks reconciliation variance",
        "Location-level profit and loss produced by region",
        "Multi-jurisdiction compliance calendar current",
    ]),
    ("Project Manager", [
        "Submittal-package completeness on time",
        "Controls Technologist assigned within ten business days of award",
        "Post-award handoff meeting within five business days of award",
        "Weekly pod schedule lock met by Friday 11:00 AM",
        "Hours efficiency against estimate, by phase",
        "Open RFIs older than ten business days",
        "Cross-pod borrow requests resolved Foreperson to Foreperson",
        "Site visit cadence per active project",
        "Post-IFC change, RFI and MSI pricing turnaround",
        "Post-project debrief with three improvement notes within 14 days",
    ]),
    ("Senior Controls Technologist", [
        "Project controls on-time / on-spec rate",
        "Commissioning defect rate, trended",
        "Sequence-of-operations review coverage before programming starts",
        "Standards adoption across the bench",
        "Bid-stage technical-input turnaround",
        "Bench retention and progression on the Controls Technologist ladder",
        "Field escalation volume to the seat",
    ]),
    ("Controls Technologist", [
        "Project controls on-time / on-spec rate on assigned projects",
        "Commissioning defect rate on assigned projects",
        "Code-review first-pass rate (a development measure)",
        "Standards adoption versus one-off improvisation",
        "Sequence-of-operations ambiguities flagged before programming",
        "Field support responsiveness",
        "On-call reliability",
    ]),
    ("Estimator", [
        "Bid response time on assigned pursuits",
        "Takeoff accuracy against as-built quantities",
        "Review first-pass rate (a development measure)",
        "Margin-at-close versus margin-at-bid, with cause attributed",
        "Win rate on assigned pursuits, read against the regional baseline",
        "Pipeline coverage: bid invitations received per quarter",
        "Subcontractor and consulting-engineer coverage",
        "Standards adoption",
    ]),
    ("Service & Warranty Lead", [
        "Service contracts signed, count and dollar value",
        "Warranty-to-service-contract conversion rate",
        "Free site assessment to proposal conversion rate",
        "Proposal to signed-contract conversion rate",
        "Service revenue contribution to total revenue",
        "Customer retention on multi-year service contracts",
        "During the activity-baseline phase: weekly activity targets per the job description",
    ]),
    ("Service Technician", [
        "First-visit resolution rate (the primary measure)",
        "Service response time against contracted commitments",
        "Preventative-maintenance visits completed on schedule",
        "Site records current and complete",
        "Repeat calls on the same fault within 30 days",
        "Service opportunities identified and routed, and their conversion",
        "Client retention on service contracts in the region",
        "Safety: incidents, working-alone compliance, near-miss reporting",
    ]),
    ("Lead Foreperson", [
        "Schedule adherence against the locked weekly plan",
        "Hours efficiency against estimate, by phase",
        "Friday 11:00 AM schedule lock met every week",
        "Safety incident rate and WCB claims within the crew",
        "Near-miss reporting participation (a positive indicator)",
        "Apprentice ticket progression and school completion within the crew",
        "Rework attributable to installation quality",
        "Crew retention and voluntary turnover",
    ]),
    ("Controls Electrician " + EN + " Journeyperson", [
        "Installation quality: rework attributable to workmanship",
        "Hours against estimate on assigned scope",
        "Commissioning deficiencies attributable to installation or termination",
        "Safety: incidents, near-miss reporting, PPE compliance",
        "As-built and labelling accuracy at handover",
        "Apprentice progression: hours signed accurately and on time",
        "Daily records complete and legible",
    ]),
    ("Controls Electrician " + EN + " Apprentice", [
        "Measured on progression and attitude, not output",
        "Trade hours accumulating on schedule and signed off",
        "Technical training terms completed on time and passed",
        "Competency breadth across the range the ticket requires",
        "Safety: PPE compliance, orientations, hazards and near-misses reported",
        "Quality of work at the level expected for the apprenticeship year",
        "Reliability: attendance, punctuality, readiness to start",
        "Growth in independence year over year",
    ]),
    ("IT Lead", [
        "System availability: unplanned downtime",
        "Restore test success rate",
        "Patch compliance across the device fleet",
        "Access revocation within one business day of a departure",
        "Multi-factor authentication coverage",
        "Support responsiveness, weighted by work impact",
        "Device fleet currency against the replacement plan",
        "Security incidents: count, severity, time to containment",
        "Technology spend against budget",
        "New-office technology readiness ahead of opening",
    ]),
]

REVIEWERS = [
    ["Owner", "Regional Manager " + EN + " Metro Vancouver; Regional Manager " + EN + " Okanagan; Lead Estimator; Office Manager"],
    ["Regional Manager", "Project Managers in the region; the region's Senior Controls Technologist; the Service & Warranty Lead (Metro Vancouver)"],
    ["Lead Estimator", "Estimators"],
    ["Office Manager", "IT Lead"],
    ["Project Manager", "Lead Foreperson; Service Technician"],
    ["Senior Controls Technologist", "Controls Technologists (Regional Manager informed)"],
    ["Lead Foreperson", "Controls Electricians, journeypersons and apprentices (Project Manager informed)"],
]

TIMELINE = [
    ["First week of October",
     "Book 60 minutes with each direct report, away from the floor and the phone. "
     "Send the form. Ask for Part 1 back three working days before you meet."],
    ["Before the conversation",
     "Read Part 1 twice. Pull the Success Metrics list from the seat's job description "
     "(appendix) into 2.4. Reread last year's Part 3. Write down your own items, three at most, "
     "each with a way forward."],
    ["The conversation",
     "Their year first. What is working. What is hard, and whether it moves, changes, or gets "
     "worked through. The measures, as a conversation. Where they want to go. Your items. "
     "What you both commit to. Close with " + PRIMITIVE],
    ["Within five working days",
     "Write up Parts 2 and 3. Both of you read it and sign. Copy to the employee, copy to "
     "Rascal. Send wage, title, vehicle and seat recommendations to the Owner in one note."],
    ["By 31 October",
     "Every direct report reviewed and signed. Every recommendation with the Owner."],
    ["Through the year",
     "Part 3 goes on the agenda of your regular check-ins. Next October opens with it."],
]


def build_guide():
    doc = start_doc()

    title(doc, "RUNNING THE ANNUAL REVIEW")
    subtitle(
        doc,
        "Genesis Building Controls Ltd.  |  Guide for reviewers  |  "
        "Draft v1 for review",
    )

    section(doc, "What this is")
    body(
        doc,
        "The October annual review is the one formal performance conversation "
        "of the year, for every seat at Genesis, on one clock. Every manager "
        "holds it with each direct report in October and has it signed by the "
        "31st. The Annual Review form is the record. This guide is how Genesis "
        "runs it.",
    )
    body(
        doc,
        "The way these conversations have been run for years works. People "
        "have moved from the field into the office, into service, into "
        "estimating and into management because someone asked them what they "
        "liked and listened to the answer. The form writes that practice down "
        "so that every manager runs it the same way, and so that what was "
        "agreed is still there in a year.",
    )

    section(doc, "The Genesis way")
    subsection(doc, "The employee leads")
    body(
        doc,
        "They talk first: what they liked, what they did not, what they would "
        "change, where they want to be in one, three and five years. You "
        "listen. Most of what you need to know comes out in the first fifteen "
        "minutes if you let it. Part 1 of the form, which they fill in before "
        "you meet, is there so they arrive having thought about it.",
    )
    subsection(doc, "Interests drive the role")
    body(
        doc,
        "People do their best work doing more of what they like and are good "
        "at. When someone says they enjoy a part of the job, look for a way to "
        "give them more of it. When they say something is a struggle, decide "
        "together which of three things it is: work that can move to someone "
        "who likes it, something that can be changed, or part of the job that "
        "you work through with them. Section 2.3 of the form is built around "
        "that choice.",
    )
    subsection(doc, "Training follows the conversation")
    body(
        doc,
        "Development comes from what the person asks for and what the business "
        "needs, not from a catalogue. A field electrician who found he liked "
        "service work asked to learn the service software; a week of "
        "manufacturer training later the job got easier and he is building on "
        "it. Someone who asked for safety training is now the certified lift "
        "trainer for the whole crew. Those are the pattern. Listen for the ask, "
        "and write the answer into Part 3 with a date.",
    )
    subsection(doc, "The measures are a reference, not a report card")
    body(
        doc,
        "Every approved job description has a Success Metrics list. Put it on "
        "the table in section 2.4 as " + LDQ + "this is what the seat is "
        "measured on; how do you think the year went?" + RDQ + " Talk about "
        "trends and about where they want to get better. Do not read numbers "
        "at people and do not rate them. The monthly cadence is where numbers "
        "get managed. The annual review is where the person gets heard, and "
        "where the measures become something they want to move.",
    )
    subsection(doc, "Your items come last")
    body(
        doc,
        "If there is a known performance issue, raise it clearly, with a way "
        "forward, in section 2.6, after they have had their say. It should "
        "never be the first time they hear about it. That is what the regular "
        "check-ins are for. If it would be the first time, the review is not "
        "the problem.",
    )

    section(doc, "Before, during, after")
    keep_with_next_last(doc)
    t = make_table(doc, ["When", "What"], TIMELINE, col_widths_in=[1.6, 5.1])
    for r in t.rows:
        no_split(r)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

    section(doc, "Who reviews whom")
    keep_with_next_last(doc)
    body(
        doc,
        "The reviewer is the seat the person reports to in the approved job "
        "descriptions. Where a seat has two reporting lines, the people leader "
        "runs the review and the other line sends written input beforehand.",
    )
    keep_with_next_last(doc)
    t = make_table(doc, ["Reviewer", "Reviews"], REVIEWERS, col_widths_in=[2.2, 4.5])
    for r in t.rows:
        no_split(r)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)

    section(doc, "What this review is not")
    bullet(
        doc,
        "**Not a wage negotiation.** Wage, title, vehicle and seat changes are "
        "your recommendation to the Owner, written in Part 3. The Owner "
        "confirms them after the cycle closes so that every recommendation is "
        "seen together.",
    )
    bullet(
        doc,
        "**Not the first time anyone hears of a problem.** See above.",
    )
    bullet(
        doc,
        "**Not a scorecard reading.** The numbers are managed monthly. Here "
        "they are a prompt for a conversation.",
    )
    bullet(
        doc,
        "**Not the only career conversation of the year.** Career and "
        "development conversations happen in the normal cadence with each "
        "direct report. October is where they are written down and committed "
        "to.",
    )
    bullet(
        doc,
        "**Not the six-month role-confirmation review** for someone new in a "
        "seat. That review keeps the format set out in the job description.",
    )

    section(doc, "Two things to bring, every time")
    bullet(
        doc,
        "**Their job description.** Section 2.4 needs the Success Metrics list. "
        "The appendix has the condensed version for every seat; the full "
        "definitions are in the job description itself.",
    )
    bullet(
        doc,
        "**Last year's Part 3.** The review opens by going through it. If this "
        "is the first cycle, say so, and start the habit now.",
    )

    # ---- Appendix
    page_break(doc)
    section(doc, "Appendix " + EN + " Success measures by seat")
    body(
        doc,
        "Condensed from the approved job descriptions (October 2026). Copy the "
        "relevant list into section 2.4 of the form. Where the job description "
        "names a target, the target is a reference for the conversation, not "
        "a pass mark.",
    )
    for seat, measures in MEASURES:
        subsection(doc, seat)
        keep_with_next_last(doc)
        for i, m in enumerate(measures):
            p = bullet(doc, m)
            if i < len(measures) - 1:
                p.paragraph_format.keep_with_next = True

    force_field_update(doc)
    doc.save(GUIDE_PATH)
    print("Wrote:", GUIDE_PATH)


# -------------------------------------------------------------- typography

def check_typography(path):
    """Fail loudly on em-dashes or curly apostrophes (BUILD-NOTES conventions)."""
    from docx import Document

    d = Document(path)
    texts = [p.text for p in d.paragraphs]
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                texts.append(c.text)
    joined = "\n".join(texts)
    bad = {"em-dash": "—", "curly apostrophe": "’"}
    for name, ch in bad.items():
        if ch in joined:
            raise SystemExit(f"{path.name}: found {name}")
    print(f"Typography OK: {path.name}")


if __name__ == "__main__":
    build_form()
    build_guide()
    check_typography(FORM_PATH)
    check_typography(GUIDE_PATH)
    if "--no-open" not in sys.argv:
        for p in (FORM_PATH, GUIDE_PATH):
            try:
                os.startfile(p)  # type: ignore[attr-defined]
            except OSError:
                pass
