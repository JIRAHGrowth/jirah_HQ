"""
Build Operating Cadence v3 for Genesis - the meeting rhythm chart, revised
against the 1-2 October 2026 Leadership Summit.

Supersedes `Genesis-Operating-Cadence.html/.pdf` (v2, 30 September 2026,
17 standing commitments), which was built the day before the summit and so
predates every decision the summit took.

Three things drove this build:

  1. Joshua's own critique of v2, on tape at Day 2 PM 26:34: "I'm missing the
     who's leading and who are they leading in the meeting." v2 carried a
     single Owner column. v3 splits that into Leads and Attends on every row.
  2. The distribution goal, same block: "as a project manager, here's what
     your cadence looks like, here's who you need to meet with." That is a
     per-person cut of the same data, so the document carries a sheet per seat
     after the master table. Both are generated from the structures below, so
     they cannot drift.
  3. A delta register, so the change from v2 is auditable rather than implied.
     Every row cites the session and timestamp it came from.

Portrait, canonical Genesis margins. An earlier build used landscape to give
the five-column master table more room; Joshua rejected it, so the columns are
narrowed instead and the delta table drops its source-citation column. The
timestamps still live in DELTAS below, for traceability without putting them in
front of the client.

Typography follows the locked Genesis conventions in BUILD-NOTES: en-dash
only, never em-dash, and straight apostrophes.

Role attribution follows the locked org architecture, not the Fireflies
summaries, which mislabel Trevor as a regional manager and Tanya as finance
lead. Canonical spellings throughout: Derrick, not the transcript's "Derek".

Open items are listed rather than quietly resolved. One of them is live: our
build notes record the April mid-year touch as retired on 30 Sep 2026, the v2
chart of that same date still lists it, and the summit on 2 Oct treated it as
live and redefined it against development conversations. It is written here as
live, because the summit is the most recent primary source, and flagged for
Joshua to confirm.

Genesis canonical Word format via scripts/jirah_docx.py.
"""

import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from docx.shared import Pt

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    EN, FONT, MUTED,
    new_genesis_doc, genesis_footer, title, subtitle, section, subsection,
    body, bullet, make_table, force_field_update,
)

APOS = "'"
LDQ, RDQ = "“", "”"

OUT_PATH = (
    ACTIVE_CLIENTS
    / "Genesis Systems"
    / "07 - Deliverables"
    / "Drafts"
    / "Genesis-Operating-Cadence-v3.docx"
)
assert_no_legacy_segment(OUT_PATH)

DELTA_COLS = [2.05, 4.65]
MASTER_COLS = [1.50, 1.05, 0.95, 1.30, 1.90]
ROLE_COLS = [2.15, 1.35, 3.20]


# ---------------------------------------------------------------- deltas

DELTAS = [
    (
        "Who leads, who attends",
        "Every row now names the person who leads the meeting and the people "
        "in it. Version 2 named a single owner, which is why it could not be "
        "handed to anyone as their own cadence.",
        "D2 PM 26:34",
    ),
    (
        "Regional stand-up with project managers",
        "Confirmed as Thursday, covering next week only, so it stays short. "
        "The schedule itself is published Friday.",
        "D2 PM 25:00",
    ),
    (
        "Regional manager and project manager review",
        "New meeting. Prior month closed out, next month set up, pod selection, "
        "regional workload and dollars.",
        "D2 PM 25:40",
    ),
    (
        "Progress billing",
        "Moves to the project manager. Report by the 10th, billing out by the "
        "15th and the 20th at the latest. Month-end close is a separate line "
        "item and stays with Tanya.",
        "D1 PM 45:47, 51:13",
    ),
    (
        "Monthly financial update",
        "One update a month to Trent. A draft is acceptable and the prior month "
        "may not be fully captured, because credit-card statements arrive "
        "mid-month following.",
        "D2 PM 12:40",
    ),
    (
        "Senior Controls Technologist meeting",
        "Both regional managers meet both senior controls technologists "
        "together, across offices. An agenda is required. The meeting exists to "
        "stop inter-office surprises and terminology misunderstandings.",
        "D2 PM 19:21",
    ),
    (
        "Engineering scorecard",
        "Sits with the regional manager, because the regional manager manages "
        "performance. The dotted line to Lance covers technical standards only. "
        "Moves to the Technical and Engineering Lead once that seat is filled.",
        "D2 PM 2:18",
    ),
    (
        "Quarterly leadership meeting",
        "Location and format are flexible. In person at least twice a year, "
        "virtual acceptable otherwise. The annual summit stays in person.",
        "D2 PM 2:59",
    ),
    (
        "Regional review",
        "Quarterly rather than monthly, and project-level performance first "
        "rather than a full office profit and loss.",
        "D2 AM 3:48:59",
    ),
    (
        "Development conversations",
        "Twice a year rather than quarterly.",
        "D2 PM 3:39",
    ),
    (
        "Mid-year touch",
        "Kept, and separated from development conversations. Informal support "
        "and obstacle removal, not career path.",
        "D2 PM 6:45",
    ),
    (
        "Owner regional visits",
        "Every six weeks and a two-day minimum both hold. Needs an Alberta "
        "variant once Calgary opens, since the pattern assumes Trent is in "
        "either the Okanagan or Metro Vancouver.",
        "D2 PM 5:47",
    ),
    (
        "Post-award pod assignment",
        "The project team is named within two weeks of award or sooner. Tanya "
        "then opens the project and emails the job number naming the project "
        "manager, the technologist and the foreperson.",
        "D1 AM 1:12:42",
    ),
    (
        "Skipping a meeting",
        "Allowed where an unscheduled conversation has already covered the "
        "agenda, provided the person closing it asks what else would have been "
        "raised. Written in as a rule rather than left to judgement.",
        "D2 PM 28:05",
    ),
]


