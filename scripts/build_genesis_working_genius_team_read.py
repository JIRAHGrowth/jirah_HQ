"""
Build the Genesis Working Genius Team Read - the facilitation document for the
Day 2 08:00 summit session, written so it can be handed to the leadership team
afterwards without edits.

Source: "Genesis Building Controls Team Map.pdf" (The Table Group, September
2026), filed at 04 - Client Source Files/Genesis-Working-Genius-Team-Map-2026-09.pdf.
Analysis approved by Joshua in chat on 30 Sep 2026 and lifted here as-is.

Map (Genius / Competency / Frustration):
    Trent    I G / E W / D T
    Derrick  E D / G T / W I
    Lance    E T / W D / G I
    Tanya    T W / E D / G I
    Trevor   T W / D E / G I

Editorial rules:
  1. Dual audience. Joshua facilitates from it, then it travels to the team.
     So nothing in here is facilitator-only; the run sheet holds those notes.
  2. The map is read as structure, never as personality judgement. Every
     "watch for" is framed as a predictable consequence of the profile.
  3. Ends in questions for the room, not conclusions. The session's value is
     the team discovering the map out loud.
  4. Major sections start at the top of a page (per PDF heading rule).
  5. Nathan is named as not assessed. No other seat is speculated on.

Canonical Genesis Word format via scripts/jirah_docx.py. Mode B (Genesis is
the home team; JIRAH appears as preparer).
"""

import os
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
    / "Genesis-Working-Genius-Team-Read-v1.docx"
)
assert_no_legacy_segment(OUT_PATH)


