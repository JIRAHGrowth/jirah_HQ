"""
Build the Letter of Appointment — Project Manager, Genesis Building Controls.

Format is lifted from the two Final-state exemplars in
[Genesis]/07 - Deliverables/Final/:

  - Nathan-Offer-Letter Final.docx  — the current letter shape: centred
    wordmark header, borderless DATE / FROM+CC / TO meta table, Lato 10pt
    body, 13pt bold section headings, no colour accents, no page footer,
    Regional Manager signs with Trent CC'd.
  - Derrick-Offer-Letter.docx       — same lineage; contributes the
    Acceptance block that Nathan's copy is missing even though its closing
    says "sign below".

Content is derived from Project-Manager-Job-Description-FINAL.docx —
responsibilities, the Authority Matrix thresholds, the compensation
framework, and the growth pathway all track the JD verbatim in substance.

Open fields (yellow-highlighted, matching the Nathan exemplar's convention
for unresolved values):
  - the Project Manager's name
  - the signing Regional Manager's name and region
  - letter date, start date, hourly rate

Output:
  [Genesis]/07 - Deliverables/Drafts/Project-Manager-Offer-Letter-v1.docx
"""

from pathlib import Path
import sys

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX

# --- path guard ---
WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))
try:
    from _paths import assert_no_legacy_segment  # type: ignore
except ImportError:
    def assert_no_legacy_segment(p: Path) -> None:
        if "NEW - JIRAH MASTER" in str(p):
            raise RuntimeError(f"forbidden legacy segment in path: {p}")

ONEDRIVE = Path(r"C:\Users\joshu\OneDrive - jirahgrowth.consulting")
OUT_DIR = (
    ONEDRIVE
    / "JIRAH Growth Partners - Shared"
    / "01 - Clients"
    / "Active"
    / "Genesis Systems"
    / "07 - Deliverables"
    / "Drafts"
)
OUT_PATH = OUT_DIR / "Project-Manager-Offer-Letter-v1.docx"
assert_no_legacy_segment(OUT_PATH)

EM = "\u2014"
EN = "\u2013"

BODY_FONT = "Lato"
BODY_PT = 10.0
MID_GREY = RGBColor(0x77, 0x77, 0x77)

# Open fields — marked with {} in copy, emitted yellow-highlighted.
PM_NAME = "{[Project Manager Name]}"
RM_NAME = "{[Regional Manager Name]}"
REGION = "{[Region]}"
LETTER_DATE = "{[Date signed and sent]}"
START_DATE = "{[Start Date]}"
RATE = "{[$XX.XX]}"


# ---------------- run builder ----------------

def add_runs(paragraph, text, *, size=BODY_PT, color=None):
    """Emit runs, honouring **bold** and {highlighted open field} markers."""
    bold = False
    for bold_chunk in text.split("**"):
        if bold_chunk == "":
            bold = not bold
            continue
        hi = False
        for chunk in bold_chunk.replace("}", "{").split("{"):
            if chunk == "":
                hi = not hi
                continue
            r = paragraph.add_run(chunk)
            r.font.name = BODY_FONT
            r.font.size = Pt(size)
            r.bold = bold
            if hi:
                r.font.highlight_color = WD_COLOR_INDEX.YELLOW
            if color is not None:
                r.font.color.rgb = color
            hi = not hi
        bold = not bold
    return paragraph


# ---------------- block helpers ----------------

def wordmark(doc):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("GENESIS BUILDING CONTROLS LTD.")
    r.font.name = BODY_FONT
    r.font.size = Pt(14)
    r.bold = True

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_after = Pt(14)
    r2 = p2.add_run("Letter of Appointment")
    r2.font.name = BODY_FONT
    r2.font.size = Pt(BODY_PT)
    r2.italic = True
    r2.font.color.rgb = MID_GREY


def meta_table(doc, rows):
    """Borderless label / value block — the Nathan exemplar's header table."""
    table = doc.add_table(rows=len(rows), cols=2)
    table.autofit = False
    table.style = "Table Grid"
    tbl_pr = table._tbl.tblPr
    for borders in tbl_pr.findall(
        "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}tblBorders"
    ):
        tbl_pr.remove(borders)
    table.style = None

    for ri, (label, value) in enumerate(rows):
        lc, vc = table.rows[ri].cells
        lc.width = Inches(0.98)
        vc.width = Inches(5.31)

        lp = lc.paragraphs[0]
        lp.paragraph_format.space_after = Pt(2)
        lr = lp.add_run(label)
        lr.font.name = BODY_FONT
        lr.font.size = Pt(8.5)
        lr.bold = True
        lr.font.color.rgb = MID_GREY

        vp = vc.paragraphs[0]
        vp.paragraph_format.space_after = Pt(2)
        add_runs(vp, value)
    return table


def heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.font.name = BODY_FONT
    r.font.size = Pt(13)
    r.bold = True


def subheading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.font.name = BODY_FONT
    r.font.size = Pt(BODY_PT)
    r.bold = True


def body(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(5)
    return add_runs(p, text)


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    return add_runs(p, text)


def spacer(doc, pts):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(pts)
    return p


# ---------------- build ----------------

def build() -> Path:
    doc = Document()

    sec = doc.sections[0]
    sec.page_width = Inches(8.5)
    sec.page_height = Inches(11.0)
    sec.top_margin = Inches(0.75)
    sec.bottom_margin = Inches(0.75)
    sec.left_margin = Inches(0.9)
    sec.right_margin = Inches(0.9)

    normal = doc.styles["Normal"]
    normal.font.name = BODY_FONT
    normal.font.size = Pt(BODY_PT)

    # === HEADER ===
    wordmark(doc)
    meta_table(doc, [
        ("DATE", LETTER_DATE),
        ("FROM / CC",
         RM_NAME + ", Regional Manager " + EM + " " + REGION + "\n"
         "Trent Novakowski, Owner & General Manager"),
        ("TO", PM_NAME),
    ])
    spacer(doc, 4)

    # === SALUTATION ===
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(10)
    add_runs(p, "Dear " + PM_NAME + ",")

    # === OPENING ===
    body(doc,
         "Genesis is building the operating standard it will carry into every region it opens, and the "
         "Project Manager seat is where that standard is set. On behalf of Genesis, I am writing to "
         "formally offer you the role of **Project Manager " + EM + " " + REGION + "**.")
    body(doc,
         "This is Genesis's primary operational seat. The Project Manager is single-point accountable for "
         "each project they run, from post-award kickoff through substantial completion " + EM + " schedule, "
         "resource coordination, submittal quality, post-IFC pricing, project-level safety administration, "
         "and the client relationship with the general contractor, the mechanical contractor, and the "
         "consulting engineer. As Genesis scales toward its $10M revenue horizon, this seat multiplies "
         "across regions and tiers into Senior PM. The way you run a project is the prototype for how "
         "projects run at that scale.")

    # === POSITION ===
    heading(doc, "Position")
    body(doc,
         "Effective " + START_DATE + ", your title becomes **Project Manager**. You will report directly "
         "to me. You will hold direct reports within your pod " + EM + " the Lead Foreperson, and through "
         "the Lead Foreperson the Controls Electricians (Journeypersons and Apprentices) assigned to your "
         "projects. The Controls Technologist is partnered with you rather than directed by you: the "
         "Technologist owns design and programming in their own lane, and you hold them accountable for "
         "design completeness, submittal accuracy, and schedule alignment " + EM + " not for the technical "
         "approach itself.")

    # === RESPONSIBILITY ===
    heading(doc, "What you are responsible for")
    body(doc,
         "You carry single-point accountability for every project in your pod. That accountability has "
         "five parts:")
    bullet(doc,
           "**Post-award handoff and submittal quality.** You own and schedule the post-award handoff "
           "meeting with the Lead Estimator and me. Within 14 days (10 business days) of contract award: "
           "Controls Technologist assigned, job book kicked off, project walk completed with the Lead "
           "Foreperson and Technologist. You sign off on the submittal package before issuance " + EM + " "
           "the Technologist writes it, you own whether it goes out the door in shape.")
    bullet(doc,
           "**Pod execution and site delivery.** Schedule and hours efficiency on every project in the pod. "
           "Weekly schedule status updated and multi-day slips named to me before they cascade. The Friday "
           "11:00 AM pod schedule lock met every week. On-site presence at least once every one to two "
           "months per active project, heavier through commissioning and substantial completion. Post-project "
           "debrief logged with three improvement notes within 14 days of substantial completion.")
    bullet(doc,
           "**Client and GC coordination.** You are the single Genesis face for the general contractor, the "
           "mechanical contractor, and the consulting engineer. All RFI traffic routes through you unless "
           "you explicitly delegate a specific technical question to the Technologist. All change orders are "
           "reviewed by you before submission, regardless of who drafted them.")
    bullet(doc,
           "**Post-IFC pricing and change management.** All change-order, RFI, and MSI pricing after Issued "
           "for Construction is yours " + EM + " the Lead Estimator hands pricing responsibility to you at "
           "IFC. The one exception is a full drawing reissue, where pricing routes back to the Estimator and "
           "you re-engage once it is priced. Genesis provides the pricing system and matrix; you should not "
           "be rebuilding tools each time.")
    bullet(doc,
           "**Project-level safety administration.** Toolbox meetings run, safety forms completed, "
           "GC-requested personnel counts delivered, and project-specific safety documentation provided to "
           "the Lead Foreperson. On-site safety enforcement " + EM + " PPE, working at heights, stop-work "
           + EM + " remains the Lead Foreperson's accountability. You own the paperwork, the information "
           "flow, and the follow-through.")
    body(doc,
         "Alongside those five, you carry forecast discipline: contract risk, scope-change patterns, and "
         "cross-region conflicts escalated to me within 48 hours of identification, never quarterly and "
         "never by way of a crisis. Your standing first question to each direct report is the same one I "
         "will be asking you: **" + "\u201c" + "What do you need from me to get unblocked?"
         + "\u201d" + "**")
    body(doc,
         "The full role definition lives in the **Project Manager Job Description**, which we walked through "
         "together and which forms part of this offer.")

    # === AUTHORITY ===
    heading(doc, "What you have authority over")
    body(doc,
         "Authority lands in two stages " + EM + " by design. You step in with the authority to run the "
         "work; the structural ceilings expand as the seat lands and the operating rhythm is established.")

    subheading(doc, "Day One " + EM + " initial authority")
    bullet(doc,
           "Day-to-day pod scheduling, crew assignment, and daily site decisions " + EM + " full authority, "
           "no escalation required inside the pod.")
    bullet(doc,
           "Post-IFC change orders, RFIs, and MSIs " + EM + " full pricing authority. A full drawing reissue "
           "routes back to the Lead Estimator.")
    bullet(doc,
           "Change-order acceptance from the general contractor up to **$10,000** per change order. Above "
           "that threshold, to me; joint with the Lead Estimator where the scope crosses lanes.")
    bullet(doc,
           "Project materials purchases, procured to meet schedule, up to **$10,000** per single "
           "transaction.")
    bullet(doc,
           "Project tools " + EM + " safety tools, power tools, ladders and equivalent " + EM + " up to "
           "**$1,000** per single transaction.")
    bullet(doc,
           "Client issue resolution and customer concessions up to **$300** per incident. Not for gift cards "
           "or non-essential spend.")
    bullet(doc,
           "Technologist assignment to the pod " + EM + " joint with the Technical PM at head office.")
    bullet(doc,
           "Hiring within approved pod headcount (Journeyperson, Apprentice) " + EM + " you recommend, I "
           "approve.")
    bullet(doc,
           "Termination and disciplinary decisions for pod staff " + EM + " joint with me, and every case "
           "consults me first.")
    bullet(doc,
           "Subcontractor engagement on pod projects, within the Lead Estimator's pricing and scope "
           "framework. Outside that framework, joint with the Estimator.")
    bullet(doc,
           "Cross-pod resource borrowing " + EM + " negotiated peer-to-peer with the other Project Managers "
           "at the Foreperson-to-Foreperson level. It comes to me only when peer negotiation fails.")
    body(doc,
         "Material legal, financial, or reputational exposure is owner-owned and requires immediate "
         "notification through me.")

    subheading(doc, "Expanded authority")
    body(doc,
         "At the end of your first six months in role we sit down for a formal role-confirmation review. "
         "This is a fairness mechanism, not a probationary trap " + EM + " it gives both of us an honest "
         "checkpoint, and it ensures that if anything is off we name it and correct it together rather than "
         "letting it drift. The default expectation is that the role is confirmed and your authority "
         "expands: higher single-transaction spend and change-order acceptance thresholds, wider latitude "
         "on pod hiring, and the standing right to recommend mid-cycle plan changes.")

    # === COMPENSATION ===
    heading(doc, "Compensation")
    body(doc,
         "Effective " + START_DATE + ", your compensation is as follows.")
    bullet(doc, "**Hourly wage:** " + RATE + " per hour.")
    bullet(doc,
           "**Performance variable:** tied to hours efficiency against estimate, submittal-package "
           "completeness, post-IFC pricing turnaround, and schedule performance across the pod. Specific "
           "weighting confirmed at structure finalization.")
    bullet(doc,
           "**Vehicle:** paid mileage at the Genesis rate. This role does not carry a company vehicle "
           + EM + " site visits are regular but not daily.")
    bullet(doc, "**Phone:** $60 per month.")
    bullet(doc,
           "**Professional development:** project-management training, estimating and change-order pricing, "
           "and construction-safety credentials. Where you take on the optional PM + Safety Officer scope, "
           "the associated certification (OFA, CSO) is covered by Genesis.")
    bullet(doc,
           "**Review cadence:** annual review in October, with an informal mid-year touch in April.")
    bullet(doc, "**Long-term incentive plan:** this role is eligible.")
    body(doc,
         "The final compensation structure is locked **within 14 days of your acceptance** of this role, in "
         "a dedicated compensation conversation between us. What Genesis is committing to in this letter is "
         "that the conversation will not be skipped, will not drift past 14 days, and will reflect honestly "
         "what the role is asking of you and what it produces for Genesis.")

    # === COMMITMENTS ===
    heading(doc, "What I am committing to you")
    body(doc,
         "You are not stepping into this role alone. The commitments Genesis is making to you are part of "
         "how the role is designed " + EM + " not optional add-ons.")
    bullet(doc,
           "A **weekly 1:1** with me " + EM + " on the calendar. Schedule, blockers, pod-level judgment "
           "calls.")
    bullet(doc,
           "A **bi-weekly check-in** against your Scorecard measures until the formal weekly Scorecard "
           "cadence rolls out across the regions.")
    bullet(doc,
           "**The tools to do the job.** Genesis provides the pricing system and matrix for post-IFC change "
           "management, and the project-management platform the pod runs on. You should not be recreating "
           "either.")
    bullet(doc,
           "**A clean escalation path.** Technical questions go to the Technical PM at head office, who is a "
           "technical resource and not a management-escalation route. Management and resource concerns come "
           "to me. You will never be left guessing which door to knock on.")
    bullet(doc,
           "**Coaching, not commanding.** When you bring me a question, my first move will be to ask what "
           "you think " + EM + " including the potential paths and your recommendation. That is not a "
           "deflection. It is the muscle the role needs you to build.")

    # === GROWTH ===
    heading(doc, "Growth pathway")
    body(doc,
         "The Project Manager sits at the core of Genesis's operational leadership pipeline. Strong "
         "performance leads to Senior PM scope with multi-pod oversight, Regional Manager candidacy, or a "
         "specialized path " + EM + " Technical PM, estimating leadership, or the PM + Safety Officer "
         "hybrid where you have the credentials and the appetite for it. That path is named here in the "
         "role's design, not held as an open question.")

    # === CLOSING ===
    heading(doc, "Closing")
    body(doc,
         "Genesis is at the point where how a project is run matters as much as whether it is won. This seat "
         "is where that gets decided, and it is the seat I want you in.")
    body(doc,
         "If everything in this letter matches what we agreed, sign below and we move forward together.")

    # === SIGN-OFF ===
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(24)
    add_runs(p, "Sincerely,")

    spacer(doc, 24)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    add_runs(p, "**" + RM_NAME + "**")

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(24)
    add_runs(p, "Regional Manager " + EM + " " + REGION)

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("CC:")
    r.font.name = BODY_FONT
    r.font.size = Pt(BODY_PT)
    r.bold = True

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run("Trent Novakowski")
    r.font.name = BODY_FONT
    r.font.size = Pt(BODY_PT)
    r.bold = True

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    add_runs(p, "Owner & General Manager, Genesis Building Controls Ltd.")

    # === ACCEPTANCE ===
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(24)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("Acceptance")
    r.font.name = BODY_FONT
    r.font.size = Pt(12)
    r.bold = True

    body(doc, "I accept the role of Project Manager under the terms set out above.")

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(28)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("_" * 48 + "        Date: " + "_" * 16)
    r.font.name = BODY_FONT
    r.font.size = Pt(BODY_PT)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    add_runs(p, PM_NAME, size=9.5)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    return OUT_PATH


if __name__ == "__main__":
    print(f"Wrote: {build()}")
