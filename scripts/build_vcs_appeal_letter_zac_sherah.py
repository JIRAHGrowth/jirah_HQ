"""
Build the Vernon Christian School year-end appeal letter in the voice of
Zac and Sherah (kindergarten parents; Zac is a 2014 VCS graduate).

Source material:
  - Fireflies transcript of Joshua's interview with Zac and Sherah
    (Downloads/Nov-04-04-25-PM-c8ab4e7f-7c9f.docx)
  - VCS_Meeting_Minutes_September_17_2026.docx (campaign state, January
    gym milestone, classrooms cut two years ago and now back in)
  - Christmas Appeal 2024 - Draft 1.docx (stewardship proof points)
  - 2025 Appeal Copy - Oct 25.docx (founders' letter; read, not reused,
    because its story belongs to Jake and Mary, not this family)

Output (one .docx, three parts):
  1. Internal cover note: flagged facts, confirm-before-send items,
     three alternative opening lines. Delete before merge.
  2. The letter.
  3. Nothing else. No letterhead; the school adds its own.

Output path:
  [Vernon Christian]/07 - Deliverables/Drafts/
      VCS Year-End Appeal - Zac and Sherah - Draft 3.docx
"""

from pathlib import Path
import os
import re
import sys

from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from jirah_docx import (  # type: ignore
    FONT, new_genesis_doc, make_table, add_runs,
)
from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment

OUT_PATH = (
    ACTIVE_CLIENTS
    / "Vernon Christian"
    / "07 - Deliverables"
    / "Drafts"
    / "VCS Year-End Appeal - Zac and Sherah - Draft 3.docx"
)
assert_no_legacy_segment(OUT_PATH)

LETTER_PT = 11
NOTE_BG = "FFF2CC"


# ---------------------------------------------------------------- letter --
# One string per paragraph. Kept as data so the audit below can count words,
# pronouns and banned phrases against the exact text that ships.

SALUTATION = "Dear <<First Name>>,"

LETTER = [
    "A few weeks ago I was outside the elementary school waiting for my "
    "daughter Joelle when two girls walked past singing a worship song. "
    "Grade five, maybe six. Nobody looked up except me. Two kids heading to "
    "the parking lot, singing about Jesus like it was the most ordinary "
    "thing in the world.",

    "I stood there with my keys in my hand and had to blink a few times.",

    "I grew up in public school in Kamloops and never once heard anyone sing "
    "a worship song in a hallway. My husband Zac grew up here. He came to "
    "Vernon Christian School in grade five and graduated in 2014 with 32 "
    "classmates, and for years he has tried to describe this place to me. "
    "Teachers who knew every student by name. Friends who shared his faith. "
    "A coach who dreamed out loud about a gym big enough to host "
    "provincials.",

    "I believed him. But I did not understand until September, when Joelle "
    "walked through the front door on her first day of kindergarten and "
    "was greeted by name.",

    "Now we both know what he meant. And we believe the school has become "
    "even more than what Zac experienced all those years ago.",

    "That is because of you.",

    "You built this before you ever knew my kids' names. Many of you sent your own children here, or still do. You gave "
    "before the land to the north came up for sale, and the school paid "
    "cash. You paid off the old buildings before a shovel went in the ground "
    "for the gym and classrooms. When Joelle comes home talking about chapel "
    "and Bible stories, that is your gift at our dinner table.",

    "Thank you. We do not say that lightly.",

    "On our school tour last spring, Zac kept stopping. The library he remembered is a classroom now. So is the "
    "computer lab. At the Secondary Campus, half the library is a classroom "
    "too. He said the school is bursting at the seams, and he was smiling. "
    "Every one of those rooms is full of kids who get to be here.",

    "And now the gym is almost finished. The one his coach dreamed about. "
    "PE classes move in this January, and when Zac talks about it he sounds "
    "about sixteen again. A lot of people trusted God when it looked "
    "unlikely, and you were likely among them. This moment belongs to you as "
    "much as anyone.",

    "Here is what we want you to hear from parents who just arrived. "
    "The campaign reached its goal, and we are celebrating with you. But two "
    "years ago the new classrooms were cut from the plan. Because you kept "
    "giving, they are back in, and the first two are being built right now.",

    "About $300,000 finishes the remaining three. Until then, those doors "
    "stay closed.",

    "Zac works in construction, and this is how he puts it. A classroom that "
    "costs a couple hundred thousand dollars to finish today could cost "
    "double in five years. And finishing a room while the crews are here is "
    "far easier than bringing them back with children in the hallways.",

    "Every dollar given now goes further than it ever will again.",

    "So he and I, and the families still to come, are asking you to give "
    "again. A one-time or monthly gift, whatever fits your family, before "
    "December 31. We have given too, and will keep giving as Joelle and our "
    "son Zeke grow up here, carrying on what you have faithfully stewarded.",

    "Here is what your gift does. It makes way for new students, so no "
    "family is turned away. That could have been us, "
    "and neither of us can think about it for long.",

    "Your gift opens a door for a family like ours. It gives the elementary "
    "kids gym time Zac, and your kids, never had. It finishes the building "
    "while the hammers are still swinging.",

    "We are all asked to tithe and give, and we rarely see where it lands. This time you can. You can stand in that gym. You can "
    "put your hand on a classroom door that is open because of you.",
]

