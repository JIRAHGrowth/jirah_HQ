"""
Build the Genesis vacation pick policy and Trent's staff announcement.

Two outputs, one script, because the announcement restates the policy's rules
and the two must not drift apart.

Source: Leadership Summit Day 1 afternoon, 2:26:37-2:40:00 (the time-off
block), plus Joshua's decisions of 19 Oct 2026 on the open items that session
left unresolved.

Rules as settled:
  - Approval precedes booking. This is the actual problem being solved.
  - Annual window 15 Nov - 31 Dec for the following calendar year. Inside the
    window requests are weighed together, not first-come.
  - At least one full week must be picked inside the window (Joshua's addition:
    encourage real time away, not scattered days).
  - From 1 Jan, first-come, first-served, still subject to approval.
  - 14 days' notice to change booked dates or to claim remaining days.
  - Regional Manager holds final approval. Trent approves senior leaders, and
    any overlap beyond two days in a two-person function. Tanya administers.
  - Coverage floors: no function unattended; never two Senior Controls
    Technologists or two estimators away at once; one RM always on; 60% of the
    leadership group available.
  - Seniority is two-fold and in this order: position in the org chart, then
    length of service.

Editorial rules:
  1. Plain language. Joshua asked for this explicitly - no consultant register,
     no em-dash-heavy construction, short declarative sentences, second person.
     Typography follows the locked Genesis conventions in BUILD-NOTES: en-dash
     only, never em-dash, and straight apostrophes.
  2. No Trevor exception. His July week falls out of the seniority rule
     (leadership layer, longest tenure in it) without a named clause, and a
     named clause would invite others to ask for one.
  3. Seniority is scoped to the booking window only. Lance was explicit at
     2:35:06 that a senior person must not bump an approved booking late.
  4. Sick time and emergencies are carved out explicitly. Trent raised this at
     2:36:36 and without the carve-out the policy reads harsher than intended.
  5. The announcement is Trent's voice, first person. JIRAH does not appear.
     Precedent: the Summit team brief.
  6. Entitlement (days by tenure, BC Employment Standards minimums) is out of
     scope. That lane belongs to Andrea at Rascal HR - Joshua set that boundary
     himself at Day 1 afternoon 1:55:10 on the comp equivalent.

Genesis canonical Word format via scripts/jirah_docx.py.
"""

import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from docx.shared import Pt

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    EN, FONT,
    new_genesis_doc, genesis_footer, title, subtitle, section, subsection,
    body, bullet, make_table, force_field_update,
)

APOS = "'"

DRAFTS = ACTIVE_CLIENTS / "Genesis Systems" / "07 - Deliverables" / "Drafts"
POLICY_PATH = DRAFTS / "Genesis-Vacation-Policy-v1.docx"
ANNOUNCE_PATH = DRAFTS / "Genesis-Vacation-Announcement-Trent-v1.docx"
for _p in (POLICY_PATH, ANNOUNCE_PATH):
    assert_no_legacy_segment(_p)

APPROVER_COLS = [3.45, 3.25]


def keep_table_together(table):
    """Make a table atomic: no row splits, and every row bound to the next."""
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    rows = table.rows
    for i, row in enumerate(rows):
        tr_pr = row._tr.get_or_add_trPr()
        cant = OxmlElement("w:cantSplit")
        tr_pr.append(cant)
        if i < len(rows) - 1:
            for cell in row.cells:
                for p in cell.paragraphs:
                    p.paragraph_format.keep_with_next = True


def start_doc():
    doc = new_genesis_doc(footer=False)
    genesis_footer(doc.sections[0])
    normal = doc.styles["Normal"]
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.05
    return doc


# ------------------------------------------------------------------ policy