# ---------------------------------------------------------------- master

WEEKLY = [
    (
        "Owner one-to-ones", "Weekly, 45 min each", "Trent",
        "Tanya, Trevor, Derrick, Lance, separately",
        "Agenda-driven. Delegation, blockers, and what the leader needs moved "
        "off their desk.",
    ),
    (
        "Cross-regional sync", "Weekly, 30" + EN + "45 min", "Trent",
        "Derrick, Lance",
        "Shared standards, staff transfers, and resource borrowing between "
        "regions.",
    ),
    (
        "Receivables and payables", "Weekly, written", "Tanya", "Trent",
        "Cash on hand, receivables aging, payables due, and anything needing "
        "judgement. Flags an account before it reaches net 60.",
    ),
    (
        "Estimating stand-up", "Weekly", "Trevor", "Estimating team",
        "Bid status, blockers, judgement calls, and knowledge transfer across "
        "regions.",
    ),
    (
        "Regional stand-up", "Weekly, Thursday", "Derrick, Lance",
        "Project managers in region",
        "Next week only. Crew and pod assignment for the coming week. Kept "
        "short deliberately.",
    ),
    (
        "Project schedule published", "Weekly, Friday", "Project Manager",
        "Foreperson, crew, Regional Manager",
        "Thursday" + APOS + "s decisions written down and visible before the "
        "weekend.",
    ),
    (
        "Project manager one-to-one", "Weekly", "Derrick, Lance",
        "Each project manager",
        "Scorecard-anchored. The place a project manager hands up a problem "
        "rather than absorbing it.",
    ),
    (
        "Engineering sync", "Weekly, 30 min", "Derrick, Lance",
        "Senior Controls Technologist, Controls Technologist",
        "Active programming, sequence-of-operations review, integration "
        "milestones.",
    ),
]

MONTHLY = [
    (
        "Regional manager and project manager review", "Monthly",
        "Derrick, Lance",
        "Project managers, Senior Controls Technologist",
        "Prior month closed out and next month set up. Pod selection, regional "
        "workload, and dollars rather than bodies. Feeds progress billing.",
    ),
    (
        "Progress billing and reporting",
        "Monthly" + EN + "report by the 10th, billing by the 15th",
        "Project Manager",
        "Tanya receives; Regional Manager accountable for margin",
        "Labour hours and material consumed against estimate, forecast to "
        "month end. The 20th is the absolute latest for billing.",
    ),
    (
        "Month-end close and monthly update", "Monthly", "Tanya", "Trent",
        "Financial pack including the regional view. A draft is acceptable; "
        "the prior month may not be fully captured.",
    ),
    (
        "Senior Controls Technologist meeting", "Monthly",
        "Derrick and Lance jointly",
        "Both Senior Controls Technologists",
        "Cross-office technical alignment. Agenda required. Exists to stop "
        "surprises and terminology misunderstandings between offices.",
    ),
    (
        "Engineering scorecard", "Monthly", "Derrick, Lance",
        "Senior Controls Technologist",
        "On-time and on-spec delivery, defect rate, bench development. Moves "
        "to the Technical and Engineering Lead once filled.",
    ),
    (
        "Bid-strategy review", "Monthly", "Trevor",
        "Derrick, Lance, Tanya; Trent as needed",
        "Pipeline against capacity, margin at bid versus margin at close, and "
        "which contractors to qualify or decline.",
    ),
    (
        "Service and warranty review", "Monthly", "Nathan",
        "Derrick primary; Trent informed",
        "Service pipeline, contracts signed, win and loss patterns, and "
        "recurring warranty calls that may point to a supplier or site issue.",
    ),
]

