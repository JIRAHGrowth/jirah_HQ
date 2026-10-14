"""
Build the Vernon Christian School Capital Campaign Committee minutes for the
September 17, 2026 meeting.

The committee session itself was not recorded. Steve Gutknecht and Joshua
Marshall met on October 8, 2026 and rebuilt the agenda from Steve's notes
plus both their recollections; that recap WAS recorded (Teams transcript
filed alongside this output). These minutes are reconstructed from that
recap, so the doc says so on its face.

Two deliberate exclusions from the minutes body:
  1. The construction-team relationship conversation (volunteer advisor vs
     contracted construction manager) was explicitly flagged in the recap as
     "unrelated to the campaign meeting." It is Steve's to handle and carries
     private family health context. Not committee record.
  2. Ribbon-cutting format ideas Joshua raised in the recap are tagged as new
     ideas, not September 17 decisions, because he said so on the recording.

Format mirrors VCS_Meeting_Minutes_April_9_2026.docx: plain Word, numbered
Heading 1 sections, prose paragraphs, then a task list table.
"""

from pathlib import Path
import sys

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

from jirah_docx import (  # type: ignore
    FONT, new_genesis_doc, body, bullet, make_table, force_field_update,
)
from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment

OUT_PATH = (
    ACTIVE_CLIENTS
    / "Vernon Christian"
    / "08 - Monthly Retainer"
    / "Monthly Meetings"
    / "VCS_Meeting_Minutes_September_17_2026.docx"
)
assert_no_legacy_segment(OUT_PATH)


# --- local helpers (match the April 2026 minutes look) --------------------
def doc_title(doc, text, size=16, bold=True, italic=False, space_after=2):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    r.font.name = FONT
    r.font.size = Pt(size)
    return p


def meta_line(doc, label, value):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run(label + "  ")
    r.bold = True
    r.font.name = FONT
    r.font.size = Pt(10.5)
    r2 = p.add_run(value)
    r2.font.name = FONT
    r2.font.size = Pt(10.5)
    return p


def numbered_section(doc, text):
    p = doc.add_paragraph(style="Heading 1")
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.bold = True
    r.font.name = FONT
    r.font.size = Pt(13)
    return p


# --- build ---------------------------------------------------------------
doc = new_genesis_doc()

doc_title(doc, "MEETING MINUTES", size=16)
doc_title(doc, "Capital Campaign Committee  |  Monthly Meeting", size=11.5,
          bold=False, italic=True, space_after=2)
doc_title(doc, "September 17, 2026", size=11.5, bold=False, italic=True,
          space_after=12)

meta_line(doc, "Reconstructed:",
          "October 8, 2026, from Steve Gutknecht's meeting notes and the "
          "recollections of Steve Gutknecht and Joshua Marshall")
meta_line(doc, "Prepared by:", "JIRAH Growth Partners")
meta_line(doc, "Status:",
          "Draft for committee review. Attendance list to be confirmed.")

p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(10)
p.paragraph_format.space_after = Pt(2)
r = p.add_run(
    "Note on these minutes: the September 17 session was not recorded. Steve "
    "and Joshua sat down three weeks later and walked the agenda topic by "
    "topic from Steve's written notes, each adding what they remembered. "
    "What follows is that reconstruction. It is faithful to what the two of "
    "them could recall together, and it is not a verbatim record. Anything a "
    "committee member remembers differently should be corrected before this "
    "is adopted."
)
r.italic = True
r.font.name = FONT
r.font.size = Pt(10)

# 1. Gala
numbered_section(doc, "1. Fall Gala, October 17, 2026")
body(doc,
     "Registration stood at roughly 70 guests on the night of the meeting. "
     "As of October 8 it had climbed to about 144, helped along by two "
     "late-arriving tables, Classic VCS and Okanagan Community. Ticket sales "
     "close Saturday, October 10. The committee's read is that 144 is a "
     "healthy number for a fundraising evening of this kind, and anything "
     "beyond it is gravy.")
body(doc,
     "The committee spent real time on who should MC. Media personalities "
     "were floated, radio and television among them, and several names were "
     "discussed. After the meeting, Matt and Steve landed somewhere else. An "
     "outside host with no stake in the school or the project did not sit "
     "right. **James Woller has agreed to MC.** He is in the community and "
     "close to the work, which is the point.")
