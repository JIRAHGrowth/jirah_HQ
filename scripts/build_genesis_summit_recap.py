"""
Build the Genesis Leadership Summit recap - the two-page (double-sided)
leave-behind Joshua presents to Trent at the weekly meeting.

Source: the four Fireflies session summaries and transcripts from the
1-2 October 2026 summit, filed at
  06 - Sprint & Facilitation/Session Recordings & Transcripts/Leadership Summit Oct 2026/

Three sections, in the order Joshua asked for them:
  1. Executive summary
  2. Discussion highlights and insights
  3. Summary of actions and next steps by person

Editorial rules driving this build:

  1. Fireflies speaker labels are numeric and the per-session role attributions
     in its auto-summaries are wrong in places - it calls Trevor a regional
     manager and Tanya a finance lead. Roles here follow the locked Genesis org
     architecture: Trent (Owner), Tanya (Office Manager), Trevor (Lead
     Estimator), Derrick (RM Metro Vancouver), Lance (RM Okanagan + interim
     Technical and Engineering Lead), Nathan (Service and Warranty).
  2. "Derek" in the transcripts is Derrick. Canonical spelling throughout.
  3. Two people named in the transcripts have no canonical spelling anywhere in
     the workspace - the controls designer (rendered "Pernita"/"Perina") and the
     senior technologist candidate (rendered "Ravi"). Both are referred to by
     role rather than risk a misspelled name in a client leave-behind.
  4. The apprentice whose pay increase was missed is not named. The insight is
     the absent process owner, not the individual, and naming him in a
     leave-behind about a payroll error serves nothing.
  5. Financial figures are taken from Tanya's verbal report at 03:34 on Day 2
     morning, not from the Fireflies summary, which garbles the net-30 split.

The actions heading carries page_break_before, so the table opens the reverse
side. A standalone break paragraph was tried first and yielded a blank page 2
whenever page 1 filled exactly.

Canonical Genesis Word format via scripts/jirah_docx.py.
"""

import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    EM, EN, MUTED, FONT,
    new_genesis_doc, title, subtitle, section, subsection,
    body, bullet, make_table, force_field_update,
)

APOS = "’"

OUT_PATH = (
    ACTIVE_CLIENTS
    / "Genesis Systems"
    / "07 - Deliverables"
    / "Drafts"
    / "Genesis-Leadership-Summit-Recap-v1.docx"
)
assert_no_legacy_segment(OUT_PATH)

ACTION_COLS = [1.55, 5.15]


# ---------------------------------------------------------------- content

HIGHLIGHTS = [
    (
        "Structure now follows geography.",
        "A flat organization could not scale across offices. Metro Vancouver and "
        "the Okanagan become distinct verticals, each with its own leadership and "
        "its own view of margin and profitability; Calgary is planned as the "
        "third. Project pods " + EM + " project manager, senior controls "
        "technologist, lead foreperson " + EM + " are now assigned at award, "
        "rather than discovered when a shop-drawing request reveals that nobody "
        "has started.",
    ),
    (
        "Estimating is the binding constraint on growth.",
        "Not field capacity, and not cash. Calgary cannot open until a locally "
        "based estimator is hired and ramped, with roughly six months expected "
        "between that hire and accepting Calgary bids. Across the two days the "
        "commitment widened from one estimator to two " + EM + " Calgary and "
        "Vancouver both.",
    ),
    (
        "Selectivity became permission.",
        "Repeated bids to contractors who never award are consuming the capacity "
        "growth depends on, and bid go/no-go now sits explicitly with Trevor. The "
        "discipline attached to it is to qualify before declining " + EM + " "
        "confirm whether Genesis is a genuine contender or only a price check.",
    ),
    (
        "Labour cost, not labour hours.",
        "Estimates built around individual high performers understate real "
        "effort, and an apprentice-weighted crew can run more hours at a lower "
        "cost than a journeyman crew. One dry-room expansion " + EM + " a "
        "near-identical repeat of work already done once " + EM + " still ran "
        "materially over its estimated labour.",
    ),
    (
        "The operations software is the shared dependency.",
        "It appears in nearly every leader" + APOS + "s ninety-day commitment and "
        "is not yet live. Until it is, job-close margins and win rates cannot be "
        "tracked and the estimating-to-project flow stays blocked. Trent took "
        "ownership of driving it to launch.",
    ),
    (
        "The team map exposed a structural gap.",
        "Working Genius put invention almost entirely with Trent, and enablement "
        "strongly across all five " + EM + " a team well built for turning "
        "decisions into execution, and thin on originating and galvanizing ideas. "
        "Several strong discernment profiles also mean consensus can be slow; "
        "functional ownership is the decision rule when it is.",
    ),
    (
        "The real gaps surfaced in the small things.",
        "An apprentice finished his final year of school in July and his pay "
        "increase was missed, because hours, schooling and pay progression had no "
        "single owner. Vacation approval, vehicle eligibility and regional wage "
        "structures were all running on precedent rather than policy.",
    ),
]

