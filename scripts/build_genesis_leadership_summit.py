"""
Build the Genesis Leadership Summit run sheet (v2).

v1 (Genesis-Leadership-Summit-Draft.docx, 25 Aug 2026) was a shape document:
four jobs of the retreat, placeholder pacing, and a set of open questions.

v2 puts real clocks on it. Both days run 08:00-16:00 because this team starts
early. Every block carries facilitation instruction - how it runs, the beats
inside it, what it has to produce, and what to watch for - so the run sheet can
be handed to a co-facilitator and still work.

Names, accountability sentences and primary measures are lifted verbatim from
2026-08-19-Genesis-Org-Architecture-CLIENT-v1.html so the commissioning script
and the architecture document cannot drift apart.

Canonical Genesis Word format via scripts/jirah_docx.py - plain Word, no gold,
no Garamond, no coloured callout boxes.
"""

import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    EM, EN, LDQ, RDQ, MUTED, FONT,
    new_genesis_doc, title, subtitle, section, subsection,
    body, bullet, make_table,
)

APOS = "’"

OUT_PATH = (
    ACTIVE_CLIENTS
    / "Genesis Systems"
    / "07 - Deliverables"
    / "Drafts"
    / "Genesis-Leadership-Summit-v2.docx"
)
assert_no_legacy_segment(OUT_PATH)

RUNSHEET_COLS = [0.95, 2.05, 0.75, 2.95]


# ---------------- local helpers ----------------

def callout(doc, heading, paragraphs):
    """Single-column bordered note box - header cell plus one row per paragraph."""
    make_table(doc, [heading], [[p] for p in paragraphs], col_widths_in=[6.7])
    doc.add_paragraph()


