"""
Build the Genesis engagement review - the Month-6 progress document Joshua
presents to Trent ahead of the renewal conversation.

Measures delivery against the three committed documents:
  - Genesis Building Controls Strategic Report (Apr 2026): six action plans,
    41 deliverables, 11-item 90-day sprint, 24-month roadmap
  - Alberta Expansion Plan (Apr 2026): four phases, four decision gates,
    ready-to-recruit test, financial prerequisites
  - Strategic Execution Advisory Agreement (eff. 21 Apr 2026): Month 3 / 6 /
    9 / 12 milestones as set out in the retainer proposal

Evidence base (all under 01 - Clients/Active/Genesis Systems/):
  07 - Deliverables/Final (Report, Alberta Plan, JDs, offer letters)
  07 - Deliverables/Drafts (org architecture, cadence v3, summit pack,
      decision registry, vacation policy, commission plan, Alberta memos,
      TSCA statement of work)
  08 - Monthly Retainer (weekly trackers to 7 Jul, meeting notes to 28 Jul,
      3-month retrospective, Q3 priority list v1.1, SOP library v1.0)
  09 - AI Pilot (Tobias infrastructure session 26 Jun, dashboard v2 scope)
  06 - Sprint & Facilitation/.../Leadership Summit Oct 2026 (four summaries)
  11 - TSCA/Project Charters (three charters, 24 Oct)
  03 - Admin/Contract & DocuSign (retainer terms)

Editorial rules:
  1. Canonical names (Derrick, Lance Carroll, Nathan, Tanya, Trevor).
  2. No LOC dollar target, no sprint-era cash figures restated as current.
     Financial backdrop uses Tanya's Summit report (2 Oct 2026).
  3. Dates that are not evidenced in a file are not asserted. Where a date
     is still to be set, the document says so.
  4. En-dash only, straight apostrophes, curly double quotes, per the
     Genesis BUILD-NOTES conventions.

Canonical Genesis Word format via scripts/jirah_docx.py.
"""

import os
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from docx.shared import Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    EN, LDQ, RDQ, MUTED, FONT,
    new_genesis_doc, genesis_footer, title, subtitle, section, subsection,
    body, bullet, make_table, force_field_update,
)

OUT_PATH = (
    ACTIVE_CLIENTS
    / "Genesis Systems"
    / "07 - Deliverables"
    / "Drafts"
    / "Genesis-Engagement-Review-2026-11-v1.docx"
)
assert_no_legacy_segment(OUT_PATH)

D = " " + EN + " "   # spaced en-dash


# ---------------------------------------------------------------- helpers

def repeat_header(table):
    """Re-print the header row at the top of each page the table spills onto."""
    tr_pr = table.rows[0]._tr.get_or_add_trPr()
    hdr = OxmlElement("w:tblHeader")
    hdr.set(qn("w:val"), "true")
    tr_pr.append(hdr)


def no_row_split(table):
    for row in table.rows:
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))


def table(doc, headers, rows, widths):
    t = make_table(doc, headers, rows, col_widths_in=widths)
    repeat_header(t)
    no_row_split(t)
    # Bind the header row to the first body row so a page break never
    # leaves the header stranded at the foot of a page.
    for cell in t.rows[0].cells:
        for para in cell.paragraphs:
            para.paragraph_format.keep_with_next = True
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def heading(doc, text):
    """Section heading bound to what follows, so it never strands at a page foot."""
    section(doc, text)
    doc.paragraphs[-1].paragraph_format.keep_with_next = True


def subheading(doc, text):
    subsection(doc, text)
    doc.paragraphs[-1].paragraph_format.keep_with_next = True


def section_new_page(doc, text):
    """Only Section 3 opens on a fresh page; everything else flows."""
    section(doc, text)
    doc.paragraphs[-1].paragraph_format.page_break_before = True
    doc.paragraphs[-1].paragraph_format.keep_with_next = True


