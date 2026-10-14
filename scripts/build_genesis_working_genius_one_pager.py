"""
Build the one-page Six Types of Working Genius explainer for the Genesis
leadership team.

Context: Working Genius is the 08:00 opening session of Day 2 at the Genesis
Leadership Summit (see build_genesis_leadership_summit.py). Every attendee
completes the assessment online at least a week out and results go to Joshua
so the team map is on the wall before Day 2 starts. This page is the pre-read
that travels with the assessment link - it explains the model so the ten
minutes online land, and so the two-minute "individual read" on the day has
something to work from.

Editorial rules:
  1. One page. Verified by opening the .docx in Word and checking the page
     count after build - do not add a section without re-checking.
  2. Facilitator voice (Joshua), plain and third-person. Trent's own voice is
     reserved for the team brief; this is a reference sheet.
  3. Genesis examples for every genius, so the model reads as theirs and not
     as a book summary.
  4. Nothing here pre-empts the session's actual output (the team map, the
     gaps). The page explains the model and names the three uses; it does not
     guess at where this team is stacked.

Canonical Genesis Word format via scripts/jirah_docx.py.
"""

import os
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    EM, EN, LDQ, RDQ, MUTED, FONT,
    new_genesis_doc, title, subtitle, section,
    body, bullet, make_table,
)

APOS = "’"

OUT_PATH = (
    ACTIVE_CLIENTS
    / "Genesis Systems"
    / "07 - Deliverables"
    / "Drafts"
    / "Genesis-Working-Genius-One-Pager-v1.docx"
)
assert_no_legacy_segment(OUT_PATH)

TABLE_COLS = [1.20, 1.00, 2.25, 2.35]