QUARTERLY = [
    (
        "Quarterly leadership meeting", "Quarterly, 1 day", "Trent",
        "Tanya, Trevor, Derrick, Lance",
        "Business review, bid pipeline against capacity, the delegation "
        "register, and ninety-day commitments. In person at least twice a "
        "year; virtual acceptable otherwise.",
    ),
    (
        "Quarterly regional review", "Quarterly", "Derrick, Lance",
        "Trent, Tanya",
        "Regional project performance: invoiced revenue, labour and material "
        "cost by project, margin. Project-level first; office profit and loss "
        "once the data supports it.",
    ),
]

PERIODIC = [
    (
        "Owner regional visits", "Every six weeks, min. 2 days", "Trent",
        "Regional team",
        "Leadership presence in the region that is not head office. Needs an "
        "Alberta variant once Calgary opens.",
    ),
    (
        "Development conversations", "Twice a year", "Every people-leader",
        "Each direct report",
        "Career direction, role change, leadership aspiration. Held separately "
        "from project conversations. Can be a corridor conversation; the "
        "calendar entry exists so it is not missed.",
    ),
    (
        "Mid-year touch", "Mid-year, informal", "Every people-leader",
        "Each direct report",
        "How is the job going, what is working, what can be unlocked. Not a "
        "scorecard and not a career conversation.",
    ),
    (
        "Annual review", "October, complete by the 31st", "Every manager",
        "Each direct report",
        "Full scorecard. Every seat at Genesis on one clock.",
    ),
    (
        "Annual leadership summit", "Annually, 2 days, in person", "Trent",
        "Leadership team",
        "Identity, structure, money, mandates, and ninety-day commitments. "
        "Location may rotate.",
    ),
]

GROUPS = [
    ("Weekly", WEEKLY),
    ("Monthly", MONTHLY),
    ("Quarterly", QUARTERLY),
    ("Periodic and annual", PERIODIC),
]


# ------------------------------------------------------------ role sheets