def build_policy():
    doc = start_doc()

    title(doc, "VACATION POLICY AND BOOKING PROCESS")
    subtitle(
        doc,
        "Genesis Building Controls  |  Effective 15 November 2026  |  "
        "Draft v1 for review",
    )

    section(doc, "Why we have this")
    body(
        doc,
        "Genesis has always been flexible about time off and we want to keep it "
        "that way. This policy is not about giving you less time away. It is "
        "about knowing far enough ahead that we can cover the work.",
    )
    body(
        doc,
        "We have been caught out a few times. Two people from the same "
        "two-person team booked the same week and we only found out late. "
        "Someone booked a trip before asking and we were stuck approving it. "
        "None of that was anyone" + APOS + "s fault. We never had a process. "
        "Now we do.",
    )

    section(doc, "The basic rule")
    body(
        doc,
        "**Get your time off approved before you book anything.** Do not put "
        "money down on flights, a cabin, or anything else you cannot cancel "
        "until your time is approved.",
    )
    body(
        doc,
        "Tell your family this as well. Most of the trouble we have had started "
        "with someone else booking a trip on your behalf and telling you after.",
    )

    section(doc, "How to book your time")
    subsection(doc, "15 November to 31 December is the booking window")
    body(
        doc,
        "Every year, this is when you request your vacation for the following "
        "year. Requests made inside the window are looked at together, not in "
        "the order they arrive, so there is no advantage to being first. Where "
        "two people want the same weeks and we cannot cover both, we use "
        "seniority to decide.",
    )
    subsection(doc, "Pick at least one full week inside the window")
    body(
        doc,
        "We want people taking real time off, not just the odd day here and "
        "there. So at least one full week of your vacation has to be chosen "
        "during the November to December window.",
    )
    subsection(doc, "The rest of your days are up to you")
    body(
        doc,
        "Book them in the window if you already know your plans. Or leave them "
        "and book them later in the year.",
    )
    subsection(doc, "From 1 January it is first come, first served")
    body(
        doc,
        "Requests made after the window closes are handled in the order they "
        "arrive. They still need approval. Check the calendar before you ask. "
        "If the week you want is open, there is a good chance you will get it.",
    )

    section(doc, "Changing dates, or booking the days you did not claim")
    body(
        doc,
        "Give us **at least 14 days" + APOS + " notice** if you want to change "
        "dates you have already booked, or to book days you left unclaimed in "
        "the window.",
    )
    body(
        doc,
        "Less than 14 days is not an automatic no. It only means we may not be "
        "able to make it work.",
    )

    # The approver table must not straddle a page boundary. Binding the heading
    # to it and making every row unsplittable lets Word float the whole block to
    # the next page when it does not fit, rather than stranding a row - a forced
    # page break here would do the job but leave page 1 half empty.
    section(doc, "Who approves your time")
    doc.paragraphs[-1].paragraph_format.keep_with_next = True
    approver_table = make_table(
        doc,
        ["If you are", "Your time off is approved by"],
        [
            ["Working in Metro Vancouver", "Derrick"],
            ["Working in the Okanagan", "Lance"],
            ["On the leadership team", "Trent"],
            [
                "Asking for time that overlaps a colleague in a two-person "
                "function by more than two days",
                "Trent, as well as your Regional Manager",
            ],
        ],
        col_widths_in=APPROVER_COLS,
    )
    keep_table_together(approver_table)
    body(
        doc,
        "Tanya keeps the vacation calendar and records approved time. She does "
        "not approve it. Ask your Regional Manager.",
    )
    body(
        doc,
        "If you have a question about any of this, ask your Regional Manager. "
        "If the question is about your Regional Manager, ask Trent.",
    )

    section(doc, "Coverage, and why a request might be turned back")
    body(
        doc,
        "We do not leave any part of the company unattended. In practice that "
        "means:",
    )
    bullet(
        doc,
        "**Senior Controls Technologists.** Not both away at the same time.",
    )
    bullet(doc, "**Estimating.** Not both away at the same time.")
    bullet(doc, "**Regional Managers.** At least one on at all times.")
    bullet(
        doc,
        "**The leadership team.** At least 60 per cent available at any time.",
    )
    body(
        doc,
        "If two people in one of these functions want overlapping time, a short "
        "overlap of up to two days can be approved by your Regional Manager. "
        "Anything longer needs Trent" + APOS + "s approval.",
    )
    body(
        doc,
        "Single days and long weekends are rarely a problem. Overlapping full "
        "weeks are where coverage breaks.",
    )
    body(
        doc,
        "One part of this is on you. If a bid closes or a project milestone "
        "lands in the week you want, say so when you request it.",
    )

    section(doc, "How we settle a conflict")
    body(
        doc,
        "When two requests clash and we cannot cover both, we look at two "
        "things, in this order:",
    )
    bullet(doc, "**Where the role sits in the organization.**")
    bullet(doc, "**How long you have been at Genesis.**")
    body(
        doc,
        "This only applies to requests inside the November to December window. "
        "Once your time is approved it is yours. Nobody more senior can come "
        "along later and take it.",
    )

    section(doc, "Sick days and emergencies")
    body(
        doc,
        "This policy covers planned vacation, not sick days or family "
        "emergencies. Those are handled the way they always have been. Let "
        "your Regional Manager know as soon as you can.",
    )

    # Bound to its paragraph so the heading cannot strand at a page foot.
    section(doc, "The calendar")
    doc.paragraphs[-1].paragraph_format.keep_with_next = True
    body(
        doc,
        "There is one vacation calendar for the whole company and Tanya "
        "maintains it. Only approved time goes on it. Look at it before you "
        "request: it is the fastest way to find a week that will be easy to "
        "approve.",
    )

    force_field_update(doc)
    POLICY_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(POLICY_PATH)
    print("Wrote:", POLICY_PATH)