ACTIONS = [
    (
        "**Trent**\nOwner",
        "Recruit estimator capacity for Calgary and Vancouver both. "
        "Settle the third senior controls technologist " + EM + " the candidate "
        "now in process, or continue the search. "
        "Hold intentional one-on-ones with staff who have expressed Calgary "
        "interest, to separate real commitment from willingness to consider. "
        "Drive the operations software to launch. "
        "Communicate the new leadership structure to all staff.",
    ),
    (
        "**Tanya**\nOffice Manager",
        "Build location-level profit-and-loss reporting into the monthly routine. "
        "Move time-and-material billing to a deadline-based rhythm immediately "
        "after progress billing, to pull cash in sooner. "
        "Own apprentice hours, schooling and pay progression. "
        "Provide one monthly financial update; draft figures are acceptable.",
    ),
    (
        "**Trevor**\nLead Estimator",
        "Finalize the assemblies list, so pricing updates at component level "
        "instead of by blanket markup. "
        "Stand up a monthly or quarterly portfolio review with the regional "
        "managers and Tanya. "
        "Qualify contractor relationships before moving them to no-response.",
    ),
    (
        "**Derrick**\nRegional Manager,\nMetro Vancouver",
        "Put recurring one-on-ones in the calendar, starting with Charles in the "
        "project manager seat. "
        "Have the deliberate conversation with the Vancouver team about the "
        "regional manager role " + EM + " the rollout was soft, and it has not "
        "yet been said out loud. "
        "Fix personal task capture. "
        "Get hands-on in the operations software. "
        "Delegate rather than absorb the day" + APOS + "s fires.",
    ),
    (
        "**Lance**\nRegional Manager,\nOkanagan",
        "**(30 days)** Review the new project manager job descriptions with Jake "
        "and James, inside the annual review process. "
        "Train the controls designer and delegate engineering work. "
        "Improve office-wide communication, not only one-to-one. "
        "Begin a monthly review of project workload and dollars. "
        "Re-engage existing clients directly.",
    ),
    (
        "**Joshua Marshall**\nJIRAH Growth\nPartners",
        "**(30 days)** Deliver the vacation request process, ahead of the "
        "November" + EN + "December planning window. "
        "Rebuild the cadence chart role by role " + EM + " who leads each "
        "meeting, who attends, its purpose. "
        "Build the decision-making tree. "
        "Circulate these commitments and resurface them on a thirty-day rhythm.",
    ),
]
OPEN_ITEMS = [
    "**Technical and Engineering Lead.** Lance holds the seat on an interim "
    "basis; the permanent role sits at Tier 2, reporting to Trent. Candidate "
    "readiness and the development path are both still open.",
    "**Safety accountability.** One named owner is still required. "
    "Responsibility stays with the regional managers until a formal safety "
    "officer role exists.",
    "**Project win-rate method.** No agreed definition or tracking mechanism "
    "yet " + EM + " and one of the measures the operations software is meant to "
    "produce.",
    "**Foreman A and B classifications, project-manager vehicle eligibility, "
    "and regional wage structures.** All to be settled before the annual review "
    "cycle and the wider role-description rollout.",
]


# ---------------------------------------------------------------- build