CLOSE = "With gratitude,"
SIGNATURE = [
    "Zac and Sherah",
    "Parents of Joelle (kindergarten) and Zeke",
    "Zac is a Vernon Christian School graduate, class of 2014",
]
PS = (
    "P.S. Your one-time or monthly gift before December 31 finishes the last "
    "three classrooms while the crews are still on site. They will never "
    "cost less to finish than they do today."
)


# ------------------------------------------------------------ cover note --

FLAGGED_FACTS = [
    # (fact as used, source, status)
    ("Two grade five or six girls singing a worship song at pickup",
     "Transcript 24:05, Sherah", "Confirmed (Sherah's own account)"),
    ("Sherah grew up in public school in Kamloops and tried to be a light there",
     "Transcript 05:21, 23:11, 36:39", "Confirmed"),
    ("Zac told Sherah about teachers who knew every student, friends who shared his faith, "
     "and the coach's gym dream",
     "Transcript 07:24, 22:06, 16:32", "Confirmed in substance. The 'for years he has been trying to describe this place to her' framing is the family's to approve"),
    ("'He sounds about sixteen again'; 'Zac kept stopping' on the tour; 'had to blink a few times'",
     "Characterization, not transcript", "FAMILY TO APPROVE. Written to carry feeling; cut any line that does not ring true to them"),
    ("Zac works in construction",
     "Transcript 32:35; Sept 17, 2026 minutes (Hartwood Homes)", "Confirmed"),
    ("Joelle in kindergarten since September; Zeke hopes to follow",
     "Transcript 09:51, 24:47; brief section 2", "Confirmed"),
    ("Joelle greeted by name at the front door; talks about chapel and Bible stories",
     "Transcript 10:45", "Confirmed"),
    ("Zac at VCS from grade five, graduated 2014, 32 in his grad class",
     "Transcript 03:29, 07:24", "Confirmed (Zac's own account)"),
    ("Tour last spring: elementary library and computer lab now classrooms; "
     "half the high school library now a classroom; 'bursting at the seams'",
     "Transcript 14:37 to 15:50", "Confirmed (Zac's own account)"),
    ("Gym big enough to host provincials was his volleyball coach's pipe dream; "
     "Zac helped coach after graduating",
     "Transcript 16:32", "Confirmed. Coach's name (Chris Bannock) deliberately left out: spelling unverified"),
    ("PE classes move into the new gym in January",
     "Sept 17, 2026 minutes, section 2; brief section 4", "Confirmed as plan. Steve to reconfirm occupancy date before mailing"),
    ("Campaign reached its goal",
     "Sept 17, 2026 minutes, section 1", "Confirmed"),
    ("Classrooms cut from the plan two years ago, now back in, first ones being built",
     "Sept 17, 2026 minutes, section 1; Oct 8 recap", "Confirmed by committee record"),
    ("About $300,000 finishes the remaining three classrooms; the first two are being built now",
     "Joshua's Nov 5 edit (replaces the $500,000 figure in the brief)", "CONFIRM with Steve that $300,000 and the two-plus-three split are current"),
    ("Land to the north bought with cash; mortgages on old buildings paid off",
     "Christmas Appeal 2024 draft; brief section 4", "Confirmed"),
    ("A classroom costing a couple hundred thousand today could cost double in five years; "
     "easier to finish now than with kids in the hallways",
     "Transcript 32:35", "Confirmed (Zac's own words, speaking as a builder)"),
    ("'Our family is giving too'",
     "Sept 17, 2026 minutes, task 9: $500 new-family gift unconfirmed", "CONFIRM. Steve was to check with the business office before the ask conversation. If they have not given, this sentence and the P.S. framing change"),
    ("December 31 deadline",
     "Standard year-end receipting; not stated in brief or files", "CONFIRM the date the school wants on the letter"),
    ("'We are asked to tithe and to give, and most of the time we never see where the money lands'",
     "Transcript 29:14, Sherah", "Confirmed (near-verbatim)"),
]