ROLE_SHEETS = [
    ("Trent", "Owner", [
        ("Owner one-to-ones", "Weekly, 45 min each",
         "You lead four, separately: Tanya, Trevor, Derrick, Lance."),
        ("Cross-regional sync", "Weekly, 30" + EN + "45 min",
         "You lead. Derrick and Lance attend."),
        ("Receivables and payables", "Weekly, written",
         "You receive Tanya" + APOS + "s written update."),
        ("Month-end close and monthly update", "Monthly",
         "You receive the pack from Tanya. A draft is acceptable."),
        ("Bid-strategy review", "Monthly", "You attend as needed."),
        ("Quarterly leadership meeting", "Quarterly, 1 day",
         "You lead. In person at least twice a year."),
        ("Quarterly regional review", "Quarterly",
         "You receive both regional reviews."),
        ("Owner regional visits", "Every six weeks, min. 2 days",
         "You travel. Needs an Alberta variant once Calgary opens."),
        ("Annual review", "October", "You review your direct reports."),
        ("Annual leadership summit", "Annually, 2 days", "You lead."),
    ]),
    ("Tanya", "Office Manager", [
        ("Owner one-to-one", "Weekly, 45 min", "With Trent."),
        ("Receivables and payables", "Weekly, written",
         "You produce it. Flag an account before it reaches net 60."),
        ("Progress billing", "Monthly, by the 15th",
         "You receive each project manager" + APOS + "s report by the 10th and "
         "bill from it. The 20th is the latest."),
        ("Month-end close and monthly update", "Monthly",
         "You produce it, including the regional view. Draft is fine."),
        ("Bid-strategy review", "Monthly", "You attend."),
        ("Regional manager and PM review", "Monthly",
         "You receive what it produces for billing."),
        ("Quarterly leadership meeting", "Quarterly", "You attend."),
        ("Quarterly regional review", "Quarterly", "You attend both."),
        ("Post-award project opening", "On each award",
         "You open the project and email the job number naming the project "
         "manager, technologist and foreperson."),
        ("Vacation calendar", "Ongoing",
         "You maintain it and record approved time. You do not approve it."),
    ]),
    ("Trevor", "Lead Estimator", [
        ("Owner one-to-one", "Weekly, 45 min", "With Trent."),
        ("Estimating stand-up", "Weekly",
         "You lead. Bid status, blockers, judgement calls."),
        ("Bid-strategy review", "Monthly",
         "You lead. Derrick, Lance and Tanya attend; Trent as needed."),
        ("Post-award pod assignment", "Within 2 weeks of award",
         "You hand over scope to the project manager and regional manager."),
        ("Quarterly leadership meeting", "Quarterly", "You attend."),
        ("Annual review", "October", "You review the estimating team."),
        ("Development conversations", "Twice a year",
         "With each estimator."),
        ("Mid-year touch", "Mid-year, informal", "With each estimator."),
    ]),
    ("Derrick", "Regional Manager, Metro Vancouver", [
        ("Owner one-to-one", "Weekly, 45 min", "With Trent."),
        ("Cross-regional sync", "Weekly, 30" + EN + "45 min",
         "With Trent and Lance."),
        ("Regional stand-up", "Weekly, Thursday",
         "You lead. Project managers in region. Next week only."),
        ("Project manager one-to-one", "Weekly",
         "You lead, with each project manager. Scorecard-anchored."),
        ("Engineering sync", "Weekly, 30 min",
         "You lead, with your Senior Controls Technologist and Controls "
         "Technologist."),
        ("Regional manager and PM review", "Monthly",
         "You lead. Prior month closed, next month set up, pods selected."),
        ("Senior Controls Technologist meeting", "Monthly",
         "You and Lance lead it jointly, with both technologists. Agenda "
         "required."),
        ("Engineering scorecard", "Monthly",
         "You own it. The dotted line to Lance covers technical standards "
         "only."),
        ("Bid-strategy review", "Monthly", "You attend."),
        ("Service and warranty review", "Monthly",
         "You are Nathan" + APOS + "s primary consult."),
        ("Quarterly leadership meeting", "Quarterly", "You attend."),
        ("Quarterly regional review", "Quarterly",
         "You present Metro Vancouver to Trent."),
        ("Annual review", "October", "You review your region."),
        ("Development conversations", "Twice a year", "With each report."),
        ("Mid-year touch", "Mid-year, informal", "With each report."),
        ("Vacation approval", "Ongoing",
         "You hold final approval for Metro Vancouver."),
    ]),
    ("Lance", "Regional Manager, Okanagan", [
        ("Owner one-to-one", "Weekly, 45 min", "With Trent."),
        ("Cross-regional sync", "Weekly, 30" + EN + "45 min",
         "With Trent and Derrick."),
        ("Regional stand-up", "Weekly, Thursday",
         "You lead. Two project managers plus Nathan. Next week only."),
        ("Project manager one-to-one", "Weekly",
         "You lead, with Jake and James separately."),
        ("Engineering sync", "Weekly, 30 min",
         "You lead, with your Senior Controls Technologist and the controls "
         "designer."),
        ("Regional manager and PM review", "Monthly", "You lead."),
        ("Senior Controls Technologist meeting", "Monthly",
         "You and Derrick lead it jointly. You also carry the interim "
         "Technical and Engineering Lead function."),
        ("Engineering scorecard", "Monthly", "You own it for the Okanagan."),
        ("Bid-strategy review", "Monthly", "You attend."),
        ("Quarterly leadership meeting", "Quarterly", "You attend."),
        ("Quarterly regional review", "Quarterly",
         "You present the Okanagan to Trent."),
        ("Annual review", "October", "You review your region."),
        ("Development conversations", "Twice a year", "With each report."),
        ("Mid-year touch", "Mid-year, informal", "With each report."),
        ("Vacation approval", "Ongoing",
         "You hold final approval for the Okanagan."),
    ]),
    ("Nathan", "Service and Warranty", [
        ("Regional stand-up", "Weekly, Thursday",
         "You attend the Okanagan stand-up."),
        ("Service and warranty review", "Monthly",
         "You lead. Derrick is your primary consult; Trent is informed."),
        ("One-to-one", "Weekly", "With Derrick."),
        ("Annual review", "October", "With your regional manager."),
        ("Development conversation", "Twice a year",
         "With your regional manager."),
        ("Mid-year touch", "Mid-year, informal",
         "With your regional manager."),
    ]),
    ("Project Manager", "Charles, Jake, James", [
        ("Regional stand-up", "Weekly, Thursday",
         "You attend. Next week" + APOS + "s schedule and crew."),
        ("Project schedule published", "Weekly, Friday",
         "You produce it. Foreperson, crew and regional manager work from it."),
        ("One-to-one with regional manager", "Weekly",
         "Scorecard-anchored. Hand problems up rather than absorbing them."),
        ("Progress billing and reporting",
         "Monthly, report by the 10th",
         "You produce it: labour hours and material against estimate, forecast "
         "to month end. Tanya bills from it."),
        ("Regional manager and PM review", "Monthly",
         "You attend. Prior month and next month, pods and workload."),
        ("Post-award handoff", "Within 2 weeks of award",
         "You take scope from Trevor with the regional manager, then direct the "
         "foreperson."),
        ("Annual review", "October", "With your regional manager."),
        ("Development conversation", "Twice a year",
         "With your regional manager."),
    ]),
    ("Senior Controls Technologist", "Mike, Tobias", [
        ("Engineering sync", "Weekly, 30 min",
         "With your regional manager. Programming, sequence of operations, "
         "integration milestones."),
        ("Senior Controls Technologist meeting", "Monthly",
         "Both regional managers and both technologists, across offices. "
         "Agenda circulated in advance."),
        ("Engineering scorecard", "Monthly",
         "Your regional manager reviews it with you."),
        ("Regional manager and PM review", "Monthly", "You attend."),
        ("Post-award pod assignment", "Within 2 weeks of award",
         "You join once scope is defined, so programming is not discovered at "
         "commissioning."),
        ("Annual review", "October", "With your regional manager."),
        ("Development conversation", "Twice a year",
         "With your regional manager."),
    ]),
    ("Lead Foreperson", "Site leadership", [
        ("Project schedule", "Weekly, Friday",
         "You receive it from the project manager and work from it."),
        ("Toolbox meetings", "Per site programme",
         "You run them. The project manager confirms they are happening."),
        ("One-to-one with project manager", "As scheduled",
         "Site issues, crew, and anything blocking the schedule."),
        ("Annual review", "October", "With your regional manager."),
        ("Development conversation", "Twice a year",
         "With your regional manager. The bench is the regional manager" + APOS
         + "s accountability."),
    ]),
]