body(doc,
     "Every speaker is being asked to tie their remarks back to the school's "
     "mission. Matt will speak. A teacher who also coaches senior boys "
     "basketball will speak to transformational learning, specifically "
     "discipleship in the classroom and discipleship on the court, and how "
     "the two belong together. An alumnus who now pastors in town will speak "
     "and will weave the mission in from his own side of it. Matt has lined "
     "up two grade 10 students for a short Q and A on what VCS means to them "
     "and what the expansion means to them. Steve is building a look-back "
     "slideshow covering where this campaign started and the pivots along "
     "the way, the hard ones like COVID and inflation, and the good ones "
     "like buying the land and pulling the classroom wing forward.")
body(doc,
     "On framing, the committee's view is that nearly everyone in the room "
     "already knows the project. So the evening should connect a "
     "near-complete building to the mission it exists to serve, and it "
     "should remind people where this started. Two years ago the classrooms "
     "were stripped out of the plan entirely. They are back in. That story "
     "earns the ask.")
body(doc,
     "There is a real tension to manage here. The campaign target has been "
     "hit, which is worth celebrating out loud, and needs remain. The "
     "committee does not want the evening to read as a project with no end. "
     "The line Joshua put on the table, left open rather than decided, is "
     "that **finishing the remaining classrooms will never be less expensive "
     "than it is today.** Phase four got started and found some economies of "
     "scale that were never budgeted for, and the school was not even "
     "planning to fundraise for it. Several classroom doors stay shut until "
     "that work is done. That is a specific, bounded, honest ask, and it is "
     "different from asking people to fund something open-ended. The wording "
     "needs workshopping before the night.")
body(doc,
     "A fund-a-need segment is going into the evening. The first item is a "
     "**sound system for the new gym.** The space is already wired for it. "
     "The capital purchase starts at roughly $20,000, and the full "
     "configuration the school wants lands between $40,000 and $50,000. "
     "Starting at $20,000 is workable. Two quotes are in hand, one from an "
     "alumni parent who has handled the school's AV for years. Joshua "
     "offered a third contact.")
body(doc,
     "Matt, James and Steve meet October 9 to walk the itinerary and lock "
     "the run of show. The organizing committee is running on fumes, which "
     "is normal for this stage of an event like this, and worth naming. "
     "Everyone Steve has spoken to who is attending is genuinely excited.")

# 2. Construction
numbered_section(doc, "2. Construction Update")
body(doc,
     "The gym is moving fast. Hardwood and all the subfloor have been "
     "delivered and are sitting in the space acclimatizing, and the climate "
     "in there is good. Basketball hoops are going up now and look "
     "excellent. Pre-finished birch plywood is installed on the lower gym "
     "walls in four-by-eight sheets, which looks sharp, and MDF has been "
     "hung above it, below the windows that look down into the gym.")
body(doc,
     "Drywall is all on site and going up in the main spaces, the hallways, "
     "and the upper and lower commons. Sidewalks have been formed and poured "
     "on the west, north and east sides of the building. Paving in front of "
     "the new build happens October 9. Mechanical, electrical and fire "
     "suppression rough-ins are essentially complete. What remains is "
     "finishing work: door frames, drywall mudded and taped and sanded, and "
     "T-bar ceilings. The change rooms and athletic area are painted and "
     "flooring prep has begun.")
body(doc,
     "Occupancy is roughly two months out. The shift into finishing work has "
     "brought a surge of detail questions, because things the team has only "
     "ever seen on paper are now physical. Many of those questions are not "
     "cost questions, they are look-and-feel questions, and they still need "
     "answers. The coordination load on Steve has grown accordingly. He sits "
     "between the contractor on one side and athletics, admin and teaching "
     "staff on the other, while also carrying gala, fundraising and donor "
     "relationships. That is a lot of weight in the same two months.")