def note(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    r = p.add_run(text)
    r.italic = True
    r.font.name = FONT
    r.font.size = Pt(9.5)
    r.font.color.rgb = MUTED
    return p


# ---------------------------------------------------------------- content

COMMITTED = [
    [
        "**Consulting Service Agreement**\n5 December 2025",
        "Two-day planning sprint, staff survey, external stakeholder interviews, "
        "a written report presented within 45 days, and a bespoke Alberta "
        "expansion plan.",
        "Sprint held 21" + EN + "22 January 2026. Survey: 23 responses. Nine "
        "staff interviews 2" + EN + "3 March. Four external stakeholder "
        "interviews. Strategic Report, Alberta Expansion Plan and presentation "
        "delivered April 2026.",
    ],
    [
        "**Strategic Report**\nApril 2026",
        "Six action plans with 41 deliverables on a 24-month roadmap; an "
        "11-item 90-day sprint; a 13-risk register; a workforce model to "
        "$10 million.",
        "Measured in Sections 3, 5 and 6 of this review.",
    ],
    [
        "**Alberta Expansion Plan**\nApril 2026",
        "Four phases: Foundation (Q1" + EN + "Q2 2026), Preparation (Q3 2026), "
        "Soft Launch (Q4 2026" + EN + "Q1 2027), Operational (Q2 2027 onward). "
        "Four decision gates, a five-condition ready-to-recruit test, and "
        "financial prerequisites.",
        "Measured in Section 4.",
    ],
    [
        "**Strategic Execution Advisory Agreement**\nEffective 21 April 2026",
        "Twelve months of weekly working sessions, weekly action-register "
        "tracking, monthly check-ins against Month 3 / 6 / 9 / 12 milestones, "
        "and quarterly step-backs. Continues month to month after 21 April "
        "2027 unless renewed or ended on 30 days" + "'" + " notice.",
        "Month 6 passed on 21 October 2026. Milestone check in Section 7.",
    ],
    [
        "**AI integration track**\nFrom May 2026",
        "A pilot on the estimating and project-management workflows with "
        "weekly demonstrations and a three-month decision gate.",
        "Became the Genesis Operating System. Status in Sections 5 and 6.",
    ],
]

SCORECARD = [
    [
        "**1. Formalize Operations**\nSOPs and workflow standardization\n"
        "10 deliverables",
        "Nineteen procedures and a firm-wide authority matrix were issued on "
        "10 August 2026 as version 1.0, covering bid-to-kickoff, closeout and "
        "billing, field checklists, service intake and verification, "
        "estimating, purchasing and energized-work safety. Every document "
        "carries a named owner and approver. All twenty are in team review "
        "with 150 open questions logged; the student SOP team is closing those "
        "through November and will test three procedures for adoption in "
        "January" + EN + "February 2027. Not yet covered: project binder "
        "templates, digital deployment (moving into the Operating System) and "
        "the review cycle.",
        "Built.\nAdoption pending.",
    ],
    [
        "**2. Organizational Structure and Role Clarity**\n8 deliverables",
        "A five-tier architecture was locked on 19 August. Derrick became "
        "Regional Manager, Metro Vancouver on 1 June; Lance Carroll became "
        "Regional Manager, Okanagan on 1 July. Sixteen job descriptions are "
        "approved (September and October 2026) against the ten the Report "
        "asked for. The authority matrix, Owner Accountability Document and "
        "Delegation Register set decision rights and the staged transfer of "
        "authority. Org chart v2 was produced on 30 September; communicating "
        "it to all staff is Trent" + "'" + "s ninety-day commitment. Operating "
        "Cadence v3 (19 October) sets the meeting rhythm seat by seat. Still "
        "open: onboarding program (student task, April 2027), performance "
        "review template (the annual October cycle is now set), written "
        "communication protocols.",
        "Largely complete.",
    ],
    [
        "**3. Talent Retention and Compensation**\n4 deliverables",
        "The group RRSP was rolled out on 27 and 30 July as the long-term "
        "incentive plan and was well received. The referral bonus was raised "
        "to $2,500. A service commission plan for the Service and Warranty "
        "Lead is in its October 2026 revision. The Charles project-manager "
        "seat gives Metro Vancouver an internal succession path. Open: whether "
        "to layer a company match or profit share, keyman insurance, regional "
        "wage structures and the Foreman A / B classifications (all flagged "
        "at the Summit for settlement before the October review cycle).",
        "In progress.",
    ],
    [
        "**4. Financial Visibility and KPIs**\n9 deliverables",
        "RBC company-wide banking was signed on 6 July. QuickBooks now "
        "carries Kelowna and Lower Mainland classes and a cost-allocation "
        "methodology was issued on 9 July; location-level profit and loss in "
        "the monthly routine is Tanya" + "'" + "s ninety-day commitment. "
        "Progress billing moved to the project managers (report by the 10th, "
        "bill by the 15th). The KPI set, bid log, monthly review pack and "
        "project variance tracking have not started; the student finance team "
        "delivers the bid log (6 November), the KPI list (November), the "
        "monthly review pack (January" + EN + "February) and a variance pilot "
        "(January" + EN + "March). Cash-flow improvements are untouched.",
        "Behind plan.\nNow scheduled.",
    ],
    [
        "**5. Service Department and Recurring Revenue**\n5 deliverables",
        "Nathan was appointed Service and Warranty Lead effective 15 August, "
        "reporting to Derrick. Service pricing and discount authority were "
        "locked on 28 July. Four service procedures are issued. Regional "
        "service technicians were proposed at the Summit. Open: the service "
        "contract catalog and renewal calendar (student task, March 2027), "
        "bundled packages and the upsell process (both wait on the Operating "
        "System" + "'" + "s warranty module).",
        "Ahead on the seat.\nBehind on the catalog.",
    ],
    [
        "**6. Alberta Expansion Readiness**\n5 deliverables",
        "Corporate structure decided on 14 July: remain a BC company and "
        "register extra-provincially in Alberta. The estimator job description "
        "and Calgary posting are live, with the Alberta wage band set at "
        "$80,000" + EN + "$95,000. A 26-name Calgary prospect list was "
        "prepared; four relationships are active. Open: the estimator hire "
        "itself, the safety program, the hiring scorecard, the cash reserve "
        "earmark and the readiness checklist score (student task, "
        "March" + EN + "April 2027).",
        "Behind plan.",
    ],
]

ALBERTA = [
    [
        "**Phase 1 " + EN + " Foundation**\nPlanned Q1" + EN + "Q2 2026",
        "Role descriptions, decision rights, core SOPs, cash conversation, BC "
        "estimating capacity.",
        "Roles, decision rights and SOPs complete by August. Trevor confirmed "
        "as Lead Estimator; assemblies rebuild under way. Second BC estimator "
        "not hired. Of the five ready-to-recruit conditions, three are met; "
        "the hiring scorecard, BC capacity relief and the cash reserve earmark "
        "are open. Recruiting began in July regardless, which is right given "
        "the 12" + EN + "18 month ramp.",
        "Substantially complete.",
    ],
    [
        "**Phase 2 " + EN + " Preparation**\nPlanned Q3 2026",
        "Recruit and onboard the Alberta hire; warm key relationships; "
        "finalize tools and budget.",
        "Posting live since July and Calgary-only since 28 July. No hire yet. "
        "At the Summit the commitment widened to two estimators (Calgary and "
        "Vancouver), internal candidates were named for one-on-ones, and "
        "Trent planned an Alberta trip for October or November.",
        "Slipped about one quarter.\nNow Q4 2026" + EN + "Q1 2027.",
    ],
    [
        "**Phase 3 " + EN + " Soft Launch**\nPlanned Q4 2026" + EN + "Q1 2027",
        "Fifteen or more relationships activated, ten or more bids, one to "
        "two wins, monthly visits by Trent.",
        "Cannot start before the estimator is in seat. The Summit set roughly "
        "six months between that hire and accepting Calgary bids.",
        "Not started.\nRealistically Q2" + EN + "Q3 2027.",
    ],
    [
        "**Phase 4 " + EN + " Operational**\nPlanned Q2 2027 onward",
        "Deliver won work, build field capacity, convert projects to service "
        "contracts.",
        "Follows Phase 3 by design: estimator first, then a hybrid project "
        "manager in Calgary, then field crew six months after the first award.",
        "Not started.\nRealistically Q4 2027 onward.",
    ],
]

ALBERTA_PREREQS = [
    "**Safety program.** No manual, no training, no named owner. The Report "
    "and the Alberta Plan both make this a must-do before Alberta operations. "
    "Student tasks cover the gap check (October), the manual and permit forms "
    "(December) and training with a tracker. Regional Managers hold safety "
    "until a safety officer is named.",
    "**Hiring scorecard.** The Alberta Plan" + "'" + "s cultural prerequisite "
    "for assessing fit, not just skill. Not yet built; needed before a Calgary "
    "offer is made.",
    "**Cash reserve and Alberta budget.** The Plan calls for $100,000" + EN
    + "$150,000 earmarked, an approved Alberta budget with burn-rate "
    "expectations and a 13-week rolling cash forecast. None is evidenced yet. "
    "The Summit financial picture ($9.7 million in current contracts, "
    "approximately $950,000 in profit so far this fiscal year, positive cash) "
    "means Alberta is being planned from strength; the earmark still needs to "
    "be made explicit before the hire starts.",
    "**Location-level profit and loss.** Classes are in QuickBooks and the "
    "methodology is written; the first monthly view is Tanya" + "'" + "s "
    "ninety-day commitment and the monthly review pack follows in "
    "January" + EN + "February.",
]

EXTRAS = [
    "**A second Regional Manager.** The Report asked for one role definition "
    "in Metro Vancouver. Genesis now runs two regional verticals, each with "
    "its own leader, project manager and senior controls technologist, and "
    "the model was affirmed by the leadership team at the Summit.",
    "**The Leadership Summit, 1" + EN + "2 October 2026.** Two days in "
    "Kelowna; the leadership team commissioned by name with signed job "
    "descriptions; a binder with the accountability map, the RACI, the "
    "operating cadence and both day sheets; a Working Genius team map; a "
    "team brief in Trent" + "'" + "s voice; a recap carrying every "
    "leader" + "'" + "s ninety-day commitments.",
    "**The Genesis Operating System.** The three-month software pilot became "
    "a custom estimating and project-management platform: eight modules "
    "scoped, the estimating and project modules roughly three-quarters built "
    "by June, self-hosted on Genesis" + "'" + "s own server, with Outlook, "
    "QuickBooks and Procore integrations on the roadmap and a twelve-month "
    "path to Genesis managing it in-house. It replaces the broken "
    "Sitemax" + EN + "QuickBooks bridge rather than patching it.",
    "**Owner Accountability Document and Delegation Register.** What Trent "
    "keeps, what he has handed over, and the three-stage ladder on which "
    "hiring, discipline and termination authority advance on conditions "
    "rather than dates, with reversal triggers.",
    "**Operating Cadence v3, Vacation Policy, Working Genius.** The meeting "
    "rhythm rebuilt seat by seat after the Summit; a vacation policy "
    "effective 15 November 2026 with the announcement drafted; a team map that "
    "showed where invention sits and what the team needs around it.",
    "**Alberta corporate structure and cost allocation memos.** The analysis "
    "behind the decision to stay a BC company, and the hybrid method for "
    "splitting shared costs so Calgary does not look unprofitable by "
    "construction in year one.",
    "**Offer letters and the service commission plan.** The Regional Manager, "
    "Metro Vancouver and Service and Warranty Lead appointments on paper, and "
    "a commission plan for the service book.",
    "**The student consulting program.** Seven hundred hours from the Trinity "
    "Student Consulting Association, October 2026 to April 2027, funded and "
    "directed by JIRAH for Genesis" + "'" + "s benefit, on fifteen tasks "
    "from the Report that would otherwise wait: SOP question close-out and "
    "adoption testing, the safety gap check and manual, the KPI list, the bid "
    "log and pipeline forecast, the monthly review pack, a variance pilot, an "
    "apprentice tracker, service procedures, the service contract list, the "
    "Alberta readiness scorecard, the onboarding program and a scorecard of "
    "all 41 plan items.",
]

BEHIND = [
    [
        "**Calgary estimator hire**",
        "Report: by March 2026, the single most time-sensitive hire. Alberta "
        "Plan: Phase 2, Q3 2026.",
        "Posting live since July; Calgary-only since 28 July; no hire. The "
        "Summit widened the ask to two estimators and put recruiting at the "
        "top of Trent" + "'" + "s ninety-day list.",
        "Alberta trip; one-on-ones with staff who have expressed Calgary "
        "interest; Charles" + "'" + "s network; the $2,500 referral bonus; "
        "a hiring scorecard before the offer.",
        "Trent\n31 December 2026",
    ],
    [
        "**Safety program**",
        "Report: Months 2" + EN + "4, Critical, pre-Alberta.",
        "One energized-work procedure issued in review. No manual, no "
        "training, no named representative.",
        "Student gap check (October), manual and permit forms (December), "
        "training and tracker. Trent to name the owner.",
        "Trent + student team\nDecember 2026",
    ],
    [
        "**KPI set, bid log, monthly financial review**",
        "Report: Months 1" + EN + "2.",
        "KPI set not defined; bid log not started; one monthly financial "
        "update to Trent agreed at the Summit (draft figures acceptable).",
        "Student finance team: bid log 6 November, KPI list November, monthly "
        "review pack January" + EN + "February. First monthly update from "
        "Tanya in November.",
        "Tanya, Trevor + student team\nNovember 2026 to February 2027",
    ],
    [
        "**Location-level P&L, cash reserve, Alberta budget**",
        "Report: Months 6" + EN + "9. Alberta Plan financial prerequisites.",
        "Classes in QuickBooks; methodology issued; not yet in the monthly "
        "routine. No reserve earmark or Alberta budget on record.",
        "Tanya" + "'" + "s ninety-day commitment; accountant session on the "
        "allocation model; Alberta budget approved before the hire starts.",
        "Tanya + Trent\nDecember 2026",
    ],
    [
        "**SOP adoption**",
        "Retainer Month 6: SOPs in use across BC.",
        "Issued and owned; 150 open questions; no measure of use yet.",
        "Close the questions and reissue as v1.1 (November); test three "
        "procedures for 80 percent adherence (January" + EN + "February); "
        "load the library into the Operating System.",
        "SOP owners + student team + JIRAH\nFebruary 2027",
    ],
    [
        "**Operating System go-live and handoff**",
        "Retainer Month 6: tools handed to an internal champion.",
        "Not live. Trent took ownership of driving it to launch at the Summit; "
        "it appears in nearly every leader" + "'" + "s ninety-day commitment.",
        "Deploy on the Genesis server after the Microsoft 365 migration; "
        "feedback gated to Trent, Trevor and Tanya; two-week iteration waves; "
        "shared development environment for the champion. Go-live date to be "
        "set at the November session.",
        "Trent + JIRAH\nDate to be set",
    ],
    [
        "**Scheduled or deferred by design**",
        "Report deliverables with later timelines.",
        "Onboarding program; performance review template; keyman insurance; "
        "mission, vision and values; service contract catalog; bundled service "
        "packages; project binder templates; semi-annual team meetups.",
        "Onboarding (student task, April 2027). Service contract list (student "
        "task, March 2027). Keyman insurance quotes (Trent). Review template "
        "before October 2027. Values and meetup cadence at the next quarterly "
        "leadership meeting. Binder templates superseded by the Operating "
        "System project record.",
        "Various\nBy April 2027",
    ],
]

MILESTONES = [
    [
        "**Month 3**\n21 July 2026",
        "Core SOPs drafted",
        "Met. Twelve drafts in May; twenty documents issued in August.",
    ],
    [
        "",
        "Roles and decision rights written",
        "Met, three weeks late. Architecture and authority matrix locked "
        "19 August.",
    ],
    [
        "",
        "AI piloted on estimating and project-management workflows",
        "Met. Build sessions with Trevor and Lance on 1 June; modules "
        "roughly three-quarters built by 26 June.",
    ],
    [
        "",
        "Cash reserve plan reviewed with the accountant",
        "Not met. RBC relationship established 6 July; no reserve plan on "
        "record.",
    ],
    [
        "**Month 6**\n21 October 2026",
        "SOPs in use across BC",
        "Partly. Issued and owned; adoption test in Q1 2027.",
    ],
    [
        "",
        "Regional Manager model working",
        "Met. Two seats filled; model affirmed at the Summit. The Metro "
        "Vancouver rollout still has to be said plainly to that team.",
    ],
    [
        "",
        "Alberta role description and hiring scorecard ready",
        "Partly. Job description and posting live; scorecard not built.",
    ],
    [
        "",
        "BC estimating capacity plan moving",
        "Partly. Lead Estimator seat, assemblies rebuild, two hires "
        "committed; none made.",
    ],
    [
        "",
        "AI tools handed to an internal champion",
        "Not met. The Operating System is not yet live.",
    ],
    [
        "**Month 9**\n21 January 2027",
        "Alberta hire recruited and onboarded; Calgary relationships warmed; "
        "service built into the strategy; first Alberta bids",
        "At risk on the hire and the bids. Relationships warming through "
        "Trent" + "'" + "s trip. The service seat exists. First bids are "
        "unlikely before Q2 2027.",
    ],
    [
        "**Month 12**\n21 April 2027",
        "Active Calgary bidding rhythm; less Trent time in day-to-day; 2027 "
        "plan built together",
        "Bidding rhythm depends on a hire by year end. The structure for "
        "Trent" + "'" + "s shift is in place and measured by the Delegation "
        "Register. The 2027 plan is proposed in Section 9.",
    ],
]

NEXT = [
    [
        "**November 2026**",
        "Student fall midpoint (3 November). Bid log delivered (6 November). "
        "Tracker of all 41 plan items (13 November). Vacation window opens "
        "(15 November). First monthly financial update from Tanya. "
        "Trent" + "'" + "s Alberta trip and all-staff communication of the "
        "leadership structure. Safety gap check. JIRAH: decision-making tree, "
        "thirty-day resurfacing of the Summit commitments, hiring scorecard "
        "for the Calgary estimator, Operating System go-live date set.",
    ],
    [
        "**December 2026**",
        "Student fall readout to Trent (1 December). Safety manual and permit "
        "forms. KPI list. SOP questions closed and v1.1 reissued. Alberta "
        "budget and cash reserve earmark confirmed. Ninety-day commitments "
        "close (31 December): estimator offer, third senior controls "
        "technologist settled, location-level P&L in the monthly routine.",
    ],
    [
        "**January" + EN + "February 2027**",
        "Month 9 check-in (21 January). Quarterly leadership meeting, opening "
        "against the Summit recap page. Winter student term from 11 January: "
        "SOP adoption test, monthly review pack, variance pilot, safety "
        "training. Renewal conversation opens; JIRAH tables the second-year "
        "proposal.",
    ],
    [
        "**March" + EN + "April 2027**",
        "Service contract list and renewal calendar. Alberta readiness "
        "scorecard. Onboarding program. Student final readout (27 April). "
        "Month 12 (21 April): the 2027 plan built together. Renewal terms "
        "agreed by 21 March 2027.",
    ],
]

YEAR_TWO = [
    "**Alberta from soft launch to operating region.** Run Phases 3 and 4 "
    "and the gates as designed: estimator in seat, relationships activated, "
    "controlled bid selection, first wins, then the Calgary pod (hybrid "
    "project manager, field crew on award) and the monthly visit rhythm.",
    "**Measurement.** A monthly KPI scorecard, quarterly regional reviews on "
    "location-level profit and loss, a defined win-rate method, and SOP "
    "adherence measured rather than assumed.",
    "**The Operating System in production.** Launched, integrated with "
    "Outlook, QuickBooks and Procore in sequence, and handed to Genesis to "
    "self-manage by mid-2027, with the SOP library and job descriptions "
    "living inside it.",
    "**People system, round two.** Position agreements for the leadership "
    "team, the field-tier rollout, the onboarding program in use, the first "
    "full October review cycle, the Technical and Engineering Lead seat "
    "activated, a named safety officer.",
    "**Leadership rhythm.** Quarterly leadership meetings held, the second "
    "Leadership Summit in October 2027, and the 2028 plan built from the "
    "scorecard rather than from memory.",
    "**The owner" + "'" + "s shift.** Delegation advancing stage by stage on "
    "its conditions, business development transferring account by account at "
    "the October review, and Trent" + "'" + "s time moving to Alberta and "
    "the market.",
]


# ---------------------------------------------------------------- build

def main():
    doc = new_genesis_doc(footer=False)
    sec = doc.sections[0]
    genesis_footer(sec)

    normal = doc.styles["Normal"]
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.line_spacing = 1.0

    title(doc, "GENESIS BUILDING CONTROLS " + EN + " ENGAGEMENT REVIEW")
    subtitle(
        doc,
        "Progress against the Strategic Report and the Alberta Expansion Plan"
        "  |  2 November 2026  |  Prepared by JIRAH Growth Partners",
    )

    # ---- 1. Executive summary
    section(doc, "1. Executive Summary")
    body(
        doc,
        "This review sits at Month 6 of the twelve-month Strategic Execution "
        "Advisory engagement that began on 21 April 2026, and about ten months "
        "after the two-day planning sprint. It measures what has been "
        "delivered against the three documents Genesis and JIRAH committed to: "
        "the Strategic Report (six action plans, 41 deliverables, a 90-day "
        "sprint and a 24-month roadmap), the Alberta Expansion Plan (four "
        "phases and four decision gates), and the retainer" + "'" + "s Month "
        "3, 6, 9 and 12 milestones.",
    )
    body(
        doc,
        "The organizational foundation the plan called for is built, and in "
        "several places built further than the plan asked. Two Regional "
        "Managers are in seat where the plan asked for one role definition. "
        "Sixteen job descriptions are approved where it asked for ten. A "
        "nineteen-procedure SOP library and a firm-wide authority matrix are "
        "issued. The leadership team was commissioned at the first Leadership "
        "Summit on 1 and 2 October. The Genesis Operating System has turned a "
        "software pilot into a custom estimating and project platform that is "
        "approaching launch.",
    )
    body(
        doc,
        "Three things the plan treated as prerequisites for Alberta have not "
        "moved far enough: the Calgary estimator hire, the safety program, and "
        "the financial visibility rhythm (KPIs, bid log, monthly review, "
        "location-level profit and loss). The Alberta timeline has slipped by "
        "about one quarter as a result. None of this is news in the room: each "
        "item now carries a named owner and a date, either in the ninety-day "
        "commitments from the Summit or in the student program that started "
        "on 13 October. The next six months are about executing and measuring "
        "what was built in the first six, and about getting a Calgary "
        "estimator in seat.",
    )
    body(
        doc,
        "The initial term ends on 21 April 2027 and continues month to month "
        "after that. Section 9 sets out what a second year should hold and "
        "asks for a renewal decision by 21 March 2027, so that the 2027 plan "
        + D + "the Month 12 milestone" + D + "is built inside the engagement "
        "rather than after it.",
    )

    # ---- 2. What was committed
    section(doc, "2. What Was Committed")
    table(
        doc,
        ["Document", "Commitment", "Where it stands"],
        COMMITTED,
        [1.55, 2.75, 2.4],
    )

    # ---- 3. Scorecard
    heading(doc, "3. Scorecard by Action Plan")
    body(
        doc,
        "The Report" + "'" + "s six action plans carry 41 deliverables. The "
        "table reads each plan as a whole; Section 6 lists the individual "
        "items that are behind.",
    )
    table(
        doc,
        ["Action plan", "Where it stands", "Status"],
        SCORECARD,
        [1.45, 4.1, 1.15],
    )

    # ---- 4. Alberta
    heading(doc, "4. The Alberta Expansion Plan")
    body(
        doc,
        "The Plan" + "'" + "s rule was readiness before speed. Phase 1 was "
        "delivered. Phase 2 has slipped because its single most important "
        "item, the estimator hire, has not landed. The slip is one quarter, "
        "not a change of direction.",
    )
    table(
        doc,
        ["Phase", "Planned", "Actual", "Status"],
        ALBERTA,
        [1.3, 1.6, 2.6, 1.2],
    )
    subheading(doc, "Prerequisites still to be put in place")
    for item in ALBERTA_PREREQS:
        bullet(doc, item)

    # ---- 5. Beyond the plan
    heading(doc, "5. Delivered Beyond the Plan")
    body(
        doc,
        "The following were not in the Report or the Alberta Plan. They were "
        "added because the work surfaced the need for them.",
    )
    for item in EXTRAS:
        bullet(doc, item)

    # ---- 6. Behind plan
    heading(doc, "6. Behind Plan, and What Moves Each Item")
    table(
        doc,
        ["Item", "Committed", "Where it stands", "What moves it", "Owner and date"],
        BEHIND,
        [1.05, 1.25, 1.6, 1.7, 1.1],
    )

    # ---- 7. Milestones
    heading(doc, "7. Retainer Milestone Check")
    table(
        doc,
        ["Milestone", "Commitment", "Result"],
        MILESTONES,
        [1.15, 2.35, 3.2],
    )

    # ---- 8. Next six months
    heading(doc, "8. Next Steps, November 2026 to April 2027")
    body(
        doc,
        "The dates below are already fixed in the Summit commitments, the "
        "student program schedule and the operating cadence. Nothing here is "
        "new work; it is the existing plan with its remaining items on a "
        "calendar.",
    )
    table(doc, ["When", "What"], NEXT, [1.3, 5.4])

    # ---- 9. Year two
    section(doc, "9. Looking Past April 2027")
    body(
        doc,
        "The first year built the structure. A second year would be about "
        "running it: Alberta from hire to operating region, measurement that "
        "makes the quarterly reviews factual, the Operating System in "
        "production, and the people system completing its rollout. In "
        "outline, a second year holds six things.",
    )
    for item in YEAR_TWO:
        bullet(doc, item)
    subheading(doc, "Decision requested")
    body(
        doc,
        "Confirm by 21 March 2027 whether to renew for a second twelve-month "
        "term. JIRAH will table a proposal for the second year in January "
        "2027, after the Month 9 check-in, so that the 2027 plan is built "
        "together inside the current engagement.",
    )
    note(
        doc,
        "Evidence for every status in this review is on file in the Genesis "
        "client folder: the Final deliverables, the weekly trackers and "
        "meeting notes, the SOP library, the Summit recordings and recap, and "
        "the student program charters.",
    )

    force_field_update(doc)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    print("Wrote:", OUT_PATH)
    if "--no-open" not in sys.argv:
        os.startfile(OUT_PATH)


if __name__ == "__main__":
    main()