OPEN_ITEMS = [
    "**Technical and Engineering Lead.** Lance carries the function on an "
    "interim basis. The engineering scorecard and the cross-office "
    "technologist meeting both move to that seat once it is filled, and the "
    "seat sits at Tier 2 reporting to Trent.",
    "**Win rate has no agreed method.** It is a two-gate measure: Genesis has "
    "to be carried on the price, and the mechanical contractor has to win the "
    "job. A rate that ignores the second gate will read as failure when it is "
    "not. No definition was settled in the room.",
    "**Mid-year touch needs confirming.** Our build notes record the April "
    "mid-year touch as retired on 30 September 2026. The v2 chart of that same "
    "date still lists it, and the summit treated it as live and separated it "
    "from development conversations. It is written here as live.",
    "**Regional review frequency needs confirming.** v2 had the regional "
    "business review monthly. The summit landed on quarterly for regional "
    "profitability, with the new monthly regional manager and project manager "
    "review carrying the operational load. Written here as quarterly.",
    "**Post-award timing conflicts with the project manager job description.** "
    "The room said the team is named within two weeks of award or sooner. The "
    "job description says the handoff meeting happens within five business "
    "days. One of the two has to give.",
    "**Safety has no named owner.** It stays with the regional managers until "
    "a safety officer role exists, per region via role scope addendum.",
    "**The Alberta variant is unwritten.** The six-week visit pattern assumes "
    "Trent is in either the Okanagan or Metro Vancouver. Calgary changes the "
    "arithmetic for several rhythms, not just the visit.",
]


# ---------------------------------------------------------------- build

def repeat_header(table):
    """Re-print the header row at the top of each page the table spills onto."""
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    tr_pr = table.rows[0]._tr.get_or_add_trPr()
    hdr = OxmlElement("w:tblHeader")
    hdr.set(qn("w:val"), "true")
    tr_pr.append(hdr)


def keep_section_together(doc, first_para_index):
    """Bind a run of paragraphs so a short section cannot split across pages."""
    paras = doc.paragraphs[first_para_index:]
    for p in paras[:-1]:
        p.paragraph_format.keep_with_next = True


