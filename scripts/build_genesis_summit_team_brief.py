"""
Build the STAFF-FACING Genesis Leadership Summit brief.

Source: Genesis-Leadership-Summit-v2.docx (the run sheet, prepared for Trent
and approved by him 16 Sep 2026). That document is an internal facilitation
instrument - block-by-block beats, failure modes, the disclosure-line table,
the loss-leader script, the open-items list. None of that travels.

This version is what Trent hands the four leaders before the 1:1s. Three
editorial rules drove it:

  1. Trent voice, first person. JIRAH appears once, as facilitator.
  2. Timelines, topics and outcomes only. Every "how it runs" and "what to
     watch for" note is cut.
  3. Full transparency on the seats - the 1:1s are the input mechanism, so the
     four arrive at the summit already knowing their mandate and the
     commissioning becomes public confirmation rather than reveal.

Two deliberate withholdings: the Day 1 puzzle and the Day 2 floor grid are
named as team exercises without their mechanics, because both collapse if the
participants know the setup in advance.

Block times follow the v2 summary tables, not the v2 prose headers - the prose
headers for the Day 1 afternoon (13:00 puzzle, 13:30 first team) contradict the
summary table (13:00-14:15, 14:30-15:30) and the table arithmetic is the one
that reconciles with the stated block lengths.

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
    new_genesis_doc, title, subtitle, section,
    body, bullet, make_table,
)

APOS = "’"
LDQ, RDQ = "“", "”"

OUT_PATH = (
    ACTIVE_CLIENTS
    / "Genesis Systems"
    / "07 - Deliverables"
    / "Drafts"
    / "Genesis-Leadership-Summit-Team-Brief-v1.docx"
)
assert_no_legacy_segment(OUT_PATH)

AGENDA_COLS = [1.05, 2.15, 3.50]
SEAT_COLS = [1.75, 3.15, 1.80]


def meta(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.name = FONT
    r.font.size = Pt(9.5)
    r.font.color.rgb = MUTED


def build():
    doc = new_genesis_doc()

    title(doc, "GENESIS LEADERSHIP SUMMIT")
    subtitle(doc, "Two days off-site with the leadership team")
    meta(doc, "Genesis Building Controls Ltd.  |  For Derrick, Lance, Trevor and Tanya  |  September 2026")
    doc.add_paragraph()

    body(
        doc,
        f"I am taking the four of you off-site for two days. This is not a planning "
        f"retreat and it is not a review of last year. Genesis is changing shape {EM} "
        f"we are moving from a flat company where most decisions came to me, to one "
        f"with named leaders who own their own ground. These two days are where that "
        f"change becomes real, out loud, in front of each other.",
    )
    body(
        doc,
        f"What follows is the shape of the two days and what each session is meant to "
        f"produce. Joshua Marshall of JIRAH Growth Partners facilitates. Before the "
        f"summit he will sit down with each of you one-to-one, and this document is "
        f"what those conversations work from {EM} so read it with a pen. Where you "
        f"think something is wrong, missing, or lands on the wrong person, that is "
        f"exactly what he wants to hear.",
    )

    section(doc, "What the two days are for")
    bullet(doc, "**Legitimize.** I name the four leadership seats publicly and explain why the structure is changing.")
    bullet(doc, "**Clarify.** Each of you leaves knowing what you own, what you decide alone, and what still comes to me.")
    bullet(doc, f"**Transfer.** The explicit handoff {EN} what I am putting down so I can pursue Alberta and net-new business, who picks each piece up, and by when.")
    bullet(doc, "**Build the team.** You all know each other. This team, in this configuration, has never existed before. Part of the two days is spent building it.")

    section(doc, "The four leadership seats")
    body(
        doc,
        "These are settled. They are in this document now rather than being revealed "
        "on the day, because I would rather you arrive having thought about your seat "
        "than hear it for the first time in a room.",
        justify=False,
    )
    doc.add_paragraph()
    make_table(
        doc,
        ["Seat", "Accountable for", "Measured on"],
        [
            [
                f"Derrick{APOS}s seat\nRegional Manager {EN} Metro Vancouver",
                "Metro Vancouver people, projects, service delivery, performance, and the trade bench.",
                "Regional gross margin; WCB claim trend",
            ],
            [
                f"Lance{APOS}s seat\nRegional Manager {EN} Okanagan, and Technical Lead",
                "Okanagan people, projects, performance, and the trade bench. Plus firm-wide technical standards.",
                "Regional gross margin; inbound-call volume trend",
            ],
            [
                f"Trevor{APOS}s seat\nLead Estimator, all regions",
                "The margin Genesis commits to at bid time, and which opportunities the firm pursues.",
                "Margin-at-bid versus margin-at-close",
            ],
            [
                f"Tanya{APOS}s seat\nOffice Manager, all regions",
                f"That the numbers are right and the money moves {EM} receivables, payables, payroll, month-end close, statutory compliance, and HR administration.",
                "Days sales outstanding",
            ],
        ],
        col_widths_in=SEAT_COLS,
    )
    body(
        doc,
        f"One further seat is introduced on Day 1: Nathan moves to Service & Warranty "
        f"Coordinator, accountable for the service revenue we are not yet capturing "
        f"{EN} warranty conversion, existing-client expansion, and new service accounts "
        f"{EN} reporting to Derrick and measured on service contracts signed. Nathan is "
        f"not on the leadership team; the seat is new and the room should understand it.",
    )

    section(doc, f"Day one {EN} identity and structure")
    body(
        doc,
        f"The {LDQ}why{RDQ} and the {LDQ}who.{RDQ} 08:00 to 16:00, coffee on at 07:45.",
        justify=False,
    )
    doc.add_paragraph()
    make_table(
        doc,
        ["Time", "Session", "What we leave with"],
        [
            [f"08:00 {EN} 08:30", "Opening round", "Every voice in the room inside ten minutes, and an honest read on what each of us is walking in with."],
            [f"08:30 {EN} 08:50", "The map", "A shared understanding of the two days and the rules of the room."],
            [f"08:50 {EN} 09:35", "Where Genesis came from", f"My account of it {EN} what we were in 2017, why flat worked, why it stopped working, what is changing and what is not, and how my own role changes."],
            [f"09:35 {EN} 10:20", "The commissioning", "Each of the four seats named out loud, its mandate and measure stated, and a signed job description handed over."],
            [f"10:20 {EN} 10:35", "Break", ""],
            [f"10:35 {EN} 11:10", "The next twelve to twenty-four months", "The $10M destination said plainly, Alberta made concrete, and ten minutes of real questions."],
            [f"11:10 {EN} 12:15", "Walking the seats", f"The full structure read together, Nathan{APOS}s seat introduced, and the awkward edges found now rather than in month two {EN} jobs spanning both regions, who the Lead Foreperson answers to, who names Service Technicians."],
            [f"12:15 {EN} 13:00", "Lunch", "On site."],
            [f"13:00 {EN} 14:15", "Team exercise and debrief", "Shared language for how this group behaves under a problem it has not seen before. Deliberately not explained in advance."],
            [f"14:15 {EN} 14:30", "Break", ""],
            [f"14:30 {EN} 15:30", "First team", f"The shift named: from today, your first team is this table rather than your crew, region or function. Then an hour of uninterrupted personal history {EN} seven minutes each, and worth protecting."],
            [f"15:30 {EN} 16:00", "Open questions", "My own list of things I have wanted this group in a room to settle. Each item is settled now, routed to a Day 2 session, or parked with an owner and a date."],
            ["Evening", "Dinner", "No agenda, no flip charts. Dinner is on me."],
        ],
        col_widths_in=AGENDA_COLS,
    )

    section(doc, f"Day two {EN} money, mandates, and mechanics")
    body(
        doc,
        f"The {LDQ}how.{RDQ} 08:00 to 16:00 again. We open with the money, because the "
        f"role charters and the handoff both need that vocabulary to mean anything.",
        justify=False,
    )
    doc.add_paragraph()
    make_table(
        doc,
        ["Time", "Session", "What we leave with"],
        [
            [f"08:00 {EN} 09:30", "Six Types of Working Genius", f"A map of where this team is stacked and where it is thin, and three concrete uses for it {EN} how we design meetings, how we delegate, and how we read friction between us."],
            [f"09:30 {EN} 09:45", "Break", ""],
            [f"09:45 {EN} 11:00", "How this business makes money", f"One real job walked from bid to close, the roll-up from job to region to company, and each seat{APOS}s scoreboard defined. This session opens real regional numbers {EN} revenue, direct costs and gross margin by region, margin-at-bid against margin-at-completion. If you are going to be held to regional profitability, you need to be able to see it."],
            [f"11:00 {EN} 12:00", "Role charters", "One page per leader, written in your own words and then presented to the others to be challenged. The point of the challenge round is to find sentences two of you both claim, and work none of you claimed."],
            [f"12:00 {EN} 13:00", "The handoff", f"A written transfer schedule {EN} every item currently running through me, with a name against it, an authority stage, and a date. This is the primary written output of the two days and it is circulated within three days."],
            [f"13:00 {EN} 13:45", "Lunch", "On site."],
            [f"13:45 {EN} 14:45", "Team exercise and debrief", "A second exercise, on our feet, about shared memory and knowing when to stop and confer. It sets up the session that follows."],
            [f"14:45 {EN} 15:25", "Operating rhythm and communication plan", f"The meeting stack decided with actual days and times {EN} weekly leadership, monthly financial review, quarterly review on the October / April clock, and this summit annually. Plus the escalation path, and what we say to staff, who says it, and by when."],
            [f"15:25 {EN} 15:40", "Ninety-day commitments", "Top three per leader, said out loud and written on one shared page. That page is the first agenda item of the first monthly review."],
            [f"15:40 {EN} 16:00", "Closing round", "How each of us is leaving, set against how we walked in."],
        ],
        col_widths_in=AGENDA_COLS,
    )

    section(doc, "What I need from you beforehand")
    bullet(
        doc,
        f"**Your one-to-one with Joshua.** Before the summit. Bring your reaction to "
        f"this document {EN} what you would change about your own seat, what you think "
        f"sits on the wrong person, and anything you want raised in the room that is "
        f"not on this agenda.",
    )
    bullet(
        doc,
        "**The Six Types of Working Genius assessment.** Online, about ten minutes, at "
        "least a week before we go. Results go to Joshua so the team map is built "
        "before Day 2 rather than during it. He will send the link.",
    )
    bullet(
        doc,
        "**Read your job description.** You each have one. Come having read it, "
        "because Day 2 asks you to restate it in your own words in front of the others.",
    )

    section(doc, "Practical")
    bullet(doc, f"Off-site. Not the boardroom {EN} the location itself is part of the point.")
    bullet(doc, "Both days run 08:00 to 16:00. Coffee from 07:45. Lunch is catered on site both days so we do not scatter.")
    bullet(doc, "Dinner and something to do together on the evening of Day 1. Plan to stay.")
    bullet(doc, "Dates and venue to follow.")

    doc.add_paragraph()
    body(
        doc,
        f"Two days is a lot of time out of the field and I am not taking it lightly. "
        f"The reason it is two and not one is the handoff {EM} I cannot go build Alberta "
        f"while the day-to-day still runs through me, and handing it over properly takes "
        f"longer than a morning. Come ready to take something.",
    )
    body(doc, "Trent", justify=False)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    print(f"Wrote: {OUT_PATH}")


if __name__ == "__main__":
    build()