OMITTED = [
    "Founders' story (kitchen table, two rooms, thirty-five students, over 500 today). "
    "It is Jake and Mary's story from the Oct 23, 2025 call, not this family's. Left out.",
    "Total campaign goal of $6,000,000 and the $12,000,000 project total. Joshua stated "
    "both on the call (25:02). Not needed in a two-page letter; available if Steve wants "
    "the big number in.",
    "'Over fifty years' of school history. Joshua said on the call the elementary building "
    "dates to 1976 or 1977, so the school turns fifty next year, not already. Not used.",
    "Hartwood Homes and the staff-room gift. In the minutes, not in the transcript. "
    "The family did not raise it, so the letter does not.",
    "Coach's name. Transcribed as Chris Bannock; spelling unverified, so 'his coach' is used.",
]

OPEN_ITEMS = [
    "Draft 3 (Nov 5) trims Joshua's edited copy by 15 percent. His edits set the voice "
    "(Sherah narrating in first person, 'my husband Zac', signed by both), the $300,000 figure, "
    "the two-built-three-remaining split, 'Secondary Campus', and dropped the five-or-six families "
    "line and the Zeke closing paragraph. All of that is kept. Only words were cut.",
    "Spelling of Zac (brief) versus Zach (minutes and transcript). Letter follows the brief. "
    "Confirm with the family.",
    "Surname. Not in any file. Signature block carries first names only; add the surname if "
    "the school wants it.",
    "Year. The brief header says 2025 Year-End Appeal. Committee records, the gala date and "
    "the January gym milestone all point to the 2026 appeal. The letter body carries no year, "
    "so it is safe either way. Worth a quick check before the file is renamed.",
    "Merge field. Salutation uses <<First Name>>, matching the 2023 letters' <<name>> convention. "
    "Swap for the school's merge tag.",
    "Transcript cuts off at 39:49 mid-sentence from Zac. If there was a closing thought after "
    "that point, it is not in the file.",
]

ALT_OPENINGS = [
    ("Zac's tour",
     "Last spring Zac walked back into the elementary school for the first time in years, and I "
     "watched him stop in the doorway of what used to be the library. It is a classroom now. He did "
     "not say anything for a moment, and then he smiled."),
    ("The front door",
     "On Joelle's first morning of kindergarten, someone at the front door greeted her by name. She "
     "is five. I had to turn around and walk back to the car before she saw my face."),
    ("The library",
     "The library Zac remembers from grade five is a classroom now. So is the computer lab. He "
     "told me that on the drive home from our tour, and he was smiling when he said it."),
]


# ------------------------------------------------------------- helpers ----

def shade(paragraph, hex_fill):
    p_pr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    p_pr.append(shd)


def para(doc, text="", *, size=LETTER_PT, bold=False, italic=False,
         after=8, before=0, align=None, color=None, keep_next=False):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.line_spacing = 1.08
    if keep_next:
        p.paragraph_format.keep_with_next = True
    if text:
        add_runs(p, text, size=size)
        for r in p.runs:
            r.font.name = FONT
            r.bold = r.bold or bold
            r.italic = italic
            if color is not None:
                r.font.color.rgb = color
    return p


def heading(doc, text, size=13):
    return para(doc, text, size=size, bold=True, before=12, after=4, keep_next=True)


def page_break(doc):
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


# --------------------------------------------------------------- audit ----