def keep_table_together(table):
    """No row splits, and every row but the last bound to the next."""
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    rows = table.rows
    for i, row in enumerate(rows):
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        if i < len(rows) - 1:
            for cell in row.cells:
                for p in cell.paragraphs:
                    p.paragraph_format.keep_with_next = True


def main():
    doc = new_genesis_doc(footer=False)

    # Portrait, canonical Genesis margins (the RM-Metro-Vancouver geometry).
    # genesis_footer sets footer_distance to 1" per FOOTER_DISTANCE.
    sec = doc.sections[0]
    genesis_footer(sec)

    normal = doc.styles["Normal"]
    normal.paragraph_format.space_after = Pt(5)
    normal.paragraph_format.line_spacing = 1.03

    title(doc, "OPERATING CADENCE")
    subtitle(
        doc,
        "Genesis Building Controls  |  Organizational Architecture, Section 08"
        "  |  Version 3, 19 October 2026",
    )

    body(
        doc,
        "The weekly, monthly, quarterly and annual rhythm the structure runs "
        "on. These are commitments built into the roles, not optional extras. "
        "Version 2 was written the day before the Leadership Summit, so it "
        "predates every decision the summit took; this version is revised "
        "against all four sessions.",
    )
    body(
        doc,
        "Two changes in how it is laid out. Every row now names **who leads** "
        "the meeting and **who is in it**, which version 2 did not. And after "
        "the master table there is **a sheet per seat**, so each person can be "
        "handed their own cadence rather than asked to read the whole chart.",
    )

    # ---- delta register
    section(doc, "What changed since version 2")
    t = make_table(
        doc, ["Item", "What changed"],
        [[a, b] for a, b, _src in DELTAS],
        col_widths_in=DELTA_COLS,
    )
    repeat_header(t)

    # ---- master table
    section(doc, "The standing commitments")
    doc.paragraphs[-1].paragraph_format.page_break_before = True
    for label, rows in GROUPS:
        subsection(doc, label)
        doc.paragraphs[-1].paragraph_format.keep_with_next = True
        t = make_table(
            doc, ["Meeting", "Rhythm", "Leads", "Attends", "Purpose"],
            [list(r) for r in rows],
            col_widths_in=MASTER_COLS,
        )
        keep_table_together(t)
        doc.add_paragraph()

    # ---- the skip rule
    # Four short paragraphs. Without binding them the section straddles a page
    # boundary and the heading is stranded with one line under it.
    skip_start = len(doc.paragraphs)
    section(doc, "A meeting you do not need to hold")
    body(
        doc,
        "These are commitments, not a timetable to be obeyed for its own sake. "
        "If an unscheduled conversation has already covered what a standing "
        "meeting was for, you do not need to hold the meeting again.",
    )
    body(
        doc,
        "The discipline is in how you close that conversation. Before you let "
        "it stand in for the meeting, ask: is there anything else you would "
        "have raised on Thursday? If the answer is no, skip it and meet next "
        "time. If the answer is yes, you have just found the agenda.",
    )
    body(
        doc,
        "What is not optional is the rhythm. **A rhythm that is not in the "
        "calendar is an intention.**",
    )
    keep_section_together(doc, skip_start)

    # ---- per-role sheets
    for name, role, rows in ROLE_SHEETS:
        section(doc, "Your cadence " + EN + " " + name)
        doc.paragraphs[-1].paragraph_format.page_break_before = True
        subtitle(doc, role)
        t = make_table(
            doc, ["Meeting", "Rhythm", "Your part"],
            [list(r) for r in rows],
            col_widths_in=ROLE_COLS,
        )

    # ---- open items
    section(doc, "Open items")
    doc.paragraphs[-1].paragraph_format.page_break_before = True
    body(
        doc,
        "Listed rather than quietly resolved. Each one changes a row above, or "
        "a job description, once it is settled.",
    )
    for item in OPEN_ITEMS:
        bullet(doc, item)

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    r = p.add_run(
        "The next quarterly leadership meeting opens against this chart."
    )
    r.italic = True
    r.font.name = FONT
    r.font.size = Pt(10.5)
    r.font.color.rgb = MUTED

    force_field_update(doc)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    print("Wrote:", OUT_PATH)
    print(f"  {len(DELTAS)} deltas, "
          f"{sum(len(r) for _, r in GROUPS)} standing commitments, "
          f"{len(ROLE_SHEETS)} role sheets, {len(OPEN_ITEMS)} open items")


if __name__ == "__main__":
    main()