body(doc,
     "One piece of perspective worth recording. The schedule feels absolute "
     "right now, and it is not quite. PE classes are slated for the new gym "
     "in the third week of January. If that slipped a few weeks, the school "
     "would absorb it, because the school has been operating without the "
     "space all along. Nobody wants a delay. But the last stretch of any "
     "major project is the most stressful part of it, and naming the "
     "available slack is one way to take pressure off the people carrying "
     "the schedule.")

# 3. Gym opening
numbered_section(doc, "3. Opening the Gym: Celebration Sequence")
body(doc,
     "The committee was clear that **the first thing to happen in the new "
     "gym should be a chapel, not a game.** A commissioning. Students first, "
     "with a focused invitation out to supporters, board members and "
     "families who want to be there.")
body(doc,
     "The model is the gathering held when the school took possession of the "
     "new land. People were simply invited to come. Matt shared a message, "
     "the group prayed over the ground, and then everyone walked it in "
     "prayer. The same shape works here: the school worship band opens, a "
     "leader brings a message, and the group prays through the space. The "
     "date locks as soon as occupancy is confirmed.")
body(doc,
     "The whole-school buddy chapel already on the calendar for Wednesday, "
     "January 27, 2027 is the natural second step. Those run every two or "
     "three months and pair grades up, the tens with the kindergartens, the "
     "elevens with the ones, around a service project. Getting every student "
     "into the new gym that day for a walkthrough, some activities and a "
     "straight celebration is an easy win.")
body(doc,
     "A larger public event comes later. An official ribbon cutting for the "
     "wider VCS community, with dignitaries invited, targeted for April or "
     "May 2027. One option is to fold it into Grandparents Day in late May, "
     "which buys more planning runway.")

# 4. Annual appeal
numbered_section(doc, "4. Annual Appeal Letter")
body(doc,
     "The committee's direction was to have a **newer family pen this year's "
     "appeal letter** rather than the school. Steve and Savannah met the day "
     "before the recap and brainstormed candidates. None has been asked yet.")
body(doc,
     "The first choice is **Zach and Sherah.** Their youngest just started "
     "kindergarten, and Zach is himself an alumnus, which adds a nice layer "
     "to the letter. He works for Hartwood Homes, which his father Rod "
     "started with Ryan Molotwanek before retiring. There is a giving "
     "relationship already: Hartwood installed the new staff room at the "
     "secondary campus as a gift to the school. Joshua's read is that this "
     "is a family with four-figure and five-figure capacity ahead of them, "
     "and that the best donors often start out as the first volunteers. Yes "
     "on the ask.")
body(doc,
     "One thing to clear first. New families are encouraged, not required, "
     "to make a $500 capital donation, and Steve is not certain whether this "
     "family has given yet. The letter will carry a join-us-in-supporting "
     "line, and nobody wants to walk into that conversation uninformed. "
     "Steve is checking with the business office before Joshua makes "
     "contact.")
body(doc,
     "Two alternates were discussed. One is a family who joined about two "
     "years ago, with giving history, who owns several local gyms. Their "
     "name is less widely recognized than the first choice, which may or may "
     "not matter. The other is a family who joined recently and who are "
     "close friends of Steve and Kristen. Their daughter is in grade 3 after "
     "kindergarten through grade 2 in the public system, and their middle "
     "boy just started kindergarten. They are deeply moved by the school. "
     "When the mother talks about it, she cries. Their story carries a "
     "natural before-and-after, and it can be told without putting public "
     "education down. From the moment we walked in we felt something "
     "different does all the work that is needed. Different is not the same "
     "as bad.")
body(doc,
     "The angle Joshua wants to pull on with whichever family says yes: you "
     "could have chosen any school, and you chose this one. Why? And what do "
     "you see about the next 13 years that has you excited? That is a "
     "parent's answer, not an administrator's, and it is the whole reason to "
     "have a family write the letter.")
body(doc,
     "**A change to the follow-up sequence was agreed in principle.** Today "
     "the first letter goes out under whoever wrote it, by mail and email, "
     "timed around Songs of Christmas, and then the follow-ups go out with "
     "Steve's name on them. The proposal is to take the staff voice almost "
     "entirely out of the season. Keep the reminders and the practical "
     "signals, and change the voice each time. One family per letter, "
     "roughly one a week through to Christmas, with the first letter running "
     "at standard length and the follow-ups shorter and quicker to read.")