def label(doc, text):
    """Small muted run used for run-sheet captions and block sub-labels."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(text)
    r.italic = True
    r.font.name = FONT
    r.font.size = Pt(9.5)
    r.font.color.rgb = MUTED
    return p


def block(doc, heading, lead_line, paras=(), beats=(), watch=None, produces=None):
    subsection(doc, heading)
    label(doc, lead_line)
    for t in paras:
        body(doc, t)
    for b in beats:
        bullet(doc, b)
    if watch:
        body(doc, "**What to watch for.** " + watch)
    if produces:
        body(doc, "**Produces.** " + produces)


def build():
    doc = new_genesis_doc()

    # ---------------- cover ----------------
    title(doc, "GENESIS LEADERSHIP SUMMIT")
    subtitle(doc, "A two-day commissioning retreat for the new leadership team")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Prepared for Trent  |  JIRAH Growth Partners  |  "
                  "Version 2 " + EN + " run sheet  |  8 September 2026")
    r.font.name = FONT
    r.font.size = Pt(10)
    r.font.color.rgb = MUTED
    doc.add_paragraph()

    callout(doc, "How to read this document", [
        "Version 1 set the shape of the retreat. This version puts clocks on it. Both "
        "days run **08:00 to 16:00** " + EM + " this team starts early, and the day is built to "
        "end while people still have something left.",
        "Every block below carries facilitation instruction: how it runs, the beats "
        "inside it, what it has to produce, and where it tends to go wrong. That is "
        "deliberate " + EM + " the run sheet should work in the hands of whoever is holding it, "
        "not only the person who wrote it.",
        "Timings are now real rather than illustrative, but they are not yet final. The "
        "open items on the last page change the design and are needed before the run "
        "sheet locks.",
    ])

    section(doc, "A note on what we call this")
    body(doc,
         "Trent has described this as an AGM. What we are designing is a leadership "
         "summit " + EM + " a commissioning retreat " + EM + " and the distinction matters more than it "
         "appears. An AGM is a governance meeting: minutes, statements, resolutions. "
         "People arrive expecting to sit and receive. This gathering needs the opposite "
         "posture. The leaders in the room are there to build something, commit to "
         "something, and leave carrying weight they did not carry before.")
    body(doc,
         "Our recommendation stands: name it the **Genesis Leadership Summit**. It keeps "
         "the identity of the project and sets the right expectation from the moment the "
         "invitation goes out.")

    section(doc, "What the two days have to accomplish")
    body(doc,
         "Four distinct jobs. They are sequenced rather than blended, because each one "
         "needs a different energy in the room.")
    bullet(doc, "**Legitimize.** Trent publicly names the leaders and tells the story of "
                "why the structure is changing. This is ceremony and it deserves to feel "
                "like ceremony. Two unspoken questions sit in the room when a company "
                "moves from flat to tiered " + EM + " " + LDQ + "are we becoming corporate?" + RDQ + " and "
                + LDQ + "why them and not me?" + RDQ + " Trent" + APOS + "s narrative has to answer both.")
    bullet(doc, "**Clarify.** Each leader leaves knowing their mandate: what they own, "
                "what they decide alone, what they consult on, and what still goes to "
                "Trent.")
    bullet(doc, "**Transfer.** The explicit handoff " + EM + " what Trent is putting down so he "
                "can pursue Alberta and net-new business, who picks each piece up, and by "
                "when. Without names and dates attached, the retreat was a good "
                "conversation and nothing changed on Monday.")
    bullet(doc, "**Build the team that has never existed.** These people know each other. "
                "This team " + EM + " this configuration, with these titles and these mandates " + EM
                + " has never existed before. The bonding work is not icebreakers; this "
                "group would rightly roll their eyes. It is shared meals, two well-chosen "
                "exercises, and honest conversation about how they intend to operate "
                "together.")

    section(doc, "Who is in the room")
    make_table(
        doc,
        ["Person", "Seat", "Role at the summit"],
        [
            ["Trent", "Owner / General Manager",
             "Leads the narrative, the commissioning, the twelve-to-twenty-four-month "
             "picture, the money session and the handoff. Carries most of Day 1 morning."],
            ["Derrick", "Regional Manager " + EN + " Metro Vancouver",
             "Commissioned. Nathan reports to him."],
            ["Lance", "Regional Manager " + EN + " Okanagan, and Technical Lead",
             "Commissioned."],
            ["Trevor", "Lead Estimator, all regions", "Commissioned."],
            ["Tanya", "Office Manager, all regions",
             "Commissioned. Co-presents the mechanics in the Day 2 money session."],
            ["Nathan", "Service & Warranty Coordinator",
             "Attends as a participant. Not one of the four commissioned seats " + EM + " his "
             "role is introduced in the Day 1 seat walk-through."],
            ["Joshua Marshall", "JIRAH Growth Partners",
             "Facilitates. Owns both exercises, the working genius session, the role "
             "charters, the operating rhythm block and both MetaCards rounds."],
        ],
        col_widths_in=[1.0, 2.2, 3.5],
    )
    doc.add_paragraph()
    callout(doc, "One thing to get right on the day", [
        "Four seats are commissioned; Nathan is in the room and is not one of them. That "
        "is correct " + EM + " the commissioning is for the seats reporting directly to Trent " + EM
        + " but it will be read as standing unless it is framed. Trent names it before he "
        "starts: there are four seats on the leadership team, and there is one new seat "
        "everyone is going to hear about this morning. Nathan" + APOS + "s role then gets its own "
        "fifteen minutes at 11:10.",
    ])

    # ---------------- DAY ONE ----------------
    doc.add_page_break()
    section(doc, "Day one " + EN + " identity and structure")
    body(doc,
         "The " + LDQ + "why" + RDQ + " and the " + LDQ + "who." + RDQ + " Day one establishes that this team "
         "exists, why it exists, and what each person has been asked to carry. Coffee on "
         "at 07:45 for an 08:00 start.")

    make_table(
        doc,
        ["Time", "Session", "Lead", "What it has to produce"],
        [
            ["08:00 " + EN + " 08:30", "Opening: MetaCards", "Joshua",
             "Every voice in the room inside ten minutes, and an honest read on what "
             "people are carrying in."],
            ["08:30 " + EN + " 08:50", "The map", "Joshua + Trent",
             "Shared understanding of the two days, the three intended outcomes, and the "
             "rules of the room."],
            ["08:50 " + EN + " 09:35", "Where Genesis came from", "Trent",
             "The narrative. Why flat worked, why it stopped, what changes, and how "
             "Trent" + APOS + "s own role changes."],
            ["09:35 " + EN + " 10:20", "The commissioning", "Trent",
             "Four leaders named out loud, mandate and measure stated, signed job "
             "description handed over. The highest-leverage block of the two days."],
            ["10:20 " + EN + " 10:35", "Break", "", ""],
            ["10:35 " + EN + " 11:10", "The next twelve to twenty-four months", "Trent",
             "The $10M destination said out loud, Alberta made concrete, and ten minutes "
             "of real questions."],
            ["11:10 " + EN + " 12:15", "Walking the seats", "Joshua, all",
             "The structure read together. Nathan" + APOS + "s seat introduced. Awkward cases "
             "surfaced onto a parked list rather than into month two."],
            ["12:15 " + EN + " 13:00", "Lunch", "",
             "Catered on site. The group does not scatter."],
            ["13:00 " + EN + " 14:15", "The puzzle", "Joshua",
             "The first genuinely honest conversation of the two days, and shared "
             "language for how this group behaves under a problem it has not seen."],
            ["14:15 " + EN + " 14:30", "Break", "", ""],
            ["14:30 " + EN + " 15:30", "First team", "Joshua",
             "The identity shift named, then made real through an hour of uninterrupted "
             "personal history."],
            ["15:30 " + EN + " 16:00", "Trent" + APOS + "s open questions", "Trent + Joshua",
             "Trent" + APOS + "s own list worked: settled now, routed to a Day 2 block, or parked "
             "with an owner and a date."],
            ["Evening", "Dinner and shared activity", "",
             "The camaraderie block. No agenda, no flip charts, no prompts."],
        ],
        col_widths_in=RUNSHEET_COLS,
    )
    doc.add_paragraph()

    section(doc, "Day one " + EN + " block by block")

    block(doc, "08:00 " + EN + " 08:30   Opening: MetaCards",
          "Joshua leads. Thirty minutes.",
          paras=[
              "The purpose is to get every voice in the room in the first ten minutes and "
              "surface what people are actually walking in with " + EM + " before Trent frames "
              "anything and before anyone settles into an audience posture.",
          ],
          beats=[
              "Cards are spread face-up on a side table before anyone arrives. No table "
              "plan, no mention on the invitation.",
              "The prompt is narrow and deliberate: **how are you walking into these two "
              "days?** Not how you feel about the company. How you are walking in.",
              "Two minutes to choose. Then round the table, sixty to ninety seconds each: "
              "the card, and one sentence about why.",
              "Joshua goes first and goes deep enough to set the floor. **Trent goes near "
              "the end, not first** " + EM + " if the owner opens, everyone calibrates to him.",
              "No cross-talk, no reassurance, no fixing. This is a listening round.",
              "Cards stay face-up in front of each person for both days.",
          ],
          watch="The person who picks a safe card and gives a one-word answer. Note it, do "
                "not push. It usually resolves by the puzzle exercise after lunch.",
          produces="A read on the room that determines how hard to push on Day 2, and the "
                   "first half of the closing artifact.")

    block(doc, "08:30 " + EN + " 08:50   The map",
          "Joshua leads, Trent adds two minutes. Twenty minutes.",
          beats=[
              "Joshua walks the two days from a single printed page, one line per block. "
              "Everyone gets a copy to keep.",
              "Name the four jobs of the retreat out loud " + EM + " legitimize, clarify, "
              "transfer, and build a team that has not existed before.",
              "State the three things we intend to leave with: **every seat" + APOS + "s mandate "
              "written in that person" + APOS + "s own words; a transfer schedule with names and "
              "dates against every item currently running through Trent; and an operating "
              "rhythm with the first meeting already in the calendar.**",
              "Trent adds one to two minutes on why he called this and what he personally "
              "wants out of it.",
              "Name the rules: phones down, one conversation at a time, disagreement in "
              "the room rather than in the parking lot, and nothing said here about a "
              "person gets repeated outside without their say-so.",
          ])

    block(doc, "08:50 " + EN + " 09:35   Where Genesis came from, and why the structure is changing",
          "Trent leads. Forty-five minutes. Standing, not a deck.",
          paras=[
              "Four beats, roughly ten minutes each. This is the frame everything else "
              "hangs on, and it is Trent telling a story rather than presenting a case.",
          ],
          beats=[
              "**Where this came from.** 2017, what the firm was, what it took, the jobs "
              "that nearly broke it. Genesis is nine years old " + EM + " the honest timeline is "
              "more impressive than a rounded-up one.",
              "**Why flat worked, and why it stopped.** Be specific and name the moment. A "
              "decision that waited three weeks for Trent. A job that went sideways "
              "because nobody owned it. Generalities here cost the whole session.",
              "**What is changing and what is not.** Answer the " + LDQ + "are we becoming "
              "corporate?" + RDQ + " question directly, here, before anyone has to ask it. "
              "Structure is not bureaucracy " + EM + " it is knowing who decides.",
              "**How Trent" + APOS + "s own role changes.** Firm direction, commercial policy, "
              "pricing, capital, brand, and net-new business development including "
              "Alberta. Say plainly that he is stepping out of day-to-day regional "
              "decisions, and that this is a promotion for the room rather than a retreat "
              "by him.",
          ],
          watch="The pull is to spend forty minutes on history and five on the future. "
                "Joshua signals at the twenty-minute mark if the weighting is drifting.")

    block(doc, "09:35 " + EN + " 10:20   The commissioning",
          "Trent leads. Forty-five minutes. Treat it as ceremony " + EM + " Trent stands, "
          "everyone else sits, no slides.",
          paras=[
              "The single highest-leverage forty-five minutes of the two days. For each of "
              "the four leadership seats, in this order " + EM + " Derrick, Lance, Trevor, "
              "Tanya " + EM + " Trent does four things in roughly eight minutes: names the "
              "person and the seat; reads the accountability sentence out loud, word for "
              "word, from the architecture document; names the primary measure; then takes "
              "one unscripted minute on why this person and why now. Something only Trent "
              "could say about them.",
              "The sentences, verbatim from the accountability map, so that the "
              "commissioning and the written architecture cannot drift apart:",
          ])
    make_table(
        doc,
        ["Seat", "Accountable for", "Measured on"],
        [
            ["**Derrick**\nRegional Manager " + EN + " Metro Vancouver",
             "Metro Vancouver people, projects, service delivery, performance, and the "
             "trade bench.",
             "Regional gross margin; WCB claim trend"],
            ["**Lance**\nRegional Manager " + EN + " Okanagan, and Technical Lead",
             "Okanagan people, projects, performance, and the trade bench. Plus firm-wide "
             "technical standards.",
             "Regional gross margin; inbound-call volume trend"],
            ["**Trevor**\nLead Estimator, all regions",
             "The margin Genesis commits to at bid time, and which opportunities the firm "
             "pursues.",
             "Margin-at-bid versus margin-at-close"],
            ["**Tanya**\nOffice Manager, all regions",
             "That the numbers are right and the money moves " + EM + " receivables, payables, "
             "payroll, month-end close, statutory compliance, and HR administration.",
             "Days sales outstanding"],
        ],
        col_widths_in=[1.75, 3.35, 1.6],
    )
    doc.add_paragraph()
    bullet(doc, "Hand each person a printed, signed copy of their job description as their "
                "name is called. Have them in envelopes, in order, before the day starts.")
    bullet(doc, "Frame Nathan" + APOS + "s position before beginning " + EM + " four seats on the "
                "leadership team, one new seat everyone hears about this morning " + EM + " so "
                "that his absence from this block reads as structure rather than standing.")
    bullet(doc, "Close by naming what the four have in common: each one is now the single "
                "point of accountability for something Trent used to carry personally.")

    block(doc, "10:35 " + EN + " 11:10   The next twelve to twenty-four months",
          "Trent leads. Thirty-five minutes, including ten of questions.",
          beats=[
              "**The destination: $10M.** Say the number. It is the north star in every "
              "Genesis document and it should be said out loud to the people who now have "
              "to deliver it.",
              "**What has to be true to get there.** Two regions performing, a third "
              "opening, the bench deep enough, and the bid margin holding.",
              "**Alberta.** What stage it is at, what Trent will be doing there, and "
              "roughly how much of his time it takes. The room needs to know this is real, "
              "because it is the reason the midday handoff on Day 2 is not optional.",
              "**What he expects to see in this room in twelve months** that he does not "
              "see today.",
              "**Ten minutes of questions.** Do not skip this. If nobody asks anything the "
              "room is being polite, and Joshua puts the first question in.",
          ])

    block(doc, "11:10 " + EN + " 12:15   Walking the seats: who owns what",
          "Joshua facilitates, everyone contributes. Sixty-five minutes. A working "
          "session, not a presentation.",
          paras=[
              "The architecture is already decided. This is the room reading it together "
              "and finding the awkward edges now rather than in month two.",
          ],
          beats=[
              "**10 min " + EN + " the five tiers**, on a single printed chart. Two things to "
              "point out: the regional lines are deliberately identical, so a practice "
              "proven in one region transfers to the other and Alberta inherits something "
              "tested rather than invented; and the Service & Warranty Coordinator is the "
              "one intentional exception to that symmetry.",
              "**25 min " + EN + " the four leaders**, three to four minutes each on their own "
              "seat: what I own, what I do not own, and the one thing people most often "
              "bring me that is not actually mine.",
              "**15 min " + EN + " Nathan and the new seat.** The room" + APOS + "s first real look at it. "
              "Nathan is accountable for service revenue Genesis is not yet capturing " + EM
              + " warranty conversion, existing-client expansion, and new service accounts. "
              "He reports to Derrick. He is measured on service contracts signed. **Say "
              "the boundary out loud: net-new business development is Trent" + APOS + "s, not "
              "Nathan" + APOS + "s.** If that is not stated, every leader in the room will start "
              "routing new-business leads to him within a month.",
              "**15 min " + EN + " the awkward cases**, deliberately invited. Where does a job "
              "spanning both regions sit? Who does the Lead Foreperson answer to, and for "
              "what? Who names the Service Technicians in each region, and when? Each "
              "unresolved one goes on a flip chart page headed **Parked** and gets a name "
              "and a date on Day 2.",
          ],
          watch="Two seats claiming the same sentence, and work nobody claims at all. Both "
                "go on the Parked page rather than getting smoothed over in the moment.")

    block(doc, "13:00 " + EN + " 14:15   The puzzle: how this team solves problems",
          "Joshua leads. Twenty-five minutes running, forty-five debriefing, hard stop.",
          paras=[
              "Three teams, three sealed boxes, a jigsaw of the same size in each. Before "
              "the session, pieces have been swapped between the boxes. Nobody is told. "
              "The instruction is simply: first team with a completed puzzle wins.",
              "Teams work in isolation, hit a wall, and assume pieces are missing or "
              "defective. The exercise does not resolve until somebody breaks the frame "
              "and talks to another table. Time to that moment is the entire point.",
          ],
          beats=[
              "How long did it take before anyone spoke to another table? What stopped you?",
              "What did you assume when the pieces did not fit " + EM + " that something was "
              "wrong with the box, with you, or with the instructions?",
              "Who took charge, and how did that get decided? Was it decided at all?",
              "Who had information they did not share, and why not?",
              "When you finally did cooperate, what did it cost you? Nothing, usually. "
              "Name that out loud.",
              "**The turn, last fifteen minutes.** Where does this already happen at "
              "Genesis? Two regions with identical structures, a shared estimating "
              "function, and a technical standard that has to hold across both. The "
              "exercise is a rehearsal for Metro Vancouver hitting a wall the Okanagan "
              "already solved, and nobody picking up the phone.",
          ],
          produces="The first genuinely honest conversation of the two days, and shared "
                   "language " + EM + " " + LDQ + "that" + APOS + "s a swapped piece" + RDQ + " " + EM + " that gets used for "
                   "the rest of the retreat.")

    block(doc, "14:30 " + EN + " 15:30   First team: who is actually around this table",
          "Joshua leads. Sixty minutes. The identity shift, named and then made real.",
          beats=[
              "**10 min " + EN + " name the shift.** Everyone here came up through a crew, a "
              "region, or a function, and that group has been their team. From today their "
              "first team is this table. It does not mean caring less about their people. "
              "It means that when this table" + APOS + "s interest and their region" + APOS + "s interest "
              "collide, this table wins. Make it concrete: it means not defending your "
              "region" + APOS + "s number in the meeting and complaining about the other "
              "region" + APOS + "s in the truck.",
              "**40 min " + EN + " the round.** Six to seven minutes each, uninterrupted. Where "
              "you grew up and what your parents did for work. How you actually ended up "
              "in this trade " + EM + " the real story, not the resume. The hardest year you "
              "have had at work, and what it taught you. One thing about you that nobody "
              "at this table knows. What you need from the people around this table to do "
              "your new job well.",
              "Joshua goes first with a real answer. **Trent goes second here** " + EM + " "
              "unlike the MetaCards round, personal disclosure needs permission from the "
              "top.",
              "**10 min " + EN + " close.** What did you hear that surprised you? No commentary "
              "on each other" + APOS + "s stories; just what landed.",
          ],
          watch="This group will be tempted to treat it as a warm-up and rush it. Protect "
                "the seven minutes each " + EM + " the value is entirely in the length.")

    block(doc, "15:30 " + EN + " 16:00   Trent" + APOS + "s open questions",
          "Trent leads, Joshua holds the clock. Thirty minutes.",
          paras=[
              "Trent brings his own list of topics he has wanted this group in a room to "
              "settle. This block is the container for them, so they do not leak into the "
              "sessions that have their own work to do.",
          ],
          beats=[
              "Trent reads the list. The group sorts each item into one of three buckets: "
              "settle it now, move it to the Day 2 block where it belongs, or park it with "
              "a named owner and a date.",
              "Then settle the ones that are genuinely a five-minute conversation. Resist "
              "opening anything that is not.",
              "Sweep the morning" + APOS + "s **Parked** flip chart and assign every line to a Day "
              "2 block or to an owner.",
              "**We need Trent" + APOS + "s list one week before the summit** so the Day 2 blocks "
              "can absorb the items that belong to them rather than colliding with them "
              "live.",
          ])

    block(doc, "Evening   Dinner and shared activity",
          "No facilitator, no agenda, no prompts.",
          paras=[
              "Something with shared effort or friendly competition lands better with this "
              "group than anything talky. Trent picks up the tab and says nothing formal "
              "beyond one sentence of thanks. The measure of success is that they are "
              "still in the room together at nine o" + APOS + "clock without anyone running it.",
          ])

    # ---------------- DAY TWO ----------------
    doc.add_page_break()
    section(doc, "Day two " + EN + " money, mandates, and mechanics")
    body(doc,
         "The " + LDQ + "how." + RDQ + " Day two opens with the money, because the role charters and "
         "the handoff both need that vocabulary to mean anything. There is no formal "
         "afternoon break " + EM + " the squares and paths exercise is on your feet and does the "
         "same job.")

    make_table(
        doc,
        ["Time", "Session", "Lead", "What it has to produce"],
        [
            ["08:00 " + EN + " 09:30", "Six Types of Working Genius", "Joshua",
             "A team map on the wall, the structural gaps named, and three concrete "
             "applications " + EM + " meeting design, delegation, and friction."],
            ["09:30 " + EN + " 09:45", "Break", "", ""],
            ["09:45 " + EN + " 11:00", "How this business makes money", "Trent + Tanya",
             "One job walked bid to close, the roll-up to region and company, every "
             "seat" + APOS + "s scoreboard defined, and Trent" + APOS + "s honest account of strategic "
             "below-margin bids."],
            ["11:00 " + EN + " 12:00", "Role charters", "Joshua",
             "One page per leader in their own words, presented and challenged. Overlaps "
             "and gaps caught in the room."],
            ["12:00 " + EN + " 13:00", "The handoff", "Trent + Joshua",
             "A transfer schedule: every item currently running through Trent with a "
             "name, an authority stage, and a date. The primary written artifact of the "
             "summit."],
            ["13:00 " + EN + " 13:45", "Lunch", "", "Catered on site."],
            ["13:45 " + EN + " 14:45", "Squares and paths", "Joshua",
             "A physical rehearsal of shared memory, record-keeping, and when to stop and "
             "confer. Sets up the operating rhythm session directly."],
            ["14:45 " + EN + " 15:25", "Operating rhythm and communication plan",
             "Joshua + Trent",
             "The meeting stack decided with days and times, the escalation path agreed, "
             "and the all-staff message scoped with a sender and a deadline."],
            ["15:25 " + EN + " 15:40", "Ninety-day commitments", "All",
             "Top three per leader, said out loud, written on one shared page."],
            ["15:40 " + EN + " 16:00", "Closing MetaCards", "Joshua",
             "How each person is leaving, set against how they walked in."],
        ],
        col_widths_in=RUNSHEET_COLS,
    )
    doc.add_paragraph()

    section(doc, "Day two " + EN + " block by block")

    block(doc, "08:00 " + EN + " 09:30   The Six Types of Working Genius",
          "Joshua leads. Ninety minutes.",
          paras=[
              "**Prerequisite.** Every attendee completes the assessment online at least a "
              "week before the summit. It takes about ten minutes and costs roughly thirty "
              "dollars a person. Results come to Joshua so the team map is built and on "
              "the wall before anyone walks in on Day 2.",
          ],
          beats=[
              "**20 min " + EN + " the model.** Six types across the three phases of any work: "
              "Ideation (Wonder, Invention), Activation (Discernment, Galvanizing), "
              "Implementation (Enablement, Tenacity). Everyone has two geniuses, two "
              "competencies, and two frustrations. The core claim, and the one worth "
              "labouring: **your frustrations are not a character flaw, and they are not "
              "fixable by trying harder.**",
              "**20 min " + EN + " the individual read.** Two minutes each on your own two "
              "geniuses and two frustrations, with one example of each from real Genesis "
              "work.",
              "**25 min " + EN + " the team map.** All names placed on the wall chart. Then two "
              "questions: where is this team stacked, and where is it thin? A controls "
              "contractor" + APOS + "s leadership team is typically heavy in Tenacity and "
              "Enablement and light in Wonder and Galvanizing " + EM + " it finishes what it "
              "starts and helps each other, and struggles to ask whether the thing was "
              "worth doing at all, and to build enthusiasm for it once decided. If that is "
              "what the map shows, name it as a structural risk rather than a personal "
              "one, and decide who covers the gap.",
              "**25 min " + EN + " application, three concrete uses.** *Meeting design* " + EM + " do "
              "not ask a room full of Implementation genius to Wonder at four in the "
              "afternoon; put the open questions early and the decisions late. "
              "*Delegation* " + EM + " the handoff at midday routes items toward geniuses where "
              "it can, and an item heading into someone" + APOS + "s frustration zone needs a "
              "different home or explicit support. *Friction* " + EM + " each person names one "
              "working relationship at this table that has been harder than it should be, "
              "and checks it against the map. Most of it is a genius mismatch, not a "
              "character problem. This is where the assessment earns its cost.",
          ])

    block(doc, "09:45 " + EN + " 11:00   How this business makes money",
          "Trent leads, Tanya co-presents. Seventy-five minutes. Built for people who "
          "think in projects, not in accounting.",
          paras=[
              "The disclosure line, the teaching approach, and the loss-leader language "
              "are set out in full in the appendix. The run-sheet beats are:",
          ],
          beats=[
              "**15 min " + EN + " one job, bid to close.** Contract price, then direct costs "
              "(labour, materials, subcontractors, equipment), then gross margin, then the "
              "job" + APOS + "s share of overhead, then what is left. A real Genesis job, "
              "anonymised if it needs to be. One worked example beats an hour of theory.",
              "**15 min " + EN + " the roll-up.** Jobs to a region, regions to the company. This "
              "is where Derrick and Lance see what " + LDQ + "accountable for regional gross "
              "margin" + RDQ + " concretely means, and which lines they influence versus which "
              "they do not.",
              "**15 min " + EN + " each seat" + APOS + "s scoreboard.** Derrick and Lance: regional "
              "revenue, gross margin, and a small number of operational drivers. Trevor: "
              "win rate, and margin-at-bid against margin-at-completion. Nathan: service "
              "contracts signed and service revenue. Tanya walks the mechanics " + EM + " what "
              "she produces, when in the month it is available, and where the numbers come "
              "from.",
              "**10 min " + EN + " the loss-leader conversation**, delivered by Trent personally. "
              "The moment you teach margin literacy, sharp people look backwards at old "
              "jobs. Better they hear the strategy from Trent than draw their own "
              "conclusions. Suggested language is in the appendix.",
              "**10 min " + EN + " why the estimator and the regional managers are measured "
              "together.** If Trevor is measured only on winning work and the regional "
              "managers only on delivering margin, you have built a finger-pointing "
              "machine. Measured against each other" + APOS + "s numbers, they have to talk.",
              "**10 min " + EN + " questions, and the honest caveat.** Seventy-five minutes "
              "builds vocabulary and a scoreboard. Literacy comes from repetition, which "
              "is why the monthly and quarterly reviews decided at 14:45 matter more than "
              "this session does.",
          ],
          watch="Tanya should carry the mechanics, not the strategy. Confirm with her in "
                "advance exactly what she is presenting " + EM + " this is the first time she "
                "presents to this group in this configuration, and it should not be a "
                "surprise on the morning.")

    block(doc, "11:00 " + EN + " 12:00   Role charters: your mandate in your own words",
          "Joshua leads. Sixty minutes.",
          paras=[
              "Not drafting from scratch. Every seat already has a job description, and "
              "the authority matrix and delegation register are written. This session is "
              "each leader restating their own seat in their own words, in front of the "
              "others, and the group finding the collisions.",
          ],
          beats=[
              "**25 min " + EN + " write, alone, on a printed template.** (1) I am the single "
              "point of accountability for ______, in one sentence. (2) Twelve months from "
              "now, success in this seat looks like ______ " + EM + " three measures, at least "
              "one of them a number. (3) What I decide alone. (4) What I decide after "
              "consulting, and whom I consult. (5) What I bring to Trent. (6) What I need "
              "from the people on either side of me to do this well.",
              "**30 min " + EN + " present and challenge**, six to seven minutes each. The "
              "group" + APOS + "s job is not to be supportive. It is to find two things: sentences "
              "that two people could both claim, and work that nobody claimed. Joshua "
              "keeps a running list of both on the wall.",
              "**5 min " + EN + " reconcile against the architecture.** Anything the room wrote "
              "that contradicts what is already documented is a real finding " + EM + " either "
              "the document changes or the person has misread their seat. Either way it "
              "does not get left ambiguous.",
          ],
          watch="The failure mode here is politeness. If the challenge round produces no "
                "collisions at all, the room is not challenging. Joshua should arrive with "
                "two known collisions ready to put on the table.")

    block(doc, "12:00 " + EN + " 13:00   The handoff",
          "Trent leads with the inventory, Joshua runs the grid. Sixty minutes. This is "
          "the price of Alberta " + EM + " it does not get shortened.",
          paras=[
              "**Prerequisite.** Trent arrives with a written inventory of everything "
              "currently running through him. Building that list is his single most "
              "valuable piece of preparation. Start it at least two weeks out and leave it "
              "open for a week, because half the items only surface when they happen.",
              "A four-column grid goes on the wall and is worked item by item: **item / "
              "who takes it / what stage of authority / transfers on.** The authority "
              "stage uses the three stages already in the delegation register " + EM + " "
              "Recommend, Decide with consultation, Decide and inform. Most items should "
              "not go straight to the third stage, and naming the stage is what makes the "
              "handoff safe for both sides.",
          ],
          beats=[
              "Every item leaves with a name and a date, or it is explicitly parked with a "
              "review date. " + LDQ + "We" + APOS + "ll figure it out" + RDQ + " is not an outcome.",
              "The person taking an item says out loud what they need in order to take "
              "it " + EM + " training, access, an introduction, a system. That becomes one of "
              "their ninety-day commitments at 15:25.",
              "Trent says what he is **keeping**, and why. A short kept list, clearly "
              "reasoned, is what makes the transferred list credible.",
              "Photograph the grid before anyone leaves the room. It is typed up as the "
              "summit" + APOS + "s primary written artifact and circulated within three days.",
          ])

    block(doc, "13:45 " + EN + " 14:45   Squares and paths",
          "Joshua leads. Twenty-five minutes running, thirty-five debriefing.",
          paras=[
              "A grid of squares taped on the floor. A single path across it is known only "
              "to the facilitator. The task is to get every member of the team across.",
              "Rules: one person on the grid at a time; step on a wrong square and you are "
              "buzzed and return to the start; no talking while anyone is on the grid; the "
              "team may call **two** thirty-second huddles in total and no more.",
              "This sits immediately before the operating rhythm session on purpose. It is "
              "the same problem in miniature " + EM + " a team that has to build shared memory, "
              "decide who keeps the record, and choose when to stop and confer.",
          ],
          beats=[
              "Who was watching when it was not their turn? Who checked out?",
              "Did anyone keep a record, or was the team relying on individual memory? "
              "What happened when the memory was wrong?",
              "You had two huddles. When did you use them, and did you use them well? Most "
              "teams save them far too long.",
              "What did the no-talking rule cost you? That rule is not artificial " + EM + " it "
              "is what a leadership team without a meeting rhythm actually looks like.",
              "What would you have done differently if you had known at the start how many "
              "attempts it would take?",
              "**The turn.** The huddle is the operating rhythm. The record is the "
              "scoreboard. The person watching when it is not their turn is what " + LDQ + "first "
              "team" + RDQ + " means in practice. Walk straight into the next session on that "
              "sentence, without a break.",
          ])

    block(doc, "14:45 " + EN + " 15:25   Operating rhythm and communication plan",
          "Joshua facilitates, Trent decides. Forty minutes. Two decisions, both leaving "
          "the room with dates.",
          paras=["**The meeting stack " + EN + " 25 minutes.** Decide and write down:"],
          beats=[
              "**Weekly leadership meeting.** Same day, same time, sixty minutes, standing "
              "agenda. Decide the day and the hour before leaving the room. Decide who "
              "runs it " + EM + " the honest default is that Trent should not, if the point is "
              "that he steps back.",
              "**Monthly financial review.** Each regional manager walks the table through "
              "their own numbers, even briefly. Tanya provides the pack; the manager "
              "presents it. That distinction matters " + EM + " a manager who presents their own "
              "numbers owns them.",
              "**Quarterly review.** Margin performance, bid accuracy, capacity, and trend "
              "lines. Genesis" + APOS + "s standing convention is an October review and an April "
              "mid-year " + EM + " keep this on that clock.",
              "**Annual leadership summit.** This becomes the first one, not a one-off. "
              "Say so, and put next year" + APOS + "s window in the calendar before leaving.",
              "**Escalation path and response expectation.** What warrants interrupting "
              "Trent in Alberta, what waits for the weekly, and how fast a leader can "
              "expect an answer when they do escalate.",
          ])
    label(doc, "The communication plan " + EN + " 15 minutes.")
    body(doc,
         "Staff who were not in this room will form their opinion of the new structure "
         "within a week, and it should not be formed in the hallway. Decide:")
    bullet(doc, "**What the all-staff message says, who sends it, and by when.** "
                "Recommendation: from Trent, within forty-eight hours, naming all four "
                "leadership seats and Nathan" + APOS + "s.")
    bullet(doc, "**What each leader says to their own directs, and by when.** "
                "Recommendation: a one-to-one with every direct report within five "
                "business days " + EM + " a conversation, not an email.")
    bullet(doc, "**What gets posted.** A single-page org chart on the wall in both shops.")
    bullet(doc, "**What is deliberately not said.** Compensation, and anything about seats "
                "that are not yet filled.")
    bullet(doc, "**The question every leader will be asked in week one** " + EM + " " + LDQ + "does this "
                "mean layoffs?" + RDQ + " or " + LDQ + "are we being bought?" + RDQ + " " + EM + " and the single "
                "agreed answer to it. Agree the wording here, together, so that five "
                "people do not give five answers.")

    block(doc, "15:25 " + EN + " 15:40   Ninety-day commitments",
          "Everyone. Fifteen minutes, two minutes each.",
          beats=[
              "Each leader names their top three out loud, in front of the others. Written "
              "on one shared page as they are spoken.",
              "They should come from what has already surfaced " + EM + " an item taken in the "
              "handoff, a gap named on the working genius map, something off the parked "
              "list. **Anything that is a restatement of the job description is not a "
              "commitment.**",
              "The page becomes the first agenda item of the first monthly review. Say "
              "that out loud as they are being written.",
          ])

    block(doc, "15:40 " + EN + " 16:00   Closing MetaCards",
          "Joshua leads. Twenty minutes.",
          beats=[
              "Cards back on the table. New prompt: **how are you leaving?** Same rules " + EM
              + " round the table, sixty to ninety seconds each, no cross-talk.",
              "Joshua reads back both cards for each person: how they walked in on Day 1 "
              "morning, and how they are walking out. That contrast is the closing "
              "artifact, and it is usually the moment the room registers that the two days "
              "changed something.",
              "Trent closes last, in under two minutes, without a speech.",
          ])

    # ---------------- prep ----------------
    doc.add_page_break()
    section(doc, "What has to happen before the summit")
    make_table(
        doc,
        ["When", "Who", "What"],
        [
            ["2+ weeks out", "Trent",
             "Build the handoff inventory " + EM + " everything currently running through him. "
             "Leave the list open for a week; half the items only surface when they "
             "happen."],
            ["2 weeks out", "Trent + Joshua",
             "The private disclosure-line session. Which numbers get shared with the "
             "leadership team and which stay private, settled in advance so that nothing "
             "is decided on the fly in front of the group."],
            ["1 week out", "Everyone",
             "Complete the Six Types of Working Genius assessment online (about ten "
             "minutes, roughly $30 a person). Results to Joshua so the team map is built "
             "before Day 2."],
            ["1 week out", "Trent",
             "Send Joshua the list of open topics he wants this group to settle, so the "
             "Day 2 blocks can absorb the ones that belong to them."],
            ["1 week out", "Trent",
             "Prepare the four commissioning statements and the one-minute " + LDQ + "why this "
             "person" + RDQ + " for each. These are worth rehearsing."],
            ["1 week out", "Tanya",
             "Agree with Trent exactly what she presents in the money session, and prepare "
             "the one worked job."],
            ["1 week out", "Joshua",
             "MetaCards deck; three jigsaw boxes with pieces pre-swapped; floor grid and "
             "tape; printed run sheet, org chart, accountability map and role charter "
             "templates; signed job descriptions in envelopes, in commissioning order."],
            ["On booking", "Logistics",
             "Off-site venue with wall space and clear floor. Coffee at 07:45 for an 08:00 "
             "start. Lunch catered on site both days so the group does not scatter. "
             "Evening venue booked."],
        ],
        col_widths_in=[1.05, 1.15, 4.5],
    )
    doc.add_paragraph()
    callout(doc, "Two practical notes on the venue", [
        "**Hold this off-site.** Even a modest lodge or clubhouse beats the boardroom, "
        "because the location itself signals that something has changed.",
        "**The floor grid needs roughly four metres by four metres of clear floor**, plus "
        "wall space for the working genius map, the parked list, the role charter "
        "collisions and the handoff grid. A standard hotel boardroom usually cannot take "
        "it. Confirm before booking.",
    ])
    callout(doc, "Suggested pre-reading", [
        "Patrick Lencioni" + APOS + "s work on leadership teams " + EM + " either *The Advantage* or "
        "*The Five Dysfunctions of a Team* " + EM + " is where the " + LDQ + "first team" + RDQ + " idea "
        "comes from, and it is written in plain enough language to be genuinely useful to "
        "this group. Sending it three weeks out with a one-line note from Trent does more "
        "than requiring it.",
    ])

    section(doc, "Still to confirm")
    body(doc, "These change the design and are needed before the run sheet locks.")
    bullet(doc, "**Summit dates and venue.**")
    bullet(doc, "**Whether Jason attends** as second facilitator, or the summit runs "
                "single-facilitator with Joshua.")
    bullet(doc, "**Whether Nathan attends both full days or Day 1 only.** Our "
                "recommendation is both " + EM + " he is inside the role charter and handoff "
                "conversations whether or not he sits on the leadership team.")
    bullet(doc, "**Trent" + APOS + "s list of open topics**, needed one week out so that Day 2 can "
                "absorb what belongs there.")
    bullet(doc, "**How far Trent is willing to go on regional disclosure at the summit "
                "itself**, versus phasing in over the first quarter. Settled in the "
                "private session two weeks out.")
    bullet(doc, "**Target margins by work type** " + EM + " are they written down anywhere today? "
                "The money session needs them.")
    bullet(doc, "**Whether job-level and region-level costing is reliable today.** If "
                "costs are not being coded to jobs and regions cleanly, the scoreboard "
                "does not yet exist " + EM + " and fixing that plumbing becomes a named "
                "ninety-day commitment for someone, or the whole accountability structure "
                "stays theoretical.")

    section(doc, "An honest caution on scope")
    body(doc,
         "Two days at this pace holds what is on these pages and very little more. If "
         "strategic planning, budgets, or compensation conversations also need to happen, "
         "something above has to come out " + EM + " and the handoff and the role charters are "
         "the two that cannot. A short follow-up series of three or four sessions across "
         "the first quarter is the right home for the rest, and is a natural extension of "
         "the engagement.")

    # ---------------- appendix ----------------
    doc.add_page_break()
    section(doc, "Appendix " + EN + " the financial literacy piece")
    body(doc,
         "This is a significant addition to the retreat and it fits naturally, but the "
         "key move is separating two things that tend to get tangled together: "
         "**disclosure** and **literacy**. Trent does not have to open the whole books to "
         "build a financially accountable team. He has to open exactly the numbers each "
         "person is now accountable for, and teach them to read those numbers well.")

    subsection(doc, "Settling the disclosure line")
    body(doc,
         "A private working session between Trent and JIRAH two weeks before the summit. "
         "The line gets drawn explicitly, in advance, so that nothing is decided on the "
         "fly in front of the group.")
    make_table(
        doc,
        ["Shared going forward", "Stays private"],
        [
            ["Each region" + APOS + "s revenue, direct costs, and gross margin",
             "Owner compensation"],
            ["Performance against targets", "Company-wide net profit"],
            ["Estimated margin versus actual margin on jobs",
             "Debt, financing, and cash reserves"],
        ],
        col_widths_in=[3.35, 3.35],
    )
    doc.add_paragraph()
    body(doc,
         "The left column is what the regional managers and the estimator are now being "
         "held to. Accountability without visibility is not accountability " + EM + " it is "
         "blame waiting to happen. If Trent wants them to own profitability, they need to "
         "see their own scoreboard. Nothing in the right column is needed to do the new "
         "jobs, and Trent should not feel pressured to share it.")
    callout(doc, "If there is nervousness even about regional numbers", [
        "One option is to teach using percentages and a sample project rather than real "
        "dollars, then phase in real regional figures over the first quarter.",
        "Our honest recommendation is to move to real numbers sooner rather than later. "
        "People cannot hit a target they cannot see.",
    ])

    subsection(doc, "Handling the loss-leader question honestly")
    body(doc,
         "Ten deliberate minutes inside the session, delivered by Trent himself. "
         "Something close to:")
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Pt(24)
    p.paragraph_format.right_indent = Pt(24)
    r = p.add_run(LDQ + "Not every job we have taken was priced to make money on its own, "
                  "and that was on purpose. Some bids kept crews working through slow "
                  "stretches. Some bought us the relationship that won the bigger job "
                  "later. Those were my calls, and they were strategy, not mistakes." + RDQ)
    r.italic = True
    r.font.name = FONT
    r.font.size = Pt(10.5)
    body(doc, "Two reasons this matters.")
    bullet(doc, "The moment you teach margin literacy, sharp people will look back at past "
                "jobs and think " + LDQ + "that one lost money " + EM + " what was going on there?" + RDQ
                + " Better they hear the strategy from Trent than draw their own "
                "conclusions.")
    bullet(doc, "It sets up a clean decision right for the role charters that follow: "
                "Trevor" + APOS + "s default mandate is winning work at or above target margin. Any "
                "bid below target becomes a deliberate, named exception, approved with the "
                "reason written down. That protects the estimator from being blamed for "
                "strategic losses, and protects Trent from below-margin bids happening "
                "quietly without him.")

    subsection(doc, "What the summit can and cannot do")
    body(doc,
         "Seventy-five minutes builds shared vocabulary and a scoreboard. It does not "
         "build financial literacy " + EM + " literacy comes from repetition. So the session "
         "closes by installing the rhythm, which is then formalised in the 14:45 block:")
    bullet(doc, "**Monthly** " + EM + " each regional manager sees their numbers and walks the "
                "leadership team through them, even briefly.")
    bullet(doc, "**Quarterly** " + EM + " a deeper review of margin performance, bid accuracy, "
                "and trends, on the October / April clock.")
    body(doc, "The summit is lesson one. The operating rhythm is the actual course.")

    callout(doc, "Why the estimator and the regional managers must be measured together", [
        "If Trevor is measured only on winning work, and Derrick and Lance only on "
        "delivering margin, you have built a finger-pointing machine. Measured "
        "together " + EM + " bid margin against completed margin " + EM + " they have to talk to each "
        "other. This single pairing is the connective tissue of the whole accountability "
        "structure.",
    ])

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    print("Saved: " + str(OUT_PATH))


if __name__ == "__main__":
    build()