def audit():
    text = " ".join([SALUTATION] + LETTER + [CLOSE] + SIGNATURE + [PS])
    body_only = " ".join(LETTER + [PS])
    words = re.findall(r"[A-Za-z0-9$',.-]+", body_only)
    wc = len([w for w in words if re.search(r"[A-Za-z0-9]", w)])

    you = len(re.findall(r"\b(you|your|yours)\b", body_only, re.I))
    we = len(re.findall(r"\b(we|our|ours|us|I|my|me)\b", body_only))
    school = len(re.findall(r"\bthe school\b", body_only, re.I))

    banned = [
        "incredible", "exciting", "!", "stakeholder", "capacity", "strategic",
        "initiative", "phase", "consider", "prayerfully", "Dear friends",
        "humble beginnings",
    ]
    hits = [b for b in banned if b.lower() in text.lower()]
    questions = body_only.count("?")

    # Flesch-Kincaid grade, rough syllable heuristic.
    sentences = max(1, len(re.findall(r"[.!?](\s|$)", body_only)))
    def syl(w):
        w = w.lower()
        w = re.sub(r"[^a-z]", "", w)
        if not w:
            return 0
        groups = re.findall(r"[aeiouy]+", w)
        n = len(groups)
        if w.endswith("e") and not w.endswith("le") and n > 1:
            n -= 1
        return max(1, n)
    alpha = [w for w in words if re.search(r"[a-z]", w, re.I)]
    syllables = sum(syl(w) for w in alpha)
    fk = 0.39 * (len(alpha) / sentences) + 11.8 * (syllables / len(alpha)) - 15.59

    return {
        "words": wc, "you": you, "we": we, "the_school": school,
        "banned_hits": hits, "questions": questions,
        "fk_grade": round(fk, 1), "avg_sentence_words": round(len(alpha) / sentences, 1),
    }


# --------------------------------------------------------------- build ----

def build():
    stats = audit()

    doc = new_genesis_doc(footer=False)
    sec = doc.sections[0]
    sec.top_margin = sec.bottom_margin = Pt(72)
    sec.left_margin = sec.right_margin = Pt(72)

    # ---- Part 1: internal cover note ------------------------------------
    p = para(doc, "INTERNAL COVER NOTE. DELETE THIS PAGE BEFORE MERGE.",
             size=11, bold=True, after=2)
    shade(p, NOTE_BG)
    p = para(doc, "Vernon Christian School year-end appeal, Zac and Sherah voice, "
                  "Draft 1. Prepared by JIRAH Growth Partners for Joshua's review "
                  "and then the family's sign-off. Nothing goes out until Zac and "
                  "Sherah have read it and said it sounds like them.",
             size=10, after=8)
    shade(p, NOTE_BG)

    heading(doc, "Letter audit", size=11)
    for line in [
        f"Word count (body plus P.S.): {stats['words']}. Brief asks for 600 to 850.",
        f"'You / your': {stats['you']}. 'We / our / us': {stats['we']}. "
        f"'The school': {stats['the_school']}. Brief's 2:1 rule relaxed per Joshua's "
        f"Nov 5 direction to write in 'we'.",
        f"Reading level (Flesch-Kincaid, approximate): grade {stats['fk_grade']}. "
        f"Average sentence {stats['avg_sentence_words']} words.",
        f"Banned words or marks found: {', '.join(stats['banned_hits']) or 'none'}.",
        f"Questions in the letter: {stats['questions']} (brief allows one).",
    ]:
        para(doc, line, size=10, after=3)

    heading(doc, "Confirm before send", size=11)
    for item in [f for f in FLAGGED_FACTS if f[2].startswith("CONFIRM")]:
        para(doc, f"**{item[0]}.** {item[2]}. Source: {item[1]}.", size=10, after=4)

    heading(doc, "Open items", size=11)
    for item in OPEN_ITEMS:
        para(doc, item, size=10, after=4)

    heading(doc, "Every fact used, with its source", size=11)
    make_table(
        doc,
        ["Fact as used", "Source", "Status"],
        [list(f) for f in FLAGGED_FACTS],
        col_widths_in=[2.6, 1.9, 2.4],
    )

    heading(doc, "Deliberately left out", size=11)
    for item in OMITTED:
        para(doc, item, size=10, after=4)

    heading(doc, "Three alternative opening lines", size=11)
    para(doc, "The draft opens on the two girls singing. Any of these swaps in "
              "for the first paragraph without changing the rest.", size=10, after=4)
    for label, line in ALT_OPENINGS:
        para(doc, f"**{label}.** {line}", size=10, after=4)

    page_break(doc)

    # ---- Part 2: the letter ---------------------------------------------
    para(doc, SALUTATION, after=10)
    for block in LETTER:
        para(doc, block, after=9)
    para(doc, CLOSE, before=4, after=22)
    for i, line in enumerate(SIGNATURE):
        para(doc, line, after=0 if i < len(SIGNATURE) - 1 else 14,
             bold=(i == 0), size=LETTER_PT if i == 0 else 10,
             color=None if i == 0 else RGBColor(0x59, 0x59, 0x59))
    para(doc, PS, after=0)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_PATH))
    print("Wrote:", OUT_PATH)
    print("Audit:", stats)
    return stats


if __name__ == "__main__":
    build()
    if os.name == "nt" and "--no-open" not in sys.argv:
        try:
            os.startfile(str(OUT_PATH))
        except OSError:
            pass