body(doc,
     "The idea is one story per era of the school journey. An outgoing "
     "family on the way out the door, Hanlie being the obvious candidate. A "
     "family whose children are just entering middle school or high school, "
     "where Laura Shaw, one of the Davidsons and currently on the board, "
     "fits well with children moving from grade 4 into grade 7, as does "
     "Anthony Burdan, a dentist in town whose children are also hitting "
     "middle school. And a brand-new family at the front of the journey. Let "
     "it land and land and land. Joshua has no concern about the number of "
     "conversations that takes. He will have every one of them and craft the "
     "questions. Steve is starting the asks and will report the go-aheads as "
     "they come in.")

# 5. After Make Way
numbered_section(doc, "5. After Make Way: Committee and Campaign Structure")
body(doc,
     "The committee started working through what comes after the Make Way "
     "campaign. The big piece of the build is nearly done, and the work "
     "shifts toward multi-year giving, completing the classroom wing, and "
     "targeted gifts for specific capital projects. The school was raising "
     "money for capital projects every year before this campaign, so this is "
     "not a new posture.")
body(doc,
     "Committee membership needs attention. With Rachel likely stepping off "
     "and Hanlie stepping off, parent representation drops to Russell and "
     "James. The question to work is who to approach, with a bias toward "
     "people who can open doors as the school moves into the next phase.")
body(doc,
     "Cadence is also worth revisiting. Monthly may be more than the next "
     "season needs. Three or four meetings a year, anchored to real "
     "milestones like the end of the fiscal campaign and the end of the "
     "calendar campaign, may fit better. Less frequent, still consequential. "
     "What cannot lapse is the habit this campaign built: meeting with "
     "people, walking them through the building, and inviting them into "
     "whatever comes next. That habit is the legacy, more than any single "
     "gift.")

# 6. Other items
numbered_section(doc, "6. Other Items and Connections")
bullet(doc,
       "**Gym AV and sound.** Joshua is introducing Steve to Steve Klassen, "
       "one of three partners at Sapphire. Sapphire has done work at Abbey "
       "Christian and some at MEI. There is a local thread here too. Curtis "
       "Witt, a senior staff member at Sapphire, is the brother of Derrick "
       "Witt, a VCS alumni parent, former board chair, and now a project "
       "manager at MQN.")
bullet(doc,
       "**Second AV quote.** Steve has a second quote in hand but could not "
       "recall the firm's name during the recap. Worth pulling the file "
       "before comparing against Sapphire.")
bullet(doc,
       "**Ticket deadline.** Gala ticket sales close Saturday, October 10, "
       "2026.")
bullet(doc,
       "**Next meeting.** Date to be confirmed. The post-campaign cadence "
       "question in section 5 should be settled there.")

# 7. New ideas
numbered_section(doc, "7. New Ideas Raised in the October 8 Recap")
body(doc,
     "These came up while Steve and Joshua were rebuilding the agenda. They "
     "were not discussed on September 17 and are recorded here so they do "
     "not get lost, not as committee decisions.")
bullet(doc,
       "**Make the ribbon cutting participatory.** Rather than a ceremony "
       "where twelve athletes play and everyone else watches, open the floor "
       "to everyone. A large multi-generational dodgeball game was the idea "
       "that stuck, partly because every age already knows the rules, and "
       "grandparents happily played pickleball at the school last year. "
       "Basketball, volleyball and pickleball could run alongside it. Come "
       "for the ribbon cutting, stay for the sports day.")

# Task list
doc.add_page_break()
doc_title(doc, "TASK LIST", size=14, space_after=2)
doc_title(doc,
          "Arising from Capital Campaign Committee Meeting, September 17, "
          "2026, as reconstructed October 8, 2026",
          size=10.5, bold=False, italic=True, space_after=10)