def meta(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.name = FONT
    r.font.size = Pt(9.5)
    r.font.color.rgb = MUTED


def new_page_section(doc, text):
    """Major heading that starts at the top of a fresh page.

    Uses page-break-before on the heading itself rather than an explicit
    break paragraph, so a trailing empty paragraph can never spill onto a
    blank page ahead of it.
    """
    section(doc, text)
    doc.paragraphs[-1].paragraph_format.page_break_before = True


def profile_header(doc, name, seat, genius, competency, frustration):
    section(doc, name)
    doc.paragraphs[-1].paragraph_format.page_break_before = True
    p = doc.add_paragraph()
    r = p.add_run(seat)
    r.italic = True
    r.font.name = FONT
    r.font.size = Pt(10.5)
    r.font.color.rgb = MUTED
    make_table(
        doc,
        ["Working Genius", "Working Competency", "Working Frustration"],
        [[genius, competency, frustration]],
        col_widths_in=[2.23, 2.23, 2.24],
    )
    doc.add_paragraph()


def build():
    doc = new_genesis_doc()

    # ---------------- page 1: title + map + headline ----------------
    title(doc, "WORKING GENIUS TEAM READ")
    subtitle(doc, "What the map says about how this leadership team works")
    meta(doc, "Genesis Building Controls Ltd.  |  Leadership Summit, Day 2  |  September 2026")
    meta(doc, "Prepared by JIRAH Growth Partners from the Six Types of Working Genius team assessment (The Table Group)")
    doc.add_paragraph()

    body(
        doc,
        f"All five members of the leadership team completed the assessment. This document reads "
        f"the results as a team rather than as five individuals: where the team is stacked, where "
        f"it is thin, how the five profiles fit together, and what that means for the business "
        f"Genesis is becoming. It is written to be worked through in the room and then kept.",
    )
    body(
        doc,
        f"One rule for reading it. Every observation below is a predictable consequence of the "
        f"profiles on the map, not a judgement of anyone{APOS}s character or effort. A frustration "
        f"is not a weakness to fix. It is a signal about where work should sit.",
    )

    subsection(doc, "The map")
    make_table(
        doc,
        ["", "Working Genius", "Working Competency", "Working Frustration"],
        [
            ["Trent", "Invention, Galvanizing", "Enablement, Wonder", "Discernment, Tenacity"],
            ["Derrick", "Enablement, Discernment", "Galvanizing, Tenacity", "Wonder, Invention"],
            ["Lance", "Enablement, Tenacity", "Wonder, Discernment", "Galvanizing, Invention"],
            ["Tanya", "Tenacity, Wonder", "Enablement, Discernment", "Galvanizing, Invention"],
            ["Trevor", "Tenacity, Wonder", "Discernment, Enablement", "Galvanizing, Invention"],
        ],
        col_widths_in=[0.95, 1.95, 1.95, 1.85],
    )
    doc.add_paragraph()

    subsection(doc, "Where the team is stacked and where it is thin")
    make_table(
        doc,
        ["Phase", "Genius", "Who has it as a genius", "Competency", "Frustration"],
        [
            ["Ideation", "Wonder", "Tanya, Trevor", "Lance, Trent", "Derrick"],
            ["", "Invention", "Trent", f"{EN}", "Derrick, Lance, Tanya, Trevor"],
            ["Activation", "Discernment", "Derrick", "Lance, Tanya, Trevor", "Trent"],
            ["", "Galvanizing", "Trent", "Derrick", "Lance, Tanya, Trevor"],
            ["Implementation", "Enablement", "Derrick, Lance", "Tanya, Trent, Trevor", f"{EN}"],
            ["", "Tenacity", "Lance, Tanya, Trevor", "Derrick", "Trent"],
        ],
        col_widths_in=[1.15, 1.05, 1.55, 1.45, 1.50],
    )

    # ---------------- page 2: headline read ----------------
    new_page_section(doc, "The headline read")
    body(
        doc,
        f"**This is a bottom-heavy team.** Of the ten geniuses in the room, five sit in "
        f"Implementation, three in Ideation and two in Activation. It is a team that helps and "
        f"finishes. That is a real strength for a controls contractor, where the work is won or "
        f"lost on whether the last deficiency gets closed and the final invoice goes out.",
    )
    body(
        doc,
        f"**The two rarest geniuses belong to one person.** Trent is the only Invention genius and "
        f"the only Galvanizing genius. Nobody else holds Invention even as a competency; four of "
        f"five list it as a frustration. Galvanizing is nearly as thin: Derrick has it as a "
        f"competency, three others as a frustration. Take Trent out of the room and the remaining "
        f"four can ask excellent questions, judge, help and finish. They cannot generate an answer "
        f"or build enthusiasm for one. That is the single structural finding of the map, and it "
        f"matters because Trent is about to spend his time in Alberta.",
    )
    body(
        doc,
        f"**The two Activation geniuses sit in different people.** Trent galvanizes; Derrick "
        f"discerns. Activation, the phase where an idea is tested and then carried into the "
        f"organization, only works at Genesis when those two work together.",
    )
    body(
        doc,
        f"**The handoff is good news.** Trent{APOS}s two frustrations are Discernment and Tenacity. "
        f"The four seats{APOS} geniuses are heavy in exactly those. Everything the transfer schedule "
        f"moves off Trent{APOS}s desk moves out of his frustrations and into somebody{APOS}s genius. "
        f"It also explains the past: work that ran through Trent tended to stall at the finish "
        f"because finishing drains him, not because he did not care.",
    )
    body(
        doc,
        f"**Nathan has not been assessed.** He is not on the leadership team and is not on this "
        f"map. It is worth doing. A hidden Invention or Galvanizing genius anywhere in the "
        f"company changes the picture.",
    )

    # ---------------- page 3: how they fit ----------------
    new_page_section(doc, "How the five fit together")
    body(
        doc,
        "The map is most useful read as pairs. These are the working relationships that will "
        "carry the most weight, and what each one needs in order to work.",
        justify=False,
    )
    subsection(doc, "Trent and Derrick: the engine pair")
    body(
        doc,
        f"Trent invents, Derrick judges. Derrick{APOS}s frustrations are Wonder and Invention, so "
        f"he should never be asked {LDQ}what should we do?{RDQ} Hand him two or three options and "
        f"ask which will work. Trent{APOS}s Discernment frustration means he needs exactly that "
        f"check. Derrick needs explicit licence from the team to be its {LDQ}is this right?{RDQ} "
        f"voice, so that the role reads as the job it is rather than as negativity.",
    )
    subsection(doc, "Tanya and Trevor: the question bank")
    body(
        doc,
        f"Identical profiles: Tenacity and Wonder, frustrated by Galvanizing and Invention. The "
        f"office manager and the lead estimator are the two people most likely to notice the "
        f"margin gap between bid and close, or the dispatch process that no longer fits a company "
        f"this size, and the two least able to invent the fix. Their questions must be routed to "
        f"Trent{APOS}s Invention on a schedule. Unrouted, good questions curdle into {LDQ}we have "
        f"been raising this for months.{RDQ}",
    )
    subsection(doc, "Lance and the Okanagan: leading by doing")
    body(
        doc,
        f"Enablement and Tenacity, with a Galvanizing frustration. Lance leads by helping and by "
        f"finishing, not by rallying. Adoption in the Okanagan will come from him working "
        f"alongside the crew, not from a speech. The all-staff message and the Okanagan rollout "
        f"should be designed for that, with Trent or Derrick supplying the galvanizing moment.",
    )
    subsection(doc, "Derrick and Lance: two Enablers, two instincts")
    body(
        doc,
        f"Both regional managers lead with Enablement and will cover for each other well on jobs "
        f"that span both regions. They differ in their second genius: Derrick asks whether it is "
        f"right, Lance pushes to get it done. That difference is healthy and should be named "
        f"before the first cross-region disagreement, so it is read as two instincts rather than "
        f"two positions.",
    )
    subsection(doc, "Trent and Alberta")
    body(
        doc,
        f"Opening a new market is Invention and Galvanizing work. Trent{APOS}s profile is the "
        f"right one to go. His frustrations travel with him, which is addressed under business "
        f"implications below.",
    )

    # ---------------- leader pages ----------------
    profile_header(doc, "Trent", "Owner. Alberta and net-new business.",
                   "Invention, Galvanizing", "Enablement, Wonder", "Discernment, Tenacity")
    subsection(doc, "What the profile looks like in the seat")
    body(
        doc,
        f"The founder profile. Trent sees the answer and gets people moving toward it. He is at "
        f"his best in front of a new problem or a new market, and the company{APOS}s history of "
        f"growth is that profile at work. The map also says he finds evaluating ideas and "
        f"grinding them to completion draining, which is why the handoff matters as much for him "
        f"as for the four seats.",
    )
    subsection(doc, "Use him for")
    bullet(doc, "Answering the Wonder questions Tanya and Trevor raise. He is the only person on the team who generates solutions with energy rather than at cost.")
    bullet(doc, "The galvanizing moment when a change is announced, in either region.")
    bullet(doc, "Alberta. The profile and the mandate line up exactly.")
    subsection(doc, "Watch for")
    bullet(doc, f"**Launching without a gate.** Invention plus Galvanizing, with Discernment as a frustration, in a room of Enablers who say yes and finishers who execute. Nobody stops a bad idea. Derrick{APOS}s Discernment has to be a designed step, not a personality.")
    bullet(doc, "**Carrying every idea alone.** Being the only Invention genius is a heavier load over time than it feels like now. The team needs a scheduled way to bring him questions, and a medium-term plan to add Invention elsewhere.")
    bullet(doc, "**Alberta without a finisher.** The launch will start brilliantly and stall at the finish unless a Tenacity partner is attached to it.")

    profile_header(doc, "Derrick", f"Regional Manager {EN} Metro Vancouver.",
                   "Enablement, Discernment", "Galvanizing, Tenacity", "Wonder, Invention")
    subsection(doc, "What the profile looks like in the seat")
    body(
        doc,
        f"Derrick is the team{APOS}s only Discernment genius and one of its two Enablers. He "
        f"reads a situation, knows whether it will work, and helps the people in front of him. "
        f"He is the natural check on Trent, and his Galvanizing competency makes him the second "
        f"person on the team who can carry a change into a crew.",
    )
    subsection(doc, "Use him for")
    bullet(doc, "The go / no-go judgement on any new idea, bid or process before it is launched. Give him options, not blank pages.")
    bullet(doc, "Pairing with Trevor on the large or unusual bids, where estimating rigour needs a second instinct.")
    bullet(doc, "Carrying announcements into Metro Vancouver, and modelling that for Lance.")
    subsection(doc, "Watch for")
    bullet(doc, f"**Being read as the {LDQ}no.{RDQ}** The only discerner in a room of yes-sayers will sound negative unless the team has agreed that the check is his job.")
    bullet(doc, f"**Being asked to ideate.** Wonder and Invention are his frustrations. {LDQ}What should we do about this?{RDQ} is the wrong question for him; {LDQ}which of these will work?{RDQ} is the right one.")
    bullet(doc, f"**Enablement overreach.** Measured on regional gross margin, an Enabler will absorb the crew{APOS}s problems and do the work himself. Delegating downward runs against his grain and has to be deliberate.")

    profile_header(doc, "Lance", f"Regional Manager {EN} Okanagan, and Technical Lead.",
                   "Enablement, Tenacity", "Wonder, Discernment", "Galvanizing, Invention")
    subsection(doc, "What the profile looks like in the seat")
    body(
        doc,
        f"Lance is the team{APOS}s purest implementer: he helps and he finishes. That is the "
        f"right profile for a regional manager who has to get jobs closed and crews supported, "
        f"and it is a sound profile for the technical standards mandate, which is largely about "
        f"codifying what good looks like and holding people to it.",
    )
    subsection(doc, "Use him for")
    bullet(doc, "Running execution. When something has to be closed, staffed or fixed, it should sit with Lance.")
    bullet(doc, "Firm-wide technical standards. His Discernment competency and Tenacity genius are what a standards role runs on.")
    bullet(doc, "Chairing the execution-review portion of the weekly leadership meeting. A Tenacity chair keeps it honest.")
    subsection(doc, "Watch for")
    bullet(doc, "**Rollout without a rallying moment.** Galvanizing is a frustration. Okanagan adoption of any change needs Trent or Derrick to supply the announcement, and Lance to supply the follow-through.")
    bullet(doc, "**Standardizing rather than innovating.** As Technical Lead he will codify good current practice, which is what the seat needs. New technical approaches will still originate with Trent or outside the company. That is fine, as long as everyone knows it.")
    bullet(doc, f"**Doing the crew{APOS}s work.** The same Enablement overreach risk as Derrick, sharpened by a Tenacity genius that wants the job finished tonight.")

    profile_header(doc, "Tanya", "Office Manager, all regions.",
                   "Tenacity, Wonder", "Enablement, Discernment", "Galvanizing, Invention")
    subsection(doc, "What the profile looks like in the seat")
    body(
        doc,
        f"Tanya closes the loop and asks why. That is an unusually good profile for the seat "
        f"that owns whether the numbers are right and the money moves. Tenacity is what "
        f"month-end and receivables run on; Wonder is what notices the pattern behind the "
        f"numbers before anyone else does.",
    )
    subsection(doc, "Use her for")
    bullet(doc, "Surfacing the questions in the financials. If the margin at close keeps missing the margin at bid, she will be the first to ask why.")
    bullet(doc, "Anything that has to be finished on a date: close, payroll, compliance, the ninety-day commitments page.")
    bullet(doc, "Co-chairing the monthly financial review with Trent. She brings the numbers and the questions; he brings the answers.")
    subsection(doc, "Watch for")
    bullet(doc, "**Questions without a route.** Invention is a frustration. She will see problems she cannot solve. If those questions do not reach Trent on a schedule, they become a standing grievance rather than a standing agenda item.")
    bullet(doc, f"**Persuasion work.** Galvanizing is a frustration. Where the seat needs people to change behaviour {EN} timesheets in on time, paperwork complete {EN} design a process, not a campaign.")
    bullet(doc, "**The twin profile with Trevor.** Same geniuses, same frustrations. They will be irritated at the same moments, typically when a change is announced with energy but without a plan they can execute. That is a useful early-warning signal if the team reads it as one.")

    profile_header(doc, "Trevor", "Lead Estimator, all regions.",
                   "Tenacity, Wonder", "Discernment, Enablement", "Galvanizing, Invention")
    subsection(doc, "What the profile looks like in the seat")
    body(
        doc,
        f"Trevor chases the numbers to the end and asks whether the job is worth pursuing. Both "
        f"map directly onto the seat: which opportunities the firm bids, and the margin it "
        f"commits to when it does. His judgement on a bid is a competency rather than a genius, "
        f"which means it is sustainable but not what energizes him.",
    )
    subsection(doc, "Use him for")
    bullet(doc, f"The {LDQ}should we even bid this?{RDQ} question. His Wonder is the firm{APOS}s first filter on opportunity.")
    bullet(doc, "Owning margin-at-bid against margin-at-close as a live number, and chasing the gap when it opens.")
    bullet(doc, "Working with Tanya on the money session and the monthly review. The two profiles reinforce each other.")
    subsection(doc, "Watch for")
    bullet(doc, "**Judgement alone on the big bids.** Discernment is a competency, not a genius. Pair him with Derrick on large or unusual pursuits so the go / no-go call has a genius behind it.")
    bullet(doc, "**New pricing or bid structures.** Invention is a frustration. When the firm needs a new way to bid, that idea comes from Trent; Trevor makes it rigorous and finishes it.")
    bullet(doc, f"**Selling the bid internally.** Galvanizing is a frustration. He will not rally the team behind a pursuit, and should not be expected to.")

    # ---------------- business implications ----------------
    new_page_section(doc, "What this means for the business")
    body(
        doc,
        "Five structural implications. Each is a consequence of the map, not a recommendation "
        "yet; the decisions belong to the room.",
        justify=False,
    )
    subsection(doc, "1. The handoff moves work into geniuses")
    body(
        doc,
        f"Everything currently running through Trent that involves evaluating, following up or "
        f"finishing is moving from his frustrations into the geniuses of the four seats. This is "
        f"the strongest argument on the map for doing the handoff fully rather than partially.",
    )
    subsection(doc, "2. Genesis has one idea engine, and it is leaving for Alberta")
    body(
        doc,
        f"With Trent away, the leadership team holds no Invention and no Galvanizing genius. "
        f"Two mitigations, both structural. First, a scheduled channel: Tanya and Trevor bank "
        f"their Wonder questions and Trent works them in a fixed monthly block, so the "
        f"questions get answers without depending on his being in the building. Second, the "
        f"next senior hire {EN} in Alberta, or in developing Nathan {EN} should be screened for "
        f"Invention.",
    )
    subsection(doc, "3. Every new idea needs a gate")
    body(
        doc,
        f"The team{APOS}s dominant failure mode is executing things that should not have been "
        f"done. Derrick{APOS}s Discernment is the only brake. Making it a named step, before "
        f"launch, on anything new, is the cheapest protection the map offers.",
    )
    subsection(doc, "4. Alberta needs a discerner and a finisher")
    body(
        doc,
        f"Trent{APOS}s frustrations go with him. The team cannot spare Derrick. So Alberta needs "
        f"either a Tenacity partner assigned from the start, or an early hire with that profile. "
        f"This is a gap to name now rather than discover in month six.",
    )
    subsection(doc, "5. Meetings have to be designed against the map")
    body(
        doc,
        f"A Tenacity-heavy room drifts to task status. The weekly leadership meeting needs a "
        f"standing Wonder slot for Tanya and Trevor, a Discernment gate held by Derrick, and a "
        f"Tenacity chair for the execution review {EN} Lance or Tanya, not Trent. Trent chairs "
        f"when the topic is new.",
    )

    # ---------------- questions for the room ----------------
    new_page_section(doc, "Working the map on the day")
    body(
        doc,
        f"The session is ninety minutes. The value is in the team seeing the map out loud, so "
        f"this document is a starting point rather than the answer key. Questions for the room:",
        justify=False,
    )
    bullet(doc, "Does the map match how each of you experiences your own work? Where does it not?")
    bullet(doc, f"Where has this team already lived the {LDQ}launched without a gate{RDQ} pattern? Name a real example.")
    bullet(doc, "What happens to the Wonder questions today? Where do they go, and how long do they wait?")
    bullet(doc, f"Derrick: do you have licence to be the {LDQ}is this right?{RDQ} voice? Does the rest of the room agree you do?")
    bullet(doc, "Lance: how will a change be announced in the Okanagan, and who does the announcing?")
    bullet(doc, "Who is the finisher attached to Alberta?")
    bullet(doc, "Which of the five business implications should become a ninety-day commitment, and whose?")

    doc.add_paragraph()
    body(
        doc,
        f"Three things the session should leave with: the team map on the wall, the structural "
        f"gaps named as structure rather than as anyone{APOS}s fault, and one decision each on "
        f"meeting design, delegation and how the team reads friction between its members.",
    )

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    print(f"Saved: {OUT_PATH}")
    return OUT_PATH


if __name__ == "__main__":
    out = build()
    if "--no-open" not in sys.argv:
        os.startfile(str(out))