def meta(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(text)
    r.font.name = FONT
    r.font.size = Pt(9.5)
    r.font.color.rgb = MUTED


def tight(p, before=0, after=4):
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    return p


def build():
    doc = new_genesis_doc(footer=False)

    # One-page fit: pull the margins in from the letter default.
    sec = doc.sections[0]
    sec.top_margin = Inches(0.7)
    sec.bottom_margin = Inches(0.6)
    sec.left_margin = Inches(0.85)
    sec.right_margin = Inches(0.85)

    # Compress the python-docx default Normal (8pt after, 1.08 line) so the
    # page reads as a reference sheet rather than a letter.
    normal = doc.styles["Normal"]
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.line_spacing = 1.0
    normal.font.size = Pt(10)
    lb = doc.styles["List Bullet"]
    lb.paragraph_format.space_after = Pt(2)
    lb.paragraph_format.line_spacing = 1.0

    title(doc, "THE SIX TYPES OF WORKING GENIUS")
    subtitle(doc, f"A one-page pre-read for the leadership summit {EN} Day 2, 08:00")
    meta(doc, "Genesis Building Controls Ltd.  |  For Trent, Derrick, Lance, Trevor and Tanya  |  September 2026")

    tight(body(
        doc,
        f"The Six Types of Working Genius is Patrick Lencioni{APOS}s model of how people "
        f"contribute to work. The claim is simple: every piece of work {EM} a bid, a service "
        f"call, a new region, a new meeting rhythm {EM} moves through three phases, and "
        f"there are six distinct kinds of contribution, two per phase, that carry it "
        f"through. Each of us is naturally gifted at two of the six, capable at two, and "
        f"drained by two. The assessment takes about ten minutes and tells you which are which.",
    ))

    make_table(
        doc,
        ["Phase", "Genius", "What it is", "What it sounds like at Genesis"],
        [
            [
                "Ideation\nWhat should we do?",
                "Wonder",
                "Pondering possibility. Asking whether there is a better way, or whether the thing is worth doing at all.",
                f"{LDQ}Why are we still running service dispatch the way we did at four people?{RDQ}",
            ],
            [
                "",
                "Invention",
                "Creating original ideas and solutions in answer to the question Wonder raised.",
                "Sketching a new control sequence, or a new way to structure a bid, on the whiteboard before anyone asked.",
            ],
            [
                "Activation\nIs it right, and will people move?",
                "Discernment",
                "Judgement and instinct. Evaluating an idea or a situation and knowing whether it will work, without needing the spreadsheet.",
                f"Reading a bid package and saying {LDQ}this one is going to hurt us{RDQ} {EN} and being right.",
            ],
            [
                "",
                "Galvanizing",
                "Rallying people. Getting others to care about the idea and act on it.",
                "Getting a crew to genuinely adopt a new process rather than just comply with it.",
            ],
            [
                "Implementation\nGet it done.",
                "Enablement",
                "Responding to the needs of others. Offering help in the way it is actually needed, without being asked twice.",
                f"The person who hears a problem and says {LDQ}what do you need from me?{RDQ} and then does it.",
            ],
            [
                "",
                "Tenacity",
                "Pushing to the finish. Insisting on standards and results until the thing is actually closed.",
                "Chasing the punch list, the last deficiency, and the final invoice until the job is truly done.",
            ],
        ],
        col_widths_in=TABLE_COLS,
    )
    for row in doc.tables[0].rows:
        for cell in row.cells:
            for para in cell.paragraphs:
                para.paragraph_format.space_after = Pt(0)
                para.paragraph_format.line_spacing = 1.0
                for run in para.runs:
                    run.font.size = Pt(9.5)

    section(doc, "Genius, competency, frustration")
    tight(body(
        doc,
        f"Your results place each of the six in one of three bands. Your two **Working "
        f"Geniuses** are what you are naturally good at and what gives you energy {EM} you "
        f"would do these on a Saturday. Your two **Working Competencies** are things you can "
        f"do well enough, for a while, without much cost either way. Your two **Working "
        f"Frustrations** are the areas that drain you even when you are capable of them. "
        f"The point worth holding onto: **a frustration is not a character flaw, and it is "
        f"not fixed by trying harder.** A leader who spends most of the week in their "
        f"frustrations will burn out, however good they are.",
    ), before=0, after=2)

    section(doc, "Why we are spending ninety minutes on it")
    tight(body(
        doc,
        "Once the five results are on one map, the team can see where it is stacked and "
        "where it is thin. That map has three practical uses, and the session ends with a "
        "decision on each:",
        justify=False,
    ), after=2)
    bullet(doc, f"**How we design meetings.** Most meetings fail because they skip a phase {EN} they jump from idea to execution with no Discernment, or they debate endlessly with no Tenacity. Knowing which phase a discussion is in tells you who should be talking.")
    bullet(doc, "**How we delegate.** As work moves from Trent to the four seats, it should land with the genius that fits it, not just with whoever has capacity. Where a seat requires a genius nobody on the team has, that is a structural gap to cover deliberately, not a personal failing.")
    bullet(doc, f"**How we read friction.** A lot of tension between two capable people is two geniuses talking past each other: Wonder asking {LDQ}but should we?{RDQ} while Tenacity is asking {LDQ}why isn{APOS}t it done?{RDQ} Naming that turns an argument into a division of labour.")

    section(doc, "Before the summit")
    bullet(doc, "Complete the assessment online at least one week before we go. About ten minutes. Joshua sends the link and the results come to him so the team map is built before Day 2, not during it.")
    bullet(doc, "Come with one real Genesis example of each of your two geniuses and each of your two frustrations. You will have two minutes on the day to share them.")

    # Body / bullet runs come out of jirah_docx at 10.5pt; this sheet runs at 10.
    for para in doc.paragraphs:
        for run in para.runs:
            if run.font.size == Pt(10.5):
                run.font.size = Pt(10)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    print(f"Saved: {OUT_PATH}")
    return OUT_PATH


if __name__ == "__main__":
    out = build()
    if "--no-open" not in sys.argv:
        os.startfile(str(out))
