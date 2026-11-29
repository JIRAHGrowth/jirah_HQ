"""
Rewrite the CADENCE & SUPPORT COMMITMENTS section of every Genesis Job
Description against Operating Cadence v3 (post-summit), in place in
07 - Deliverables/Final/Job Descriptions/.

What it does, per file:

  1. Backs up the pre-change Final set once, to
     Drafts/Draft JDs/_pre-cadence-v3-2026-09-30/.
  2. Locates the cadence heading (either "CADENCE & SUPPORT COMMITMENTS" or
     "OWNER CADENCE & SUPPORT COMMITMENTS") and walks to the next 12pt-bold
     heading.
  3. KEEPS: the seat-specific lead paragraph(s); any bullet whose prefix is
     listed in PRESERVE (non-meeting commitments like trade-hours sign-off,
     protected IT time, the remote-seat Kelowna visits); and the "Standing
     first question" bullet, which is the Genesis cultural primitive and is
     worded per seat.
  4. REPLACES every other bullet with the seat's v3 meeting set.
  5. Applies the Genesis footer (which now carries the 1" footer distance) and
     asks Word to refresh fields on open. Header stamp is left untouched.
  6. Runs a QA pass over every output and prints a per-file report. The
     script exits non-zero if any QA check fails.

Governing rule for seats that have no sheet of their own in Cadence v3
(Controls Technologist, Journeyperson, Apprentice, Estimator, Service
Technician, Technical & Engineering Lead, IT Lead): v3 governs where it
speaks; where it is silent, the existing bullet stands. IT Lead is untouched
on content for that reason and only picks up the footer rule.

Deliberate decisions, all reported in the console output:

  - "Quarterly development conversation" becomes twice a year everywhere.
    Decided at the summit (Day 2 PM 3:39).
  - An informal mid-year touch is added everywhere. This does NOT reverse the
    30 Sep "October-only reviews" normalization: what was retired was an
    April review mid-point. The summit's mid-year touch is explicitly not a
    review and not a scorecard (Trent, Day 2 PM 7:02). The "Review cadence:
    annual review in October." line in every PERFORMANCE REVIEW section is
    left exactly as it is.
  - Friday 11:00 AM stays as the schedule-publish deadline (it is also a
    Success Metric in the PM JD). The Thursday stand-up is added as the input.
  - Post-award timing is written as "once the project team is named" rather
    than a number, because the room said two weeks and the PM JD's Success
    Metric says five business days. That conflict is left for Joshua.
  - Three existing meeting bullets have no counterpart in v3 and are dropped:
    Lead Estimator "Standing technologist sync", Senior Controls Technologist
    "Quarterly leadership review", Service & Warranty Lead "Quarterly
    strategic review". Listed in the report.
  - Technical & Engineering Lead now reports to the Owner on activation (Day 2
    PM 0:31), so its 1:1 and standing-first-question lines say Owner.

Typography follows the locked Genesis conventions: en-dash only, straight
apostrophes, curly double quotes.

Run:  python scripts/update_genesis_jd_cadence.py
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.shared import Pt, Inches
from docx.text.paragraph import Paragraph

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    BODY_PT, add_runs, genesis_footer, force_field_update, FOOTER_DISTANCE,
)

DELIV = ACTIVE_CLIENTS / "Genesis Systems" / "07 - Deliverables"
JD_DIR = DELIV / "Final" / "Job Descriptions"
BACKUP_DIR = DELIV / "Drafts" / "Draft JDs" / "_pre-cadence-v3-2026-09-30"
for _p in (JD_DIR, BACKUP_DIR):
    assert_no_legacy_segment(_p)

EN = "–"
LDQ, RDQ = "“", "”"
APOS = "'"

HEADINGS = ("CADENCE & SUPPORT COMMITMENTS",
            "OWNER CADENCE & SUPPORT COMMITMENTS")


# ---------------------------------------------------------- shared wording

def b(title, rest):
    """One cadence bullet: bold title, en-dash, plain description."""
    return "**" + title + "** " + EN + " " + rest


QUARTERLY_LEADERSHIP = b(
    "Quarterly leadership meeting",
    "full senior operational leadership team (both Regional Managers, Lead "
    "Estimator, Office Manager, Owner). Business review, bid pipeline against "
    "capacity, the delegation register, and ninety-day commitments. In person "
    "at least twice a year; virtual acceptable otherwise.",
)
ANNUAL_SUMMIT = b(
    "Annual leadership summit",
    "two days, in person. Identity, structure, money, mandates, and "
    "ninety-day commitments.",
)
BID_STRATEGY_ATTEND = b(
    "Monthly bid-strategy review",
    "attends. Lead Estimator presents pipeline against capacity, margin at "
    "bid versus margin at close, and which contractors to qualify or decline.",
)
RM_PM_REVIEW_LEAD = b(
    "Monthly Regional Manager and Project Manager review",
    "Regional Manager leads; Project Managers and the Senior Controls "
    "Technologist attend. Prior month closed out and next month set up. Pod "
    "selection, regional workload, and dollars rather than bodies. Feeds "
    "progress billing.",
)
SCT_MEETING = b(
    "Monthly Senior Controls Technologist meeting",
    "both Regional Managers with both Senior Controls Technologists, across "
    "offices. Agenda required. Exists to stop surprises and terminology "
    "misunderstandings between offices.",
)
ENG_SYNC = b(
    "Weekly engineering sync",
    "Regional Manager + Senior Controls Technologist + Controls "
    "Technologists, 30 minutes. Active project programming, "
    "sequence-of-operations review, integration milestones.",
)


def dev_conv(with_whom, rest="career direction, role change, leadership "
                              "aspiration. Held separately from any project "
                              "conversation."):
    # Full stop after the counterpart, not a second en-dash: one dash per
    # bullet, matching every other line in the pack.
    return b("Development conversation, twice a year",
             "with " + with_whom + ". " + rest[0].upper() + rest[1:])


def mid_year(with_whom):
    return b("Informal mid-year touch",
             "with " + with_whom + ". How the job is going, what is working, "
             "and what can be unlocked. Not a scorecard and not a career "
             "conversation.")


def annual_review(leader=False):
    if leader:
        return b("Annual review in October",
                 "every direct report, against the full Success Metrics "
                 "scorecard.")
    return b("Annual review in October",
             "against the full Success Metrics scorecard.")


# ------------------------------------------------------------ per-seat sets

def rm_common(region, other_region):
    return [
        b("Weekly 1:1 with the Owner",
          "45 minutes, recurring, agenda-driven."),
        b("Weekly cross-regional sync",
          "Owner + Regional Manager " + EN + " " + region + " + Regional "
          "Manager " + EN + " " + other_region + ", 30" + EN + "45 minutes, "
          "recurring. Shared standards, staff transfers, resource borrowing."),
    ]


RM_METRO = rm_common("Metro Vancouver", "Okanagan") + [
    b("Weekly regional stand-up (Thursday)",
      "Regional Manager leads; Project Managers in region attend. Next week "
      "only: crew and pod assignment for the coming week. Kept short "
      "deliberately."),
    b("Weekly 1:1 with each Project Manager",
      "scorecard-anchored. The place a Project Manager hands up a problem "
      "rather than absorbing it."),
    ENG_SYNC,
    RM_PM_REVIEW_LEAD,
    SCT_MEETING,
    b("Monthly engineering scorecard",
      "on-time and on-spec delivery, defect rate, bench development. Owned by "
      "the Regional Manager, who manages performance; the dotted line to the "
      "Regional Manager " + EN + " Okanagan covers technical standards only. "
      "Moves to the Technical & Engineering Lead once that seat is filled."),
    BID_STRATEGY_ATTEND,
    b("Monthly service and warranty review",
      "primary consult to the Service & Warranty Lead; Owner informed. "
      "Service pipeline, contracts signed, win and loss patterns, and "
      "recurring warranty calls."),
    b("Every-six-week Owner visits to Metro Vancouver",
      "minimum two full days onsite per visit."),
    b("Quarterly regional review",
      "Regional Manager presents Metro Vancouver project performance to the "
      "Owner and Office Manager: invoiced revenue, labour and material cost "
      "by project, margin. Project-level first; office profit and loss once "
      "the data supports it."),
    QUARTERLY_LEADERSHIP,
    dev_conv("each direct report"),
    mid_year("each direct report"),
    annual_review(leader=True),
    ANNUAL_SUMMIT,
]

RM_OKANAGAN = rm_common("Okanagan", "Metro Vancouver") + [
    b("Weekly regional stand-up (Thursday)",
      "Regional Manager leads; both Project Managers and the Service & "
      "Warranty Lead attend. Next week only: crew and pod assignment for the "
      "coming week. Kept short deliberately."),
    b("Weekly 1:1 with each Project Manager",
      "scorecard-anchored. The place a Project Manager hands up a problem "
      "rather than absorbing it."),
    ENG_SYNC,
    RM_PM_REVIEW_LEAD,
    b("Monthly Senior Controls Technologist meeting",
      "both Regional Managers with both Senior Controls Technologists, across "
      "offices. Agenda required. The Regional Manager " + EN + " Okanagan "
      "also carries the interim Technical & Engineering Lead function until "
      "that seat is filled."),
    b("Monthly engineering scorecard",
      "on-time and on-spec delivery, defect rate, bench development, for the "
      "Okanagan. Moves to the Technical & Engineering Lead once that seat is "
      "filled."),
    BID_STRATEGY_ATTEND,
    b("Quarterly regional review",
      "Regional Manager presents Okanagan project performance to the Owner "
      "and Office Manager: invoiced revenue, labour and material cost by "
      "project, margin. Project-level first; office profit and loss once the "
      "data supports it."),
    QUARTERLY_LEADERSHIP,
    dev_conv("each direct report"),
    mid_year("each direct report"),
    annual_review(leader=True),
    ANNUAL_SUMMIT,
]

LEAD_ESTIMATOR = [
    b("Weekly 1:1 with the Owner",
      "45 minutes, recurring, agenda-driven. Active bids, go / no-go calls, "
      "pricing judgment, estimator-team development."),
    b("Weekly estimating stand-up",
      "Lead Estimator leads; all Genesis estimators. Bid status, blockers, "
      "judgment calls, and knowledge transfer across regions."),
    b("Post-award pod assignment",
      "the project team is named within two weeks of award, or sooner. The "
      "Lead Estimator hands scope to the Project Manager and Regional "
      "Manager; the Office Manager then opens the project and emails the job "
      "number naming the team."),
    b("Monthly bid-strategy review",
      "Lead Estimator leads; both Regional Managers and the Office Manager "
      "attend, the Owner as needed. Pipeline against capacity, margin at bid "
      "versus margin at close, and which contractors to qualify or decline."),
    QUARTERLY_LEADERSHIP,
    dev_conv("each estimator",
             "progression on the estimating ladder, certification path, and "
             "breadth across project types."),
    mid_year("each estimator"),
    annual_review(leader=True),
    ANNUAL_SUMMIT,
]

OFFICE_MANAGER = [
    b("Weekly 1:1 with the Owner",
      "45 minutes, recurring, agenda-driven. Cash position, receivables "
      "trend, payroll and compliance cadence, staffing administration."),
    b("Weekly receivables and payables update",
      "written, to the Owner. Cash on hand, receivables aging, payables due, "
      "and anything needing judgement. Flags an account before it reaches "
      "net 60."),
    b("Monthly progress billing",
      "receives each Project Manager" + APOS + "s report by the 10th and "
      "bills from it by the 15th. The 20th is the absolute latest."),
    b("Monthly close and financial pack",
      "delivered to the Owner, including the regional view. A draft is "
      "acceptable; the prior month may not be fully captured, because "
      "credit-card statements arrive mid-month following."),
    BID_STRATEGY_ATTEND,
    b("Monthly Regional Manager and Project Manager review",
      "receives what it produces for progress billing."),
    b("Post-award project opening",
      "on each award, once the team is named: opens the project and emails "
      "the job number naming the Project Manager, Senior Controls "
      "Technologist, and Lead Foreperson."),
    b("Quarterly regional reviews",
      "attends both."),
    b("Quarterly leadership meeting",
      "full senior operational leadership team (both Regional Managers, Lead "
      "Estimator, Office Manager, Owner). Business review, bid pipeline "
      "against capacity, the delegation register, and ninety-day "
      "commitments. In person at least twice a year; virtual acceptable "
      "otherwise. The back-office section of the review is authored by the "
      "Office Manager."),
    b("Vacation calendar",
      "maintains the single company calendar and records approved time. Does "
      "not approve it; approval sits with the Regional Managers and the "
      "Owner."),
    ANNUAL_SUMMIT,
]

PROJECT_MANAGER = [
    b("Weekly regional stand-up (Thursday)",
      "attends. Next week" + APOS + "s schedule and crew, pod assignment for "
      "the coming week."),
    b("Weekly project schedule, published by Friday 11:00 AM",
      "Project Manager produces it; the Lead Foreperson, crew, and Regional "
      "Manager work from it. Thursday" + APOS + "s decisions written down "
      "and visible before the weekend, every week."),
    b("Weekly 1:1 with the Regional Manager",
      "45 minutes, recurring, agenda-driven, scorecard-anchored. Pod health, "
      "project status, hours against estimate, blockers, crew and capacity. "
      "Hand problems up rather than absorbing them."),
    b("Weekly 1:1 with the Lead Foreperson",
      "30 minutes, recurring. Schedule, site execution, safety, crew, what "
      "is coming."),
    b("Monthly progress billing and reporting",
      "Project Manager produces it: labour hours and material consumed "
      "against estimate, forecast to month end. Report to the Office Manager "
      "by the 10th; billing goes out by the 15th. The Regional Manager stays "
      "accountable for margin."),
    b("Monthly Regional Manager and Project Manager review",
      "attends. Prior month closed out, next month set up, pods and "
      "workload."),
    b("Post-award handoff",
      "once the project team is named, the Project Manager owns and "
      "schedules the handoff: takes scope from the Lead Estimator with the "
      "Regional Manager, then directs the Lead Foreperson."),
    dev_conv("the Regional Manager",
             "career, capacity, and the portfolio conversation. Separate from "
             "any project conversation."),
    mid_year("the Regional Manager"),
    annual_review(),
]

SENIOR_CT = [
    b("Weekly 1:1 with the Regional Manager",
      "45 minutes, recurring, agenda-driven. Active project controls work, "
      "blockers, standards, bench development."),
    ENG_SYNC,
    b("Monthly Senior Controls Technologist meeting",
      "both Regional Managers and both Senior Controls Technologists, across "
      "offices. Agenda circulated in advance. Exists to stop surprises and "
      "terminology misunderstandings between offices."),
    b("Monthly engineering scorecard",
      "reviewed with the Regional Manager: on-time and on-spec delivery, "
      "commissioning defect rate, bench development."),
    b("Monthly Regional Manager and Project Manager review",
      "attends."),
    b("Post-award pod assignment",
      "joins once scope is defined, so programming is planned from the start "
      "rather than discovered at commissioning."),
    dev_conv("the Regional Manager"),
    mid_year("the Regional Manager"),
    annual_review(),
]

CONTROLS_TECH = [
    b("Weekly 1:1 with the Senior Controls Technologist",
      "30 minutes, recurring, agenda-driven. Active project work, blockers, "
      "code-review feedback."),
    ENG_SYNC,
    b("Project check-in with the assigned Project Manager(s)",
      "cadence calibrated to project rhythm; standing check-in for delivery, "
      "scheduling, and site coordination."),
    dev_conv("the Senior Controls Technologist",
             "progression on the technical ladder, certification path, "
             "project-type breadth."),
    mid_year("the Senior Controls Technologist"),
    annual_review(),
]

LEAD_FOREPERSON = [
    b("Daily crew start",
      "toolbox meeting run, day" + APOS + "s plan given, safety topic "
      "covered."),
    b("Weekly 1:1 with the Project Manager",
      "30 minutes, recurring. Schedule, blockers, crew, and what is coming. "
      "The Regional Manager may attend."),
    b("Weekly project schedule",
      "received from the Project Manager by Friday 11:00 AM; the crew works "
      "from it. Never start a Monday without knowing what it holds."),
    dev_conv("the Regional Manager",
             "career, tickets, and what you need. Separate from any project "
             "conversation. The bench is the Regional Manager" + APOS + "s "
             "accountability."),
    mid_year("the Regional Manager"),
    annual_review(),
]

JOURNEYPERSON = [
    b("Daily toolbox meeting",
      "day" + APOS + "s plan, hazards, safety topic."),
    b("Weekly schedule",
      "next week" + APOS + "s plan is published by the Project Manager by "
      "Friday 11:00 AM. You should never start a Monday without knowing what "
      "it holds."),
    dev_conv("the Lead Foreperson",
             "tickets, skills, what you want next."),
    mid_year("the Lead Foreperson"),
    annual_review(),
]

APPRENTICE = [
    b("Daily toolbox meeting",
      "the day" + APOS + "s plan, hazards, and a safety topic before work "
      "starts."),
    dev_conv("your Project Manager",
             "hours to date, skills you have not yet been exposed to, school "
             "timing, and what you want next."),
    mid_year("your Project Manager"),
    annual_review(),
]

ESTIMATOR = [
    b("Weekly 1:1 with the Lead Estimator",
      "30 minutes, recurring, agenda-driven. Active bids, pricing judgment "
      "calls, blockers, development."),
    b("Weekly estimating stand-up",
      "all Genesis estimators with the Lead Estimator. Bid status, blockers, "
      "judgment calls, and knowledge transfer across regions."),
    b("Monthly market review",
      "Estimator presents the regional pipeline, competitor pricing signals, "
      "and consulting-engineer intelligence to the Lead Estimator; feeds the "
      "monthly bid-strategy review."),
    dev_conv("the Lead Estimator",
             "progression on the estimating ladder, certification path, and "
             "breadth across project types."),
    mid_year("the Lead Estimator"),
    annual_review(),
]

SERVICE_TECH = [
    b("Weekly 1:1 with the Project Manager",
      "30 minutes, recurring. Open calls, site issues, capacity, what is "
      "coming."),
    b("Bi-weekly coordination with the Service & Warranty Lead",
      "booked work, capacity for sold work, and field intelligence going the "
      "other way."),
    b("Monthly service and warranty review",
      "Service & Warranty Lead leads; Regional Manager " + EN + " Metro "
      "Vancouver is the primary consult. Service pipeline, contracts signed, "
      "win and loss patterns, and recurring warranty calls that may point to "
      "a supplier or site issue."),
    dev_conv("the Project Manager",
             "tickets, certifications, and what you want next. Separate from "
             "any service-call conversation."),
    mid_year("the Project Manager"),
    annual_review(),
]

SERVICE_WARRANTY_LEAD = [
    b("Weekly 1:1 with the Regional Manager " + EN + " Metro Vancouver",
      "45 minutes, recurring. Pipeline review, blockers, deal-specific "
      "judgment calls."),
    b("Weekly regional stand-up (Thursday)",
      "attends the Okanagan stand-up with the Project Managers. Next week "
      "only."),
    b("Monthly service and warranty review",
      "Service & Warranty Lead leads. Regional Manager " + EN + " Metro "
      "Vancouver is the primary consult; Owner informed. Service pipeline, "
      "contracts signed, win and loss patterns, and recurring warranty calls "
      "that may point to a supplier or site issue."),
    dev_conv("the Regional Manager " + EN + " Metro Vancouver"),
    mid_year("the Regional Manager " + EN + " Metro Vancouver"),
    annual_review(),
]

TE_LEAD = [
    b("Weekly 1:1 with the Owner",
      "45 minutes, recurring, agenda-driven. On activation the seat sits at "
      "Tier 2 and reports to the Owner. Function health, delegation state, "
      "bench, blockers."),
    b("Weekly 1:1 with each Senior Controls Technologist",
      "45 minutes. Active complex work, standards, bench development, "
      "escalations."),
    b("Monthly Senior Controls Technologist meeting",
      "leads it on activation, with both Regional Managers and both Senior "
      "Controls Technologists, across offices. Agenda required."),
    b("Monthly engineering scorecard",
      "owns it on activation; function performance presented to the "
      "Regional Managers and the Owner. Named drift, not just numbers."),
    b("Quarterly leadership meeting",
      "on activation, joins the senior operational leadership team as the "
      "engineering voice."),
    b("Annual engineering capability review with the Owner",
      "bench depth, platform roadmap, capital tooling, certification plan, "
      "and the engineering hiring plan."),
    dev_conv("each direct report"),
    mid_year("each direct report"),
    annual_review(leader=True),
]


# ------------------------------------------------------------- file plan

CADENCE = {
    "Regional-Manager-Metro-Vancouver.docx": RM_METRO,
    "Regional-Manager-Okanagan.docx": RM_OKANAGAN,
    "Lead Estimator.docx": LEAD_ESTIMATOR,
    "Office-Manager.docx": OFFICE_MANAGER,
    "Project-Manager.docx": PROJECT_MANAGER,
    "Senior-Controls-Technologist.docx": SENIOR_CT,
    "Controls-Technologist.docx": CONTROLS_TECH,
    "Lead-Foreperson.docx": LEAD_FOREPERSON,
    "Controls-Electrician-Journeyperson.docx": JOURNEYPERSON,
    "Controls-Electrician-Apprentice.docx": APPRENTICE,
    "Estimator.docx": ESTIMATOR,
    "Service-Technician.docx": SERVICE_TECH,
    "Service-Warranty-Lead.docx": SERVICE_WARRANTY_LEAD,
    "Technical-Engineering-Lead.docx": TE_LEAD,
}

# Non-meeting commitments kept verbatim, matched on prefix.
PRESERVE = {
    "Controls-Electrician-Apprentice.docx": [
        "Trade hours signed off", "School terms planned",
    ],
    "Estimator.docx": ["Remote seats:"],
    "Regional-Manager-Okanagan.docx": ["Owner's redirection commitment"],
}

# Cadence v3 is silent on these seats; content untouched, footer rule only.
FOOTER_ONLY = ["IT-Lead.docx"]

# Not a JD: LinkedIn posting copy, no cadence section. Left alone entirely.
SKIP = ["Estimator-Alberta-Remote-LinkedIn.docx"]

# Existing meeting bullets that have no v3 counterpart and are therefore
# dropped. Reported so Joshua can push them back into v3 if he wants them.
DROPPED = {
    "Lead Estimator.docx": ["Standing technologist sync"],
    "Senior-Controls-Technologist.docx": ["Quarterly leadership review"],
    "Service-Warranty-Lead.docx": ["Quarterly strategic review"],
}

# Standing-first-question edits, where the reporting line changed.
SFQ_FIX = {
    "Technical-Engineering-Lead.docx": [
        ("The Regional Manager asks it", "The Owner asks it"),
    ],
}


# --------------------------------------------------------------- helpers

def is_heading(p):
    runs = [r for r in p.runs if r.text.strip()]
    return bool(runs) and all(r.font.size == Pt(12) and r.bold for r in runs)


def find_cadence_heading(doc):
    for p in doc.paragraphs:
        if p.text.strip().upper() in HEADINGS:
            return p
    return None


def section_paras(doc, heading):
    """Paragraphs after `heading` up to (not including) the next heading."""
    out = []
    started = False
    for p in doc.paragraphs:
        if p._p is heading._p:
            started = True
            continue
        if not started:
            continue
        if is_heading(p):
            break
        out.append(p)
    return out


def insert_after(anchor, text, style=None, justify=False):
    new_p = OxmlElement("w:p")
    anchor._p.addnext(new_p)
    np = Paragraph(new_p, anchor._parent)
    if style:
        np.style = style
    add_runs(np, text, size=BODY_PT)
    if justify:
        np.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return np


def delete(p):
    p._p.getparent().remove(p._p)


def is_sfq(p):
    return "standing first question" in p.text.lower()


def preserved(name, p):
    return any(p.text.strip().startswith(pre)
               for pre in PRESERVE.get(name, []))


def headings_of(doc):
    return [p.text.strip() for p in doc.paragraphs if is_heading(p)]


# ---------------------------------------------------------------- rewrite

def rewrite(path: Path, name: str):
    doc = Document(str(path))
    before_headings = headings_of(doc)

    h = find_cadence_heading(doc)
    if h is None:
        raise RuntimeError(f"{name}: no cadence heading found")

    body = section_paras(doc, h)
    leads = []
    keep_bullets = []
    sfq = None
    trailing_blank = False
    seen_bullet = False
    for p in body:
        style = p.style.name
        txt = p.text.strip()
        if style.startswith("List") or txt.startswith("•"):
            seen_bullet = True
            if is_sfq(p):
                sfq = p
            elif preserved(name, p):
                keep_bullets.append(p)
            else:
                delete(p)
        elif not txt:
            trailing_blank = True
            delete(p)
        elif not seen_bullet:
            leads.append(p)
        else:
            # Prose after the bullets. Not expected; keep it and report.
            print(f"   note: unexpected prose after bullets kept: "
                  f"{txt[:60]!r}")
            keep_bullets.append(p)

    # Detach the preserved bullets and SFQ so they can be re-appended in order.
    for p in keep_bullets:
        p._p.getparent().remove(p._p)
    if sfq is not None:
        sfq._p.getparent().remove(sfq._p)

    anchor = leads[-1] if leads else h
    for text in CADENCE[name]:
        anchor = insert_after(anchor, text, style="List Bullet")
    for p in keep_bullets:
        anchor._p.addnext(p._p)
        anchor = p
    if sfq is not None:
        for old, new in SFQ_FIX.get(name, []):
            for r in sfq.runs:
                if old in r.text:
                    r.text = r.text.replace(old, new)
        anchor._p.addnext(sfq._p)
        anchor = sfq
    if trailing_blank:
        insert_after(anchor, "")

    finish(doc, path)
    after_headings = headings_of(doc)
    if before_headings != after_headings:
        raise RuntimeError(f"{name}: heading list changed during rewrite")
    return len(CADENCE[name]), len(keep_bullets), sfq is not None


def finish(doc, path):
    genesis_footer(doc.sections[0])
    force_field_update(doc)
    doc.save(str(path))


# ---------------------------------------------------------------- QA pass

def qa(path: Path, name: str, expected_bullets):
    doc = Document(str(path))
    problems = []

    sec = doc.sections[0]
    if abs(sec.footer_distance.inches - FOOTER_DISTANCE.inches) > 0.01:
        problems.append(f"footer_distance {sec.footer_distance.inches:.2f}")
    for attr, want in (("top_margin", 1.1), ("bottom_margin", 0.8),
                       ("left_margin", 0.9), ("right_margin", 0.9)):
        v = getattr(sec, attr).inches
        if abs(v - want) > 0.02:
            problems.append(f"{attr} {v:.2f}")
    if sec.page_width > sec.page_height:
        problems.append("landscape")

    full = "\n".join(p.text for p in doc.paragraphs)
    for t in doc.tables:
        for r in t.rows:
            for c in r.cells:
                full += "\n" + c.text
    if "—" in full:
        problems.append("em-dash present")
    if "’" in full or "‘" in full:
        problems.append("curly apostrophe present")
    if "[" in full and "]" in full:
        # crude placeholder sniff
        import re
        if re.search(r"\[[A-Z][^\]]{0,30}\]", full):
            problems.append("bracket placeholder present")

    if expected_bullets is None:
        return problems

    h = find_cadence_heading(doc)
    if h is None:
        return problems + ["cadence heading missing"]
    body = section_paras(doc, h)
    bullets = [p for p in body if p.style.name.startswith("List")]
    texts = [p.text for p in bullets]

    for want in expected_bullets:
        title = want.split("**")[1]
        if not any(t.startswith(title) for t in texts):
            problems.append(f"missing bullet: {title!r}")
    sfq_count = sum(1 for t in texts if "standing first question" in t.lower())
    if sfq_count != 1:
        problems.append(f"standing first question count {sfq_count}")
    if texts and "standing first question" not in texts[-1].lower():
        problems.append("standing first question is not the last bullet")
    for t in texts:
        low = t.lower()
        if low.startswith("quarterly development conversation"):
            problems.append("stale: quarterly development conversation")
        if "pod schedule lock" in low:
            problems.append("stale: pod schedule lock wording")
        if low.startswith("monthly regional business review"):
            problems.append("stale: monthly regional business review")
    for pre in PRESERVE.get(name, []):
        if not any(t.startswith(pre) for t in texts):
            problems.append(f"preserved bullet lost: {pre!r}")
    for pre in DROPPED.get(name, []):
        if any(t.startswith(pre) for t in texts):
            problems.append(f"dropped bullet still present: {pre!r}")
    # Review line in the performance section must be untouched.
    if "Review cadence: annual review in October." not in full:
        problems.append("review-cadence line missing")
    return problems


# ------------------------------------------------------------------ main

def backup():
    if BACKUP_DIR.exists() and any(BACKUP_DIR.glob("*.docx")):
        print(f"Backup already present: {BACKUP_DIR.name}")
        return
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    n = 0
    for f in JD_DIR.glob("*.docx"):
        if f.name.startswith("~"):
            continue
        shutil.copy2(f, BACKUP_DIR / f.name)
        n += 1
    print(f"Backed up {n} files to {BACKUP_DIR.name}")


def main():
    backup()
    print()
    results = {}
    for f in sorted(JD_DIR.glob("*.docx")):
        name = f.name
        if name.startswith("~"):
            continue
        if name in SKIP:
            print(f"SKIP      {name}  (posting copy, no cadence section)")
            continue
        if name in FOOTER_ONLY:
            doc = Document(str(f))
            finish(doc, f)
            results[name] = (None, None, None)
            print(f"FOOTER    {name}  (v3 silent on this seat; content "
                  f"untouched)")
            continue
        if name not in CADENCE:
            print(f"UNMAPPED  {name}  <-- no cadence set defined, untouched")
            continue
        n_new, n_keep, has_sfq = rewrite(f, name)
        results[name] = (n_new, n_keep, has_sfq)
        drop = DROPPED.get(name, [])
        print(f"REWRITE   {name}  {n_new} v3 bullets"
              f"{', +' + str(n_keep) + ' preserved' if n_keep else ''}"
              f"{', SFQ kept' if has_sfq else ', NO SFQ'}"
              f"{'  dropped: ' + '; '.join(drop) if drop else ''}")

    print("\n" + "=" * 70 + "\nQA")
    failed = 0
    for name in sorted(results):
        f = JD_DIR / name
        expected = CADENCE.get(name)
        probs = qa(f, name, expected)
        if probs:
            failed += 1
            print(f"  FAIL  {name}")
            for p in probs:
                print(f"          - {p}")
        else:
            print(f"  ok    {name}")
    print(f"\n{len(results)} files processed, {failed} QA failures")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
