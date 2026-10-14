"""
Build the Genesis Building Controls Organizational Architecture, v2 (DOCX).

v1 was 2026-08-19-Genesis-Org-Architecture-CLIENT-v1.html. This version carries
that document forward into canonical Genesis Word format and applies two sets of
changes:

  1. Seat rename, directed by Joshua. "Service & Warranty Coordinator" becomes
     "Service & Warranty Lead" throughout - matching the title already in use in
     Controls-Technologist-v2, Senior-Controls-Technologist-v3,
     Technical-Engineering-Lead-v1, Service-Commission-Plan-Sep2026 and the
     Leadership Summit Team Brief. Nathan is named into the seat.

  2. Material changes drawn from the 8 September 2026 Trent x Joshua working
     session (Fireflies, Sep-08-08-54-AM-86dc855f-749b.pdf):
       - Alberta entry sequence: estimator first and location-flexible, hybrid
         field/office PM second, no solo satellite hires (rules out Edmonton).
       - Recruiting route for the Alberta estimator: $2,500 internal referral
         bonus, controls-electrician-to-estimator profile (the Douglas
         precedent), no urgency.
       - Lead Estimator load: named-account carve-out already running (Bertram,
         Landmark -> Lance).
       - Owner's own diagnosis of why delegation stalls at the leadership tier.
       - Leadership Summit dated 1-2 October 2026, Kelowna, named as the forcing
         event for several open decisions.
       - Two new open decisions: depth of commission disclosure, and where the
         Alberta estimator physically sits.

NOT changed: the Section 04 RACI grid itself. The August working session in
which it was rebuilt did not record, and the 8 September recording does not
contain that conversation. The grid is carried forward verbatim from v1 and
flagged for live confirmation on Day 2 of the Summit.

Canonical Genesis Word format via scripts/jirah_docx.py - plain Word, no gold,
no Garamond, no coloured callout boxes. Major sections start on a new page.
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
    body, bullet, make_table,
)

APOS = "’"
ARROW = "→"
MIDDOT = "·"

OUT_PATH = (
    ACTIVE_CLIENTS
    / "Genesis Systems"
    / "07 - Deliverables"
    / "Drafts"
    / "Genesis-Org-Architecture-v2.docx"
)
assert_no_legacy_segment(OUT_PATH)


# ---------------- local helpers ----------------

def page_section(doc, number, heading, *, first=False):
    """Numbered major section, starting on a fresh page."""
    if not first:
        doc.add_page_break()
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(number)
    r.bold = True
    r.font.name = FONT
    r.font.size = Pt(10)
    r.font.color.rgb = MUTED
    section(doc, heading)


def label(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(text)
    r.italic = True
    r.font.name = FONT
    r.font.size = Pt(9.5)
    r.font.color.rgb = MUTED
    return p


def note(doc, heading, paragraphs):
    """Bordered single-column note box."""
    make_table(doc, [heading], [[t] for t in paragraphs], col_widths_in=[6.7])
    doc.add_paragraph()


def spacer(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    return p


# ---------------- document ----------------

def build():
    doc = new_genesis_doc()

    # ============================ COVER ============================
    title(doc, "GENESIS BUILDING CONTROLS")
    subtitle(doc, "Organizational Architecture  |  Version 2  |  29 September 2026")
    spacer(doc)
    body(
        doc,
        "How Genesis is structured as it scales toward $10M " + EM + " who is accountable "
        "for what, how decisions move between seats, and what the operating rhythm "
        "looks like.",
    )
    spacer(doc)
    make_table(
        doc,
        ["", ""],
        [
            ["**Prepared for**", "Trent Novakowski " + EM + " Owner / General Manager"],
            ["**Prepared by**", "JIRAH Growth Partners"],
            ["**Version**", "v2 " + EM + " supersedes v1 of 19 August 2026"],
            ["**Date**", "29 September 2026"],
            ["**Status**", "For review"],
        ],
        col_widths_in=[1.5, 5.2],
    )

    # ====================== 00 WHAT CHANGED ========================
    page_section(doc, "00", "What changed in this version")
    body(
        doc,
        "v1 was issued on 19 August. Five things have moved since, and each is "
        "applied in the sections named.",
    )
    spacer(doc)
    make_table(
        doc,
        ["Change", "Where it lands"],
        [
            [
                "**The service seat is renamed.** "
                "Service & Warranty **Coordinator** becomes Service & Warranty "
                "**Lead**, and Nathan is named into it. The title now matches the "
                "one already in use across the job-description set, the commission "
                "plan and the Summit team brief.",
                "02, 03, 04, 05, 08",
            ],
            [
                "**The Alberta entry sequence is written down.** Estimator first "
                "and not necessarily located in Alberta; a hybrid field/office "
                "project manager second. No solo satellite hires in a city without "
                "an office.",
                "02, 07, 09",
            ],
            [
                "**The Lead Estimator carve-out is recorded.** Trevor holds "
                "estimating for all regions, but named accounts already route to "
                "Lance. That was operating practice; it is now written.",
                "03, 04",
            ],
            [
                "**The Leadership Summit is dated and named as a forcing event.** "
                "1" + EN + "2 October 2026, Kelowna. Several open decisions in "
                "Section 09 are scheduled to close there.",
                "08, 09, What happens next",
            ],
            [
                "**Two open decisions are added.** How much of the commission "
                "structure to share with the leadership team, and where the Alberta "
                "estimator physically sits.",
                "09",
            ],
        ],
        col_widths_in=[5.15, 1.55],
    )
    spacer(doc)
    note(
        doc,
        "One thing deliberately not changed",
        [
            "**The Section 04 grid is carried forward from v1 exactly as it was.** "
            "The working session in which it was rebuilt was not captured, and no "
            "subsequent conversation has re-worked it. Rather than reconstruct the "
            "letters from memory and present the result as settled, the grid stands "
            "as drafted and is scheduled for live confirmation on Day 2 of the "
            "Leadership Summit " + EM + " in the room, with the people whose names "
            "are in it.",
            "Two qualifiers that **are** confirmed have been added as notes beneath "
            "the grid rather than folded silently into the letters.",
        ],
    )

    # ====================== 01 HOW TO READ =========================
    page_section(doc, "01", "How to read this document")
    body(
        doc,
        "Genesis has grown past the point where structure can live in one person" + APOS + "s "
        "head. Two regions are running, a third is being planned, and the leadership "
        "team has doubled. This document sets out the structure that supports that "
        + EM + " not as a proposal, but as a record of what has been decided.",
    )
    body(
        doc,
        "It exists for three reasons. First, so that every person at Genesis can find "
        "themselves in it and see who they answer to and for what. Second, so that "
        "decisions have a known home " + EM + " the most expensive thing in a growing "
        "firm is a decision nobody is sure they own. Third, so that the job "
        "descriptions built alongside it all say the same thing, because eleven "
        "documents that disagree are worse than none.",
    )

    subsection(doc, "What is in here")
    for t in [
        "**The structure** " + EM + " five tiers, and who sits in each.",
        "**Accountability** " + EM + " one sentence and one measure per seat.",
        "**How work moves** " + EM + " who decides, who does, who is consulted, and "
        "who is told, across the processes that cross seat boundaries.",
        "**Authority** " + EM + " what each seat can commit Genesis to, and what comes "
        "back to the Owner.",
        "**Delegation** " + EM + " what moves off the Owner" + APOS + "s desk next, and "
        "what has to be true first.",
        "**Capacity** " + EM + " how hiring decisions sequence against won work, "
        "including the Alberta entry sequence.",
        "**Cadence** " + EM + " the meeting rhythm the structure runs on.",
        "**Open decisions** " + EM + " what still needs settling, gathered in one place.",
    ]:
        bullet(doc, t)

    subsection(doc, "Role documents now in place")
    body(
        doc,
        "Every seat below has a job description. The set covers the leadership team, "
        "the delivery and technical seats, and the full field trade " + EM + " Lead "
        "Foreperson, Controls Electrician, and Apprentice " + EM + " along with the IT "
        "scope and a Service Technician definition ready for when those seats are "
        "named. Position Agreements follow as a second phase, written against this "
        "structure.",
    )

    # ====================== 02 THE STRUCTURE =======================
    page_section(doc, "02", "The structure")
    body(
        doc,
        "Five tiers. The two regional lines are built to mirror each other, so that "
        "what works in one region transfers to the other " + EM + " and to Alberta when "
        "it opens.",
    )

    label(doc, "Tier 1 " + MIDDOT + " Ownership and firm direction")
    make_table(
        doc,
        ["Seat", "Scope"],
        [
            [
                "**Trent** " + EM + " Owner / General Manager",
                "Firm direction, commercial policy, pricing, capital, senior "
                "compensation, brand, and new business development.",
            ],
        ],
        col_widths_in=[2.2, 4.5],
    )

    label(doc, "Tier 2 " + MIDDOT + " Leadership team " + EM + " four seats reporting to Trent")
    make_table(
        doc,
        ["Seat", "Scope"],
        [
            ["**Derrick**", "Regional Manager " + EM + " Metro Vancouver."],
            [
                "**Tanya**",
                "Office Manager " + EM + " finance, payroll, compliance, HR "
                "administration. All regions.",
            ],
            [
                "**Lance**",
                "Regional Manager " + EM + " Okanagan. Also Genesis" + APOS + "s "
                "Technical Lead.",
            ],
            [
                "**Trevor**",
                "Lead Estimator " + EM + " pre-construction, pricing, go/no-go. All "
                "regions.",
            ],
        ],
        col_widths_in=[1.3, 5.4],
    )

    label(doc, "Tier 3 " + MIDDOT + " Delivery and functional leadership")
    make_table(
        doc,
        ["Line", "Seats"],
        [
            [
                "**Lance** " + EM + " Okanagan",
                "**Senior Controls Technologist** " + EM + " programming, integration, "
                "commissioning, controls standards.\n"
                "**Project Manager** " + EM + " project delivery from award to "
                "completion.",
            ],
            [
                "**Derrick** " + EM + " Metro Vancouver",
                "**Senior Controls Technologist** " + EM + " programming, integration, "
                "commissioning, controls standards.\n"
                "**Project Manager** " + EM + " project delivery from award to "
                "completion.\n"
                "**Service & Warranty Lead** " + EM + " Nathan. Service revenue, "
                "warranty conversion, existing-client growth.",
            ],
            [
                "**Trevor** " + EM + " estimating, all regions",
                "**Estimators** " + EM + " takeoffs, pricing buildups, and bid packages "
                "to the Lead Estimator" + APOS + "s standard, including the Alberta "
                "estimator as that region opens. That seat need not be located in "
                "Alberta " + EM + " see Section 07.",
            ],
        ],
        col_widths_in=[1.85, 4.85],
    )

    label(doc, "Tiers 4 & 5 " + MIDDOT + " Field and technical execution " + EM + " identical in both regions")
    make_table(
        doc,
        ["Line", "Seats"],
        [
            [
                "Under the **Project Manager**",
                "**Lead Foreperson** " + EM + " site execution, crew direction, safety "
                "on the tools, crew time approval.\n"
                "**Controls Electrician** " + EM + " journeyperson. Mentors apprentices.\n"
                "**Apprentice** " + EM + " learning the trade toward a Red Seal ticket.",
            ],
            [
                "Under the **Senior Controls Technologist**",
                "**Controls Technologist** " + EM + " controls design and programming on "
                "assigned projects, to the documented standard. Works to the regional "
                "Project Manager on project scheduling and scope.",
            ],
        ],
        col_widths_in=[1.85, 4.85],
    )

    subsection(doc, "Service Technician " + EM + " a seat to be named in each region")
    body(
        doc,
        "Genesis does not yet have a dedicated Service Technician. The work is "
        "currently carried by controls electricians alongside their project work, and "
        "in Metro Vancouver a share of it still sits with the Regional Manager "
        "personally.",
    )
    body(
        doc,
        "**One person should be identified in each region.** A job description is "
        "ready, so the decision is about naming people rather than defining the role. "
        "This matters more than it looks: until a service technician is named and the "
        "site knowledge is written down, Genesis" + APOS + "s service delivery depends "
        "on individuals rather than on a function " + EM + " and the Regional Manager "
        "cannot fully step out of the service route.",
    )

    subsection(doc, "Two things worth noticing about this chart")
    bullet(
        doc,
        "**The regional lines are deliberately identical.** Same seats, same "
        "reporting, same standards " + EM + " so a practice proven in one region "
        "transfers to the other without translation, and Alberta inherits a tested "
        "structure rather than an invented one.",
    )
    bullet(
        doc,
        "**The Service & Warranty Lead is the single exception**, and that is "
        "intentional. Service revenue is being built and proven from one seat before "
        "it is replicated. The playbooks built there become the template for the "
        "Okanagan and for Alberta.",
    )
    spacer(doc)
    note(
        doc,
        "A note on the Service & Warranty Lead",
        [
            "This is the only seat at Genesis carrying a variable component tied to "
            "revenue it originates. The plan itself is handled under separate cover; "
            "what belongs here is the structural consequence " + EM + " **it is the "
            "one seat in the chart whose compensation does not follow the same shape "
            "as its peers**, and the leadership team will notice that before anyone "
            "explains it.",
            "How much of that structure to set out, and in which room, is carried as "
            "an open decision in Section 09.",
        ],
    )

    # =================== 03 ACCOUNTABILITY MAP =====================
    page_section(doc, "03", "Accountability map")
    body(
        doc,
        "One sentence per seat, one primary measure per seat. If two seats could "
        "claim the same sentence, the structure is not finished.",
    )
    spacer(doc)
    make_table(
        doc,
        ["Seat", "Single-point accountable for", "Reports to", "Direct reports", "Primary measure"],
        [
            [
                "**Trent**\nOwner / GM",
                "Firm direction, commercial policy, pricing, capital, brand, senior "
                "compensation, and net-new business development.",
                EM,
                "Derrick, Tanya, Lance, Trevor",
                "Revenue against the $10M milestone",
            ],
            [
                "**Derrick**\nRM " + EM + " Metro Van",
                "Metro Vancouver people, projects, service delivery, performance, and "
                "the trade bench.",
                "Trent",
                "Sr Controls Technologist, PM, Service & Warranty Lead",
                "Regional gross margin; WCB claim trend",
            ],
            [
                "**Tanya**\nOffice Manager",
                "That the numbers are right and the money moves " + EM + " receivables, "
                "payables, payroll, month-end close, statutory compliance, and HR "
                "administration across every region.",
                "Trent",
                "Admin bench as it forms",
                "Days-sales-outstanding",
            ],
            [
                "**Lance**\nRM " + EM + " Okanagan",
                "Okanagan people, projects, performance, and the trade bench. Plus "
                "firm-wide technical standards as Technical Lead.",
                "Trent",
                "Sr Controls Technologist, PM",
                "Regional gross margin; inbound-call volume trend",
            ],
            [
                "**Trevor**\nLead Estimator",
                "The margin Genesis commits to at bid time, and which opportunities "
                "the firm pursues. All regions, subject to the named-account carve-out "
                "below.",
                "Trent",
                "Estimators, all regions",
                "Margin-at-bid versus margin-at-close",
            ],
            [
                "**Nathan**\nService & Warranty Lead",
                "Service revenue Genesis is not yet capturing " + EM + " warranty "
                "conversion, existing-client expansion, and new service accounts.",
                "Derrick",
                "None at launch",
                "Service contracts signed",
            ],
            [
                "**Senior Controls Technologist**",
                "How a building behaves after handover, and how cleanly controls work "
                "travels from one project to the next.",
                "Regional Manager",
                "Controls Technologists in region",
                "Commissioning defect rate",
            ],
            [
                "**Project Manager**",
                "Each project from post-award kickoff to substantial completion "
                + EM + " schedule, hours efficiency, submittal quality, change pricing, "
                "and the client relationship.",
                "Regional Manager",
                "Lead Foreperson",
                "Hours efficiency vs estimate; submittal completeness",
            ],
            [
                "**Estimator**",
                "Priced bids produced to the Lead Estimator" + APOS + "s methodology and "
                "standards.",
                "Trevor",
                "None",
                "Bid response time; takeoff accuracy",
            ],
            [
                "**Controls Technologist**",
                "Controls design and programming on assigned projects, to the "
                "documented standard.",
                "Sr Controls Technologist",
                "None",
                "On-spec delivery; rework rate",
            ],
            [
                "**Lead Foreperson**",
                "Site execution, crew direction, safety on the tools, and crew time "
                "approval.",
                "Project Manager",
                "Electricians, apprentices",
                "Schedule adherence; safety incidents",
            ],
            [
                "**Controls Electrician**",
                "Trade execution on assigned crews. Mentors apprentices and signs off "
                "their trade hours.",
                "Lead Foreperson",
                "None",
                "Installation quality; rework",
            ],
            [
                "**Apprentice**",
                "Learning the trade and completing the apprenticeship.",
                "Lead Foreperson",
                "None",
                "Ticket progression; school completion",
            ],
        ],
        col_widths_in=[1.15, 2.2, 0.95, 1.2, 1.2],
    )

    spacer(doc)
    subsection(doc, "The named-account carve-out on estimating")
    body(
        doc,
        "The Lead Estimator is accountable for estimating in all regions. In practice "
        "a standing exception already runs: certain quoting profiles " + EM + " Bertram "
        "and Landmark among them " + EM + " route to Lance rather than sitting with "
        "Trevor. That arrangement predates this document and works; it is recorded "
        "here so it stops being an instruction Trent has to repeat.",
    )
    body(
        doc,
        "**The carve-out is by named account, not by volume.** Which accounts are on "
        "the list is a decision Trevor and Lance make together and confirm at the "
        "monthly bid-strategy review. Trevor remains accountable for the margin "
        "Genesis commits to on every bid, including those Lance prices.",
    )

    spacer(doc)
    subsection(doc, "Why the Lead Foreperson answers to two people")
    body(
        doc,
        "The Lead Foreperson reports to the **Project Manager for the work** " + EM + " "
        "which project, what schedule, what scope " + EM + " and to the **Regional "
        "Manager for the bench** " + EM + " who is on the crew, ticket progression, pay, "
        "and their annual review.",
    )
    body(
        doc,
        "That split exists because the work moves between projects but a career does "
        "not. A foreperson who changed managers every time a project ended would never "
        "have anyone accountable for developing them. The same shape already applies "
        "to the Controls Technologist, who takes technical direction from the Senior "
        "Controls Technologist and project direction from the Project Manager.",
    )

    # =================== 04 HOW WORK MOVES =========================
    page_section(doc, "04", "How work moves between seats")
    body(
        doc,
        "Accountability inside a seat is the straightforward half. These are the "
        "handoffs " + EM + " the places where two or more seats touch the same decision.",
    )

    subsection(doc, "What the four letters mean")
    body(
        doc,
        "Every process below assigns each seat one of four roles. The distinctions "
        "look small on paper and matter enormously in practice, so they are worth "
        "reading once properly.",
    )
    spacer(doc)
    make_table(
        doc,
        ["Letter", "What it means", "What it means for Trent specifically"],
        [
            [
                "**A**\nAccountable",
                "**One seat only.** The person who answers for the outcome, who "
                "decides when there is disagreement, and who cannot hand the answer to "
                "someone else. Being accountable is not the same as doing the work.",
                "Where Trent holds A, the decision genuinely stops with him " + EM + " "
                "and so does the consequence. It does not mean he does the work or "
                "attends every conversation. It means he is the one who says yes or no, "
                "and the one who carries it if it goes wrong. **Most of the A"
                + APOS + "s currently against his name are intended to move**, on the "
                "schedule in Section 06.",
            ],
            [
                "**R**\nResponsible",
                "**Does the work.** Can be more than one seat. The people who actually "
                "produce the thing, run the process, or carry out the decision once it "
                "is made.",
                "Where Trent is R alongside others, he is contributing effort " + EM + " "
                "not supervising it. On business development he is currently both A and "
                "R, which is the clearest signal in this document that the seat is "
                "carrying work that will eventually sit elsewhere.",
            ],
            [
                "**C**\nConsulted",
                "**Two-way, before the decision.** Their input is genuinely sought and "
                "they can expect to be heard. Being consulted is a real obligation on "
                "the accountable seat " + EM + " not a courtesy copy.",
                "Where Trent is C, he has a genuine say but the decision is not his. If "
                "he disagrees strongly, the route is a conversation with the accountable "
                "seat, not a reversal. **This is the row type that makes delegation "
                "real** " + EM + " a firm where the Owner" + APOS + "s C quietly "
                "functions as an A has not actually delegated anything.",
            ],
            [
                "**I**\nInformed",
                "**One-way, after the decision.** Told what was decided and why, in time "
                "to be useful, but not asked first.",
                "Where Trent is only I, the seat decides and tells him afterwards. That "
                "is the destination for most of the delegation register " + EM + " and "
                "the point at which a Regional Manager genuinely owns a profit and cost "
                "centre rather than administering one.",
            ],
        ],
        col_widths_in=[0.95, 2.6, 3.15],
    )

    spacer(doc)
    subsection(doc, "One reading note")
    body(
        doc,
        "Several rows show **A against both Lance and Derrick**. That is not two "
        "accountable seats for one decision " + EM + " **each is accountable within "
        "their own region**. Regional decisions are made regionally. Where a decision "
        "genuinely spans both regions, it moves up to Trent or is negotiated between "
        "them, and the row says so.",
    )

    doc.add_page_break()
    subsection(doc, "The processes that cross seats")
    raci_headers = [
        "Process", "Trent", "Derrick", "Tanya", "Lance", "Trevor",
        "Sr Ctrl Tech", "PM", "Svc & Wty",
    ]
    raci_rows = [
        ["Go / no-go on a bid", "C", "C", "", "C", "A", "C", "", ""],
        ["Bid pricing & methodology", "C", "I", "C", "I", "A", "C", "", ""],
        ["Regional capacity hold on a bid", "I", "A", "", "A", "C", "C", "C", ""],
        ["Post-award handoff", "", "R", "I", "R", "R", "C", "A", ""],
        ["Submittal package issuance", "", "I", "", "I", "I", "R", "A", ""],
        ["Bill of materials & procurement", "", "I", "C", "I", "I", "R", "A", ""],
        ["Change-order pricing after IFC", "", "I", "I", "I", "C", "", "A", ""],
        ["Controls standards & code review", "I", "C", "", "A", "C", "R", "I", ""],
        ["Platform / version upgrade", "C", "C", "C", "A", "I", "R", "", "I"],
        ["Crew assignment to a project", "", "A", "", "A", "", "", "R", ""],
        ["Trade hiring & ticket progression", "A", "R", "R", "R", "", "", "C", ""],
        ["Apprentice development", "", "A", "I", "A", "", "", "R", ""],
        ["Warranty " + ARROW + " service conversion", "I", "C", "C", "I", "", "I", "R", "A"],
        ["Service proposal & pricing", "C", "C", "C", "", "C", "C", "", "A"],
        ["Hiring " + EM + " posting to offer", "A", "R", "R", "R", "R", "C", "C", ""],
        ["Termination & discipline", "A", "C", "R", "C", "C", "C", "C", ""],
        ["Month-end close & financials", "C", "C", "A", "C", "I", "", "C", ""],
        ["Margin erosion / job-cost flag", "I", "A", "R", "A", "C", "", "R", ""],
        ["Jobsite safety " + EM + " regional", "I", "A", "R", "A", "", "", "R", ""],
        ["Cross-region resource borrowing", "I", "A", "", "A", "C", "C", "R", ""],
        ["Net-new business development", "A", "C", "", "C", "C", "", "", ""],
        ["Content production", "C", "C", "I", "", "", "", "", "A"],
        ["Publishing " + EM + " web & social", "C", "I", "A", "", "", "", "", "R"],
        ["Brand & marketing direction", "A", "I", "R", "I", "", "", "", "C"],
        ["Regional safety program", "C", "A", "C", "A", "", "", "R", ""],
    ]
    make_table(
        doc,
        raci_headers,
        raci_rows,
        col_widths_in=[2.3] + [0.55] * 8,
    )

    spacer(doc)
    note(
        doc,
        "Status of this grid",
        [
            "**The grid above is carried forward from v1 unchanged.** It is the "
            "working draft, not a confirmed register. Confirming it seat by seat is "
            "scheduled for **Day 2 of the Leadership Summit**, alongside the role "
            "charters each leader writes in their own words " + EM + " which is the "
            "right room for it, because the letters only hold if the people named in "
            "them agree out loud.",
            "Two qualifiers already confirmed, which the letters do not show on their "
            "own:",
            "**Bid pricing & methodology / Go " + EM + " no-go.** Trevor holds A for "
            "all regions, but named accounts route to Lance for pricing. See the "
            "carve-out in Section 03. Trevor keeps accountability for margin at bid "
            "regardless of who builds the number.",
            "**Net-new business development.** Trent currently holds both A and R. "
            "With the Service & Warranty Lead seat now filled, part of the R on "
            "service-side origination has already moved " + EM + " which is what the "
            "seat is for. The A has not moved, and Section 06 sets out the route.",
        ],
    )

    # ===================== 05 AUTHORITY ============================
    page_section(doc, "05", "Authority " + EM + " what each seat can commit")
    body(
        doc,
        "Authority is set out in **two separate tables**, because three different "
        "rights were previously described as if they were one. **Committing** creates "
        "an obligation " + EM + " a purchase order, a change order, a subcontractor. "
        "**Approving** confirms an invoice matches what was committed. **Disbursing** "
        "releases the payment.",
    )
    body(
        doc,
        "In a single ladder the Office Manager" + APOS + "s payment ceiling appeared to "
        "outrank a Regional Manager" + APOS + "s spending limit several times over, "
        "which is not what is happening. Separated, each reads correctly.",
    )

    subsection(doc, "Table A " + EM + " Commitment authority")
    label(doc, "What each seat can obligate Genesis to, without going further up.")
    make_table(
        doc,
        ["Decision", "Svc & Wty", "Project Mgr", "Regional Mgr", "Lead Estimator", "Above " + ARROW + " Trent"],
        [
            ["Client concession per incident", "$100", "$300", "$5,000", EM, "Over $5,000"],
            ["Materials and operational purchase", EM, "$10,000", "$15,000", EM, "Over $15,000"],
            ["Project tools", EM, "$1,000", "Within limit", EM, EM],
            ["Change order / service proposal", "$10,000", "$10,000", "$25,000+", EM, "Per document"],
            ["Bid submission", EM, EM, "capacity hold", "$1,500,000", "Above"],
            ["Contract execution on award", EM, EM, "$500,000", EM, "Over $500,000 " + EM + " co-signs"],
            ["Discount authority", "+5% on value", EM, EM, "5% of bid", "Above"],
        ],
        col_widths_in=[1.85, 0.95, 0.9, 0.95, 1.0, 1.05],
    )

    spacer(doc)
    subsection(doc, "Table B " + EM + " Approval and disbursement")
    label(doc, "Who confirms an obligation was properly incurred, and who releases the money.")
    make_table(
        doc,
        ["Decision", "Regional Manager", "Office Manager", "Trent"],
        [
            ["Invoice approval against a regional commitment", "Full, own region", "Verifies against commitment", EM],
            ["Payment release " + EM + " approved vendor, budgeted", EM, "Up to $100,000", "Over $100,000"],
            ["Payment release " + EM + " not budgeted", EM, "None", "All"],
            ["Treasury movement between accounts", EM, "Within standard limits", "Over $25,000 or cross-border"],
            ["Payroll and statutory remittance", EM, "Full, on statutory cadence", EM],
        ],
        col_widths_in=[2.4, 1.35, 1.5, 1.45],
    )

    spacer(doc)
    subsection(doc, "The sentence that explains Table B")
    body(
        doc,
        "The Office Manager" + APOS + "s authority is **derivative**. She can only "
        "release what someone else has already committed and budgeted " + EM + " which "
        "is why the figure for anything unbudgeted is nil, at any ceiling. Her limit "
        "has to be at least as large as the biggest routine commitment she will be "
        "asked to settle, which is the Owner" + APOS + "s rather than a Regional "
        "Manager" + APOS + "s. Above that limit, payment returns to Trent for release. "
        "**The ceiling therefore functions as a control on the Owner" + APOS + "s own "
        "spending, not as authority over it.**",
    )

    doc.add_page_break()
    subsection(doc, "Bidding and delivery " + EM + " two thresholds that need to agree")
    body(
        doc,
        "The Lead Estimator can submit a bid up to $1.5M. A Regional Manager can "
        "execute a contract up to $500,000. Read side by side that looks like a gap, "
        "and the dollar difference is not really the issue " + EM + " a bid is an offer, "
        "and a contract is acceptance, so the two numbers are measuring different acts.",
    )
    body(
        doc,
        "The real exposure is quieter: **a bid can be submitted for work the region has "
        "already said it cannot staff**, and the Regional Manager then carries the "
        "result on a scorecard they did not set. Two changes close it, and neither "
        "requires moving a number:",
    )
    bullet(
        doc,
        "**Bid and contract are named separately.** The Lead Estimator" + APOS + "s "
        "figure is authority to submit an offer. Executing a contract above the "
        "Regional Manager" + APOS + "s threshold routes to Trent for co-signature, in "
        "any region.",
    )
    bullet(
        doc,
        "**The Regional Manager gets a capacity hold.** On any bid above their own "
        "commitment threshold, the Regional Manager" + APOS + "s confirmation that the "
        "region can deliver it is required before the bid goes out. The Lead Estimator "
        "still owns price and go/no-go; the Regional Manager owns " + "“" + "can we "
        "build it." + "”",
    )
    spacer(doc)
    subsection(doc, "Where this conversation belongs")
    body(
        doc,
        "The capacity hold is not paperwork " + EM + " it is a standing item at the "
        "quarterly leadership meeting. **What is out there to bid, and what can we "
        "actually staff?** Trevor brings the forward pipeline, each Regional Manager "
        "brings their capacity picture, and the technologists bring engineering load. "
        "Exercising the hold in that room, rather than by email under a bid deadline, "
        "is the only way it works in practice.",
    )

    spacer(doc)
    note(
        doc,
        "Still to decide " + EM + " Section 05",
        [
            "**Three thresholds for the Senior Controls Technologist** are not yet set: "
            "operational purchases, software licence procurement, and engagement of "
            "external integration partners. The other seats have numbers; this one does "
            "not.",
            "**Vehicle and mileage treatment for the Office Manager and Lead "
            "Estimator.** Both roles require a licence and reliable transportation, and "
            "both commit to quarterly travel " + EM + " Trevor to Metro Vancouver and "
            "Alberta, Tanya to Metro Vancouver and to Alberta during launch. Neither "
            "compensation framework currently mentions a vehicle or mileage.",
            "**Lead Foreperson vehicle** " + EM + " company vehicle or paid mileage, "
            "depending on the crew and material-handling demands of the region.",
        ],
    )

    # ==================== 06 DELEGATION ============================
    page_section(doc, "06", "Delegation " + EM + " what moves next")
    body(
        doc,
        "Every authority table in this document ends the same way: above a certain "
        "point, the decision goes to Trent. That is correct for a firm at Genesis"
        + APOS + "s stage, and it is also the single biggest constraint on how fast the "
        "firm can grow. A decision that waits for one person is a decision that waits.",
    )
    body(
        doc,
        "This section sets out what moves off the Owner" + APOS + "s desk, to whom, and "
        "what has to be true before it moves. **The conditions are deliberately "
        "measurable and already tracked** " + EM + " nothing here requires a new report. "
        "Authority moves on evidence rather than on a date, which means a Regional "
        "Manager can see the path in front of them and does not have to negotiate for "
        "it each time.",
    )
    body(
        doc,
        "Both Regional Managers progress independently. Lance and Derrick may sit at "
        "different stages at the same time; progression is earned per region, not "
        "granted to the pair.",
    )

    subsection(doc, "The obstacle the Owner has already named")
    body(
        doc,
        "Worth stating plainly, because it is the thing most likely to stall this "
        "section. The constraint is not that the leadership team lacks capacity "
        "" + EM + " it is that when they reach capacity, the instinct is to report "
        "being full rather than to pass work down. Trevor is the clearest case; the "
        "same pattern shows in both Regional Managers to a lesser degree.",
    )
    body(
        doc,
        "Trent" + APOS + "s own account of why it happens is the useful one, because it "
        "is not an ego explanation: **it takes as long to explain how to do something "
        "properly as it takes to do it yourself** " + EM + " if that is measured once. "
        "Measured across eighty-five recurring tasks a day, it is the arithmetic that "
        "decides whether a leader scales or saturates.",
    )
    body(
        doc,
        "That has two consequences for this section. First, the stage gates below are "
        "not only about whether a Regional Manager can be trusted with a decision "
        + EM + " they are about whether they have built the bench underneath to absorb "
        "what they hand down. Second, **delegation has to be coached, not announced**. "
        "The weekly one-to-one is where that happens.",
    )

    subsection(doc, "The three stages")
    make_table(
        doc,
        ["Stage", "What it means"],
        [
            ["**Stage 1**\nRecommend", "The seat builds the case and brings a recommendation. Trent decides."],
            [
                "**Stage 2**\nDecide, having consulted",
                "The seat decides, but must talk to Trent before the decision takes "
                "effect. Consultation is required, not optional.",
            ],
            [
                "**Stage 3**\nDecide and inform",
                "The seat decides and tells Trent afterwards. They may consult if they "
                "want to; they are not required to.",
            ],
        ],
        col_widths_in=[1.7, 5.0],
    )
    spacer(doc)
    body(
        doc,
        "The move from Stage 2 to Stage 3 is the one that matters. At Stage 2, Trent "
        "can still say no. **Stage 3 is the point at which a Regional Manager genuinely "
        "owns a profit and cost centre** rather than administering one " + EM + " and "
        "that is the stated destination.",
    )

    doc.add_page_break()
    subsection(doc, "The delegation register")
    make_table(
        doc,
        ["Decision", "Today", "Next", "What has to be true first"],
        [
            [
                "Hiring trade and field staff, within approved headcount",
                "Stage 1", "Stage 2",
                "Role confirmation passed, **and** two consecutive quarters at or above "
                "the regional gross-margin target.",
            ],
            [
                "Regional headcount planning", "Stage 1", "Stage 2",
                "Same. The Regional Manager brings the annual plan as a recommendation "
                "rather than a question.",
            ],
            ["Discipline up to a final written warning", "Joint", "Stage 2", "Same."],
            [
                "Hiring trade and field staff " + EM + " full autonomy",
                "Stage 2", "Stage 3",
                "Four consecutive quarters at Stage 2 with no reversal, **and** the "
                "monthly regional P&L delivered on cadence for four consecutive quarters.",
            ],
            ["Regional headcount planning " + EM + " full autonomy", "Stage 2", "Stage 3", "Same."],
            [
                "Letting someone go " + EM + " trade and field",
                "Joint", "Stage 3",
                "Same. **Termination moves one full stage behind hiring, deliberately** "
                + EM + " a hiring mistake costs money, a termination mistake costs a "
                "claim and is carried by the person it happens to.",
            ],
            [
                "Hiring PMs, Senior Controls Technologists, Service Technicians",
                "Stage 1", "Stage 2",
                "Regional trade hiring already at Stage 3, and one full annual cycle "
                "with the Regional Manager" + APOS + "s own direct reports reviewed on "
                "cadence.",
            ],
            [
                "Net-new business development", "Trent", "Shared",
                "Each October review names which accounts, sectors, or relationships "
                "transfer to which Regional Manager for the coming year. Deliberately "
                "incremental " + EM + " this is a relationship transfer, not a switch.",
            ],
            [
                "Firm-wide technical standards", "Lance", "Technical Lead",
                "Lance holds this until someone can take it on. Formalising a dedicated "
                "Technical Lead seat is what keeps the arrangement from becoming "
                "permanent by default.",
            ],
        ],
        col_widths_in=[2.0, 0.7, 0.85, 3.15],
    )

    spacer(doc)
    subsection(doc, "One condition on all of it")
    body(
        doc,
        "If something goes badly wrong within a stage " + EM + " a legal claim, a "
        "WorkSafeBC order, two hires who do not work out inside a year, or two quarters "
        "below the margin target " + EM + " that authority returns to the previous stage "
        "until the next October review. That is a support mechanism, not a penalty: the "
        "point is that whoever holds a decision also has the backing to hold it. Any "
        "reversal is discussed in the weekly one-to-one within seven days, with Trent "
        "naming what support is being added alongside the change.",
    )

    spacer(doc)
    note(
        doc,
        "Still to decide " + EM + " Section 06",
        [
            "**Confirm the two triggers.** " + "“" + "Two consecutive quarters at "
            "gross-margin target" + "”" + " and " + "“" + "four consecutive "
            "quarters plus P&L on cadence" + "”" + " are proposed, not settled. "
            "They are deliberately demanding " + EM + " worth testing against what Trent "
            "actually wants to see before an authority moves.",
            "**Business development is the least defined line in the table.** The "
            "mechanism " + EM + " naming specific accounts or sectors at each October "
            "review " + EM + " needs a first pass to become real. Which relationships "
            "transfer first is a question only Trent can answer.",
            "**The Technical Lead seat has no target date.** Lance holds firm-wide "
            "technical standards on top of running a region. Naming when that seat gets "
            "created is what converts an interim arrangement into a plan.",
        ],
    )

    # ===================== 07 CAPACITY =============================
    page_section(doc, "07", "Capacity " + EM + " sequencing the hires")
    body(
        doc,
        "A won bid gives Genesis roughly **eighteen months before the onsite crew is "
        "needed**. That window is genuinely generous for field staffing, and "
        "misleadingly generous for everything else " + EM + " because the technologist "
        "is required at three points, and two of them land long before a single "
        "electrician mobilises.",
    )
    body(
        doc,
        "This is the practical reason technologist hiring has to lead field hiring, and "
        "it is worth having in front of the leadership team when capacity is being "
        "discussed, because the instinct in a construction business is to plan staffing "
        "against the site date.",
    )
    spacer(doc)
    make_table(
        doc,
        ["Phase", "Timing", "Seat that constrains", "What breaks if the seat is not there"],
        [
            [
                "Bid scoping", "Before award", "Senior Controls Technologist",
                "Sequence-of-operations scope and controls effort cannot be confirmed, "
                "so the bid is priced on assumption. Margin is lost before the job "
                "exists.",
            ],
            [
                "Go / no-go", "Before award", "Lead Estimator, with the regional capacity hold",
                "Genesis bids work it cannot deliver, or declines work it could have won.",
            ],
            [
                "Post-award handoff", "Award + 5 business days", "Project Manager",
                "Scope drifts between award and break-ground.",
            ],
            [
                "Technologist assigned, job book open, project walk",
                "Award + 10 business days", "Controls Technologist",
                "The whole downstream chain slips from the very start.",
            ],
            [
                "Submittal package", "Weeks after award", "Controls Technologist writes; PM signs out",
                "The general contractor" + APOS + "s schedule assumptions begin to fail, "
                "and Genesis is the visible cause.",
            ],
            [
                "Bill of materials " + ARROW + " procurement", "After submittal", "Controls Technologist",
                "**Long-lead items cannot be ordered.** No amount of crew fixes this.",
            ],
            [
                "Field rough-in", "Roughly 12" + EN + "18 months after award", "Lead Foreperson and crew",
                "Schedule slips at the visible end " + EM + " but only if everything "
                "upstream landed on time.",
            ],
            [
                "Startup and commissioning", "Project end", "Senior Controls Technologist and crew",
                "Handover slips, the warranty period starts late, and the window to "
                "convert the client to a service contract compresses.",
            ],
        ],
        col_widths_in=[1.5, 1.15, 1.5, 2.55],
    )

    spacer(doc)
    subsection(doc, "The rule that follows")
    body(
        doc,
        "**The technologist hiring decision is made at bid acceptance. The field hiring "
        "decision is made at roughly award plus six months.** Technologist capacity "
        "gates two things field capacity never does: whether Genesis can responsibly "
        "bid at all, and whether procurement can start. And the technologist is also "
        "the **slower hire** " + EM + " eight years of experience, Niagara and BACnet "
        "depth, and multiple controller families is a materially thinner pool than "
        "journeyperson electricians. Longer search, on a shorter runway.",
    )

    subsection(doc, "Two questions, two clocks")
    body(
        doc,
        "Both belong at the quarterly leadership meeting, asked in the same room but "
        "answered on different horizons:",
    )
    bullet(
        doc,
        "“" + "Can we bid this?" + "”" + " " + EM + " Trevor" + APOS + "s "
        "question. Answered by technologist capacity over the next one to two quarters.",
    )
    bullet(
        doc,
        "“" + "Can we build this?" + "”" + " " + EM + " the Regional Manager"
        + APOS + "s question. Answered by field capacity twelve to eighteen months out.",
    )
    body(
        doc,
        "Confusing the two is how a firm ends up with a crew standing by and no "
        "submittals " + EM + " or submittals finished and no crew.",
    )

    doc.add_page_break()
    subsection(doc, "Alberta " + EM + " the entry sequence")
    body(
        doc,
        "Alberta has been discussed as a destination for some time. The sequence is now "
        "settled enough to write down, and it differs from the instinct in two useful "
        "ways.",
    )
    spacer(doc)
    make_table(
        doc,
        ["Order", "Seat", "Where it sits", "Why this one first"],
        [
            [
                "**First**", "Estimator",
                "**Not necessarily Alberta.** Kelowna or Metro Vancouver is acceptable.",
                "Roughly 98% of the first year of Alberta work will be new "
                "construction, which requires no site visits. The seat can begin "
                "estimating Calgary jobs from an existing office on day one. Where a "
                "retrofit or a site walk does come up, it is a flight, not a hire.",
            ],
            [
                "**Second**", "Project Manager " + EM + " hybrid",
                "**Calgary.** Field and office split.",
                "Until there is a book of projects to manage, this seat is in the field "
                "overseeing the first job, then the second, then the third. It shifts "
                "to full-time office PM as crew hiring begins " + EM + " the same shape "
                "James ran during the Okanagan build-out.",
            ],
            [
                "**Then**", "Field crew",
                "**Calgary.**",
                "Lead Foreperson, controls electricians, apprentices " + EM + " on the "
                "same award-plus-six-months trigger as any other region.",
            ],
        ],
        col_widths_in=[0.7, 1.35, 1.55, 3.1],
    )

    spacer(doc)
    subsection(doc, "Two constraints that shape the sequence")
    bullet(
        doc,
        "**No solo satellite hires.** Genesis does not place a single employee in a "
        "city where it has no office. A person working alone from home five days a week "
        "is a satellite employee rather than part of the firm, and that is not how this "
        "company is built. **This rules out Edmonton** until Genesis decides to open "
        "there properly, and it is the reason the first Alberta estimator may well sit "
        "in an existing office instead.",
    )
    bullet(
        doc,
        "**The estimator pool is genuinely thin, and the search should not be rushed.** "
        "Open-market applicants have been flooring, general-contracting and concrete "
        "estimators " + EM + " not building controls. The route that has actually worked "
        "is the opposite one: **hire the trade knowledge and teach the estimating.** "
        "Douglas is the precedent " + EM + " fifteen years on the tools, large jobs at "
        "YVR, and only the estimating method left to learn. New estimating software "
        "narrows that gap further.",
    )

    spacer(doc)
    note(
        doc,
        "How the first Alberta estimator gets found",
        [
            "The search runs in order, and moves to the next step only if the one "
            "before it comes up empty. **There is no project awarded and no deadline "
            "attached** " + EM + " the cost of waiting is far lower than the cost of "
            "hiring someone partially qualified.",
            "**1. Internal referral.** The employee referral bonus has been raised to "
            "**$2,500**, which is a fraction of an agency fee and produces candidates "
            "who come vouched for by someone in the trade. Follow-up with the employees "
            "who have already put names forward.",
            "**2. Industry network, Metro Vancouver.** Charles has twenty-plus years in "
            "the industry and the deepest contact list on the team.",
            "**3. Post the role in Metro Vancouver.** Not Calgary " + EM + " because the "
            "seat does not need to be there, and because an office beats a spare room.",
            "**A note worth keeping in view:** at least one current employee has already "
            "raised his hand for a Calgary move, for housing and lifestyle reasons. "
            "Internal relocation is a live route into the Alberta field seats, not a "
            "theoretical one " + EM + " and an existing employee arrives already knowing "
            "how Genesis works.",
        ],
    )

    spacer(doc)
    note(
        doc,
        "Still to decide " + EM + " Section 07",
        [
            "**Name a Service Technician in each region.** The role is defined and the "
            "job description is ready. Until someone is named, service delivery rests on "
            "individuals rather than a function, and the Metro Vancouver Regional "
            "Manager cannot fully step out of the service route.",
            "**Confirm the eighteen-month window as a planning assumption.** It is drawn "
            "from how Genesis" + APOS + "s current projects have run. If it varies "
            "materially by project type or client, the hiring triggers above should vary "
            "with it.",
            "**Where the first Alberta estimator sits.** Location-flexible is the "
            "decision; which office is not yet made, and it interacts with which "
            "candidate surfaces.",
        ],
    )

    # ===================== 08 CADENCE ==============================
    page_section(doc, "08", "Operating cadence")
    body(
        doc,
        "The structure only works if the meetings actually happen. These are "
        "commitments built into the roles, not optional extras.",
    )
    spacer(doc)
    make_table(
        doc,
        ["Cadence", "Rhythm", "Owner", "Purpose"],
        [
            ["Owner one-to-ones", "Weekly, 45 min each", "Trent",
             "With Derrick, Tanya, Lance and Trevor separately. Agenda-driven."],
            ["Cross-regional sync", "Weekly, 30" + EN + "45 min", "Trent",
             "Trent with both Regional Managers. Shared standards, staff transfers, resource borrowing."],
            ["Cash-flow briefing", "Weekly, Monday, written", "Tanya",
             "Cash on hand, receivables aging, payables due, exceptions needing judgement."],
            ["Engineering sync", "Weekly, 30 min", "Sr Controls Technologist",
             "Active programming, sequence-of-operations review, integration milestones."],
            ["Estimating stand-up", "Weekly", "Trevor",
             "Bid status, blockers, judgement calls, knowledge transfer across regions."],
            ["Regional stand-up", "Daily or weekly by region", "Derrick " + MIDDOT + " Lance",
             "Crew assignment becomes a stand-up artifact rather than a series of individual calls."],
            ["Project schedule lock", "Weekly, Friday 11:00", "Project Manager",
             "Next week" + APOS + "s plan agreed and visible before the weekend."],
            ["Regional business review", "Monthly", "Derrick " + MIDDOT + " Lance",
             "Regional performance against the scorecard, presented to Trent."],
            ["Bid-strategy review", "Monthly", "Trevor",
             "Pipeline, win rate, margin at bid versus margin at close. Also where the "
             "named-account carve-out list is confirmed."],
            ["Month-end close", "Monthly, within 10 business days", "Tanya",
             "Financial pack including the regional view."],
            ["Service-revenue review", "Monthly", "Service & Warranty Lead",
             "Pipeline, win and loss patterns, market signals."],
            ["Engineering scorecard", "Monthly", "Sr Controls Technologist",
             "On-time and on-spec delivery, defect rate, bench development."],
            ["Quarterly leadership meeting", "Quarterly, 1" + EN + "2 days, Kelowna", "Trent",
             "Trent, both Regional Managers, the Office Manager and the Lead Estimator. "
             "Business review, **bid pipeline against capacity**, and the delegation register."],
            ["Development conversations", "Quarterly", "Every people-leader",
             "Career and development, held separately from project conversations."],
            ["Owner regional visits", "Every six weeks, min. 2 days", "Trent",
             "Leadership presence in the region that is not head office."],
            ["Annual review", "**October**, complete by the 31st", "Every manager",
             "Full scorecard. Every seat at Genesis, on one clock."],
            ["Mid-year touch", "**April**, informal", "Every manager",
             "Course correction. No scorecard."],
        ],
        col_widths_in=[1.5, 1.45, 1.25, 2.5],
    )

    spacer(doc)
    subsection(doc, "The first quarterly leadership meeting is the Leadership Summit")
    body(
        doc,
        "**1" + EN + "2 October 2026, Kelowna.** Two full days, with dinner between "
        "them. It is the first time this leadership team sits in a room as a leadership "
        "team rather than as four people who each report to Trent, and it is where the "
        "cadence above stops being a table and starts being a calendar.",
    )
    body(
        doc,
        "Four things in this document are scheduled to close there:",
    )
    bullet(
        doc,
        "**The seats are commissioned out loud.** Trent names each leadership seat, its "
        "accountability, and what he is handing over. Nathan" + APOS + "s move into the "
        "Service & Warranty Lead seat is introduced on Day 1.",
    )
    bullet(
        doc,
        "**Each leader writes their own role charter.** In their own words, after four "
        "to eight weeks in the seat " + EM + " what the job is, what needs to pass to "
        "someone else, what the measures are. Comparing that against Section 03 is the "
        "fastest way to find where this document and reality disagree.",
    )
    bullet(
        doc,
        "**The Section 04 grid is confirmed live.** Directly off the role charters. "
        "This is where " + "“" + "you are accountable for this, so you need to make "
        "someone else responsible for it" + "”" + " becomes a concrete "
        "conversation rather than a principle.",
    )
    bullet(
        doc,
        "**90-day commitments are spoken, not written.** Each leader commits aloud to "
        "Trent and to each other. The next quarterly meeting opens against them.",
    )
    body(
        doc,
        "Day 2 also carries the Working Genius session and a financial-literacy block "
        "" + EM + " how the business makes money, and what the targets and KPIs behind "
        "that actually are.",
    )

    spacer(doc)
    subsection(doc, "What this asks of the Owner")
    body(
        doc,
        "Four weekly one-to-ones plus the cross-regional sync is roughly **three hours "
        "and forty minutes a week** of fixed, recurring time " + EM + " before six "
        "monthly reviews, the six-weekly regional visits, and the quarterly cycle.",
    )
    body(
        doc,
        "That is a real commitment and it is deliberately written into the roles rather "
        "than left to goodwill. It is also the honest test of whether this structure is "
        "workable: the cadence is what makes delegation safe, because it is where the "
        "Owner stays close enough to let go.",
    )

    # ================== 09 OPEN DECISIONS ==========================
    page_section(doc, "09", "Open decisions, in one place")
    body(
        doc,
        "Everything in this document is settled apart from the following. None of it "
        "blocks the structure; all of it needs an answer before the role documents can "
        "be finalised.",
    )
    spacer(doc)
    make_table(
        doc,
        ["Decision", "Section", "What is needed"],
        [
            [
                "Confirm the Section 04 grid",
                "04",
                "**New.** The grid is carried forward from v1 and has not been "
                "confirmed with the people named in it. Scheduled for Day 2 of the "
                "Leadership Summit, worked live off the role charters.",
            ],
            [
                "Name a Service Technician in each region",
                "02, 07",
                "The role is defined and the job description is ready. The work is "
                "currently carried by controls electricians alongside project work. One "
                "person named per region turns service delivery from a set of "
                "individuals into a function.",
            ],
            [
                "How much of the commission structure to share",
                "02, 08",
                "**New.** The Service & Warranty Lead is the only commissioned seat at "
                "Genesis. The leadership team will work that out on its own and ask "
                + "“" + "why him and not me" + "”" + " " + EM + " so the "
                "answer should be decided before the Summit rather than improvised in "
                "the room. The DPSP and group RSP are the existing mechanism for "
                "sharing a good year with the management team, and are the natural "
                "counterweight in that conversation.",
            ],
            [
                "Where the first Alberta estimator sits",
                "07",
                "**New.** Location-flexible is decided; the office is not. Interacts "
                "with which candidate surfaces, and with the sequenced search "
                "(referral " + ARROW + " Metro Vancouver network " + ARROW + " posted "
                "role).",
            ],
            [
                "Senior Controls Technologist thresholds",
                "05",
                "Three numbers unset: operational purchases, software licence "
                "procurement, and external integration-partner engagement.",
            ],
            [
                "Vehicle and mileage " + EM + " Office Manager and Lead Estimator",
                "05",
                "Both roles travel quarterly and both require a licence and "
                "transportation, but neither compensation framework mentions a vehicle "
                "or mileage.",
            ],
            [
                "Lead Foreperson vehicle",
                "05",
                "Company vehicle or paid mileage, depending on the crew and "
                "material-handling demands of the region.",
            ],
            [
                "Confirm the delegation triggers",
                "06",
                "Two quarters at margin target for Stage 2, four quarters plus P&L on "
                "cadence for Stage 3. Proposed rather than settled, and deliberately "
                "demanding.",
            ],
            [
                "First business-development transfer",
                "06",
                "Which accounts, sectors, or relationships move to which Regional "
                "Manager first. The mechanism exists; the first pass needs Trent.",
            ],
            [
                "Target date for the Technical Lead seat",
                "06",
                "Lance holds firm-wide technical standards on top of running a region. "
                "A date converts an interim arrangement into a plan.",
            ],
            [
                "Confirm the 18-month planning window",
                "07",
                "Drawn from how current projects have run. If it varies by project type "
                "or client, the hiring triggers should vary with it.",
            ],
        ],
        col_widths_in=[1.8, 0.7, 4.2],
    )

    spacer(doc)
    subsection(doc, "What happens next")
    bullet(
        doc,
        "**Settle the open decisions above** " + EM + " most are short conversations; "
        "the numbers are the only hard blockers. Four of them are scheduled to close at "
        "the Summit.",
    )
    bullet(
        doc,
        "**Finalise the role documents** against this structure, so all of them say the "
        "same thing " + EM + " including the seat rename applied in this version.",
    )
    bullet(
        doc,
        "**Confirm the Section 04 grid at the Summit**, worked live off the role "
        "charters, and reissue this document as v3 with the confirmed register.",
    )
    bullet(
        doc,
        "**Book the cadence** as standing calendar entries, in the room on Day 2. A "
        "rhythm that is not in the calendar is an intention.",
    )
    bullet(
        doc,
        "**Name the Service Technicians**, and begin the site-knowledge handover in "
        "Metro Vancouver.",
    )
    bullet(
        doc,
        "**Position Agreements** for each seat, written against this structure " + EM
        + " the signed counterpart to the job descriptions.",
    )

    spacer(doc)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(
        "JIRAH Growth Partners  " + MIDDOT + "  Prepared for Genesis Building Controls Ltd.\n"
        "Organizational Architecture  " + MIDDOT + "  v2  " + MIDDOT + "  29 September 2026"
    )
    r.italic = True
    r.font.name = FONT
    r.font.size = Pt(9)
    r.font.color.rgb = MUTED

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    print(f"Wrote: {OUT_PATH}")


if __name__ == "__main__":
    build()