# ------------------------------------------------------------ announcement

def build_announcement():
    doc = start_doc()

    title(doc, "BOOKING YOUR 2027 VACATION")
    subtitle(
        doc,
        "Draft message from Trent to all staff  |  for review before sending",
    )

    body(doc, "Team,", justify=False)
    body(
        doc,
        "A short but important note on how we are handling vacation from here "
        "on.",
    )
    body(
        doc,
        "Genesis has always been generous with time off and I do not want that "
        "to change. But we have grown, and a few times this year we have been "
        "caught short. Two people from the same two-person team off the same "
        "week. A trip booked before anyone asked us. That is on me for never "
        "putting a process in place. We have one now.",
    )
    body(doc, "Here is what is new.", justify=False)

    body(
        doc,
        "**Get approval before you book.** Do not put money down on a trip "
        "until your time off is approved. If you book first, I cannot promise "
        "we will be able to say yes.",
    )
    body(
        doc,
        "**Pick your 2027 vacation between 15 November and 31 December.** "
        "Requests in that window are looked at together rather than in the "
        "order they come in, so there is no advantage to being first. From "
        "1 January it moves to first come, first served.",
    )
    body(
        doc,
        "**Choose at least one full week during that window.** I want people "
        "taking real time off, a week at a time, not just the odd day. The "
        "rest of your days you can book now or later, whichever suits you.",
    )
    body(
        doc,
        "**Give us 14 days" + APOS + " notice** if you want to change your "
        "dates, or to book the days you did not claim in the window.",
    )
    body(
        doc,
        "**Your Regional Manager approves your time.** Derrick in Metro "
        "Vancouver, Lance in the Okanagan. Tanya keeps the calendar. Have a "
        "look at it before you ask, so you can see what is already taken.",
    )

    body(
        doc,
        "The one thing we have to protect is coverage. We cannot have both "
        "Senior Controls Technologists away at once, or both estimators, and we "
        "need a Regional Manager on at all times. That is the only reason a "
        "request would come back to you.",
    )
    body(
        doc,
        "None of this is meant to make time off harder to get. It is meant to "
        "make it certain. Once your week is approved it is yours, and you can "
        "book the cabin without wondering.",
    )
    body(
        doc,
        "The full policy is attached. If you have questions, ask Derrick or "
        "Lance.",
    )

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    r = p.add_run("Trent")
    r.font.name = FONT
    r.font.size = Pt(10.5)

    force_field_update(doc)
    doc.save(ANNOUNCE_PATH)
    print("Wrote:", ANNOUNCE_PATH)


if __name__ == "__main__":
    build_policy()
    build_announcement()