def cell_lines(doc_table, row_idx, col_idx, text):
    """Render a newline-delimited owner cell as stacked paragraphs."""
    from jirah_docx import add_runs, TABLE_PT  # type: ignore
    cell = doc_table.rows[row_idx].cells[col_idx]
    cell.text = ""
    lines = text.split("\n")
    for i, line in enumerate(lines):
        p = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        add_runs(p, line, size=TABLE_PT)


def main():
    doc = new_genesis_doc()

    # The shared Normal style carries Word's default 8pt space-after and 1.08
    # line spacing. This document has to hold to two physical sides, so tighten
    # both here rather than in jirah_docx, where other builders depend on the
    # existing metrics.
    normal = doc.styles["Normal"]
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.line_spacing = 1.0

    title(doc, "GENESIS LEADERSHIP SUMMIT")
    subtitle(
        doc,
        "Recap and Ninety-Day Commitments  |  1" + EN + "2 October 2026, Kelowna"
        "  |  Prepared by JIRAH Growth Partners",
    )

    # ---- 1. Executive summary
    section(doc, "Executive Summary")
    body(
        doc,
        "Genesis held its first annual Leadership Summit in Kelowna on 1"
        + EN + "2 October 2026 " + EM + " two days, six people, one purpose: to "
        "move the company off a flat structure built around a single owner and "
        "onto a regional operating model that can carry it to $10 million.",
    )
    body(
        doc,
        "The two days produced three things. A leadership team was formally "
        "commissioned " + EM + " four seats reporting to Trent, each named out "
        "loud with its mandate, its measure and its signed job description, with "
        "Nathan" + APOS + "s service and warranty seat introduced alongside "
        "them. A decision structure was walked line by line, so that bid "
        "go/no-go, post-award handoff, procurement consultation, progress "
        "billing and safety each now have a named owner rather than a shared "
        "assumption. And every leader stated their own ninety-day commitments "
        "out loud; those are recorded overleaf.",
    )
    body(
        doc,
        "The financial backdrop is the strongest in the company" + APOS + "s "
        "history: $9.7 million in current contracts, $6.6 million of it still "
        "unbilled, roughly $6.5 million in projected sales for the year, and "
        "$950,000 in fiscal-year-to-date profit, against $1.1 million in "
        "receivables and approximately $100,000 of payables due inside thirty "
        "days. Alberta is therefore being planned from strength rather than "
        "pressure " + EM + " prudent growth, not a chase. The single "
        "behavioural shift underneath all of it is delegation.",
    )

    # ---- 2. Discussion highlights
    section(doc, "Discussion Highlights and Insights")
    for head, text in HIGHLIGHTS:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_before = Pt(5)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(head + "  ")
        r.bold = True
        r.font.name = FONT
        r.font.size = Pt(10.5)
        from jirah_docx import add_runs  # type: ignore
        add_runs(p, text)

    # ---- 3. Actions by person
    # page_break_before on the heading itself, not a standalone break
    # paragraph - an empty break paragraph lands on its own page when page 1
    # is already full, and yields a blank side.
    section(doc, "Summary of Actions and Next Steps by Person")
    doc.paragraphs[-1].paragraph_format.page_break_before = True
    body(
        doc,
        "Each leader stated these commitments in their own words on the "
        "afternoon of Day 2. They run ninety days, from 2 October 2026 to "
        "31 December 2026, except where marked. Items marked **(30 days)** "
        "were pulled forward in the room.",
    )

    tbl = make_table(
        doc,
        ["Owner", "Commitments"],
        [[owner.replace("\n", " "), work] for owner, work in ACTIONS],
        col_widths_in=ACTION_COLS,
    )
    for i, (owner, _) in enumerate(ACTIONS):
        cell_lines(tbl, i + 1, 0, owner)

    section(doc, "Open Items Still Needing an Owner")
    for item in OPEN_ITEMS:
        bullet(doc, item)

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    r = p.add_run(
        "The next quarterly leadership meeting opens against this page."
    )
    r.italic = True
    r.font.name = FONT
    r.font.size = Pt(10.5)
    r.font.color.rgb = MUTED

    force_field_update(doc)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    print("Wrote:", OUT_PATH)


if __name__ == "__main__":
    main()