TASKS = [
    ("Steve Gutknecht",
     "Close gala ticket sales and confirm the final guest count.",
     "October 10, 2026", "High"),
    ("Steve Gutknecht / Matt Driediger / James Woller",
     "Walk the gala itinerary and lock the run of show and speaker order.",
     "October 9, 2026", "High"),
    ("Steve Gutknecht",
     "Brief every gala speaker to tie their remarks to the school's mission, "
     "and confirm the grade 10 student Q and A with Matt.",
     "October 14, 2026", "High"),
    ("Steve Gutknecht",
     "Finish the campaign look-back slideshow covering the hard pivots "
     "(COVID, inflation) and the good ones (land purchase, classroom wing "
     "pulled forward).",
     "October 16, 2026", "High"),
    ("Joshua Marshall / Steve Gutknecht",
     "Workshop the gala ask language so that needs-still-remain lands "
     "without sounding like a project with no end. Anchor on the remaining "
     "classrooms never being less expensive to finish than they are today.",
     "October 16, 2026", "High"),
    ("Steve Gutknecht",
     "Lock the fund-a-need segment for the gym sound system: $20,000 entry "
     "point, $40,000 to $50,000 full configuration.",
     "October 14, 2026", "High"),
    ("Joshua Marshall",
     "Introduce Steve to Steve Klassen at Sapphire for a gym AV and sound "
     "quote.",
     "October 17, 2026", "High"),
    ("Steve Gutknecht",
     "Pull the second AV quote from file and compare all three once Sapphire "
     "responds.",
     "October 31, 2026", "Medium"),
    ("Steve Gutknecht",
     "Confirm with the business office whether the candidate appeal families "
     "have made the encouraged $500 new-family capital gift, before any ask "
     "conversation happens.",
     "October 17, 2026", "High"),
    ("Steve Gutknecht",
     "Ask Zach and Sherah to pen the annual appeal letter. Report yes or no, "
     "and move to the alternates if needed.",
     "October 24, 2026", "High"),
    ("Steve Gutknecht",
     "Secure the follow-up letter voices across eras: an outgoing family "
     "(Hanlie), a middle-school-entry family (Laura Shaw, Anthony Burdan), "
     "and a new family. Hand confirmed names to Joshua as they come in.",
     "October 31, 2026", "High"),
    ("Joshua Marshall",
     "Interview each confirmed family and craft the questions that draw out "
     "why they chose VCS and what excites them about the next 13 years.",
     "Rolling, as names confirm", "High"),
    ("Joshua Marshall",
     "Draft the appeal letter and the follow-up sequence in the families' "
     "voices, roughly one per week from Songs of Christmas through to "
     "Christmas. First letter at standard length, follow-ups shorter.",
     "November 28, 2026", "High"),
    ("Steve Gutknecht",
     "Lock the gym commissioning chapel date once occupancy is confirmed. "
     "Invite supporters, board, families and students; arrange the school "
     "worship band and the prayer walk.",
     "On occupancy confirmation", "High"),
    ("Steve Gutknecht",
     "Reserve the new gym for the whole-school buddy chapel on Wednesday, "
     "January 27, 2027, and plan the walkthrough and activities.",
     "November 30, 2026", "Medium"),
    ("Steve Gutknecht / Matt Driediger",
     "Scope the April or May 2027 ribbon cutting, decide whether to tie it "
     "to Grandparents Day, and draft the dignitary invite list.",
     "January 2027", "Medium"),
    ("Steve Gutknecht",
     "Continue carrying finishing-decision coordination between the "
     "contractor, athletics, admin and teaching staff through to occupancy.",
     "Ongoing", "High"),
    ("Joshua Marshall",
     "Bring a recommendation to the committee on post-campaign structure: "
     "meeting cadence, milestone anchors, and the shift to multi-year giving "
     "and targeted capital projects.",
     "Next meeting", "Medium"),
    ("Campaign Committee",
     "Identify and approach candidates to join the committee as Rachel and "
     "Hanlie step off, prioritizing people who can open doors in the next "
     "phase.",
     "Next meeting", "Medium"),
]

rows = [
    [str(i + 1), who, task, due, pri]
    for i, (who, task, due, pri) in enumerate(TASKS)
]

make_table(
    doc,
    ["#", "Assigned To", "Task", "Deadline", "Priority"],
    rows,
    col_widths_in=[0.35, 1.45, 3.25, 1.05, 0.65],
)

force_field_update(doc)
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
doc.save(str(OUT_PATH))
print("Wrote:", OUT_PATH)
