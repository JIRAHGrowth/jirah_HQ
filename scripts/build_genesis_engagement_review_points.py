"""
Build the point-form edition of the Genesis Engagement Review.

Trent asked on 17 November 2026 for the 2 November Engagement Review in
point form, as the raw material for his own end-of-year note to staff. This
is the same content as build_genesis_engagement_review.py, section for
section, reduced to bullets, plus a dated closing section covering what has
moved since 2 November. Nothing is re-scored; the status words are the ones
the prose review used.

Companion: build_genesis_year_in_review_staff.py renders the plain-language
two-pager for all staff from the same facts.

Editorial rules carried over from the prose review:
  1. Canonical names (Derrick, Lance Carroll, Nathan, Tanya, Trevor).
  2. No LOC dollar target, no sprint-era cash figures restated as current.
  3. Dates that are not evidenced in a file are not asserted.
  4. En-dash only, straight apostrophes, curly double quotes.

Canonical Genesis Word format via scripts/jirah_docx.py.
"""

import os
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from docx.shared import Pt

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    EN, MUTED, FONT,
    new_genesis_doc, genesis_footer, title, subtitle, section, subsection,
    body, bullet, force_field_update,
)

OUT_PATH = (
    ACTIVE_CLIENTS
    / "Genesis Systems"
    / "07 - Deliverables"
    / "Drafts"
    / "Genesis-Engagement-Review-2026-11-Point-Form-v1.docx"
)
assert_no_legacy_segment(OUT_PATH)

D = " " + EN + " "


def heading(doc, text):
    section(doc, text)
    doc.paragraphs[-1].paragraph_format.keep_with_next = True


def subheading(doc, text):
    subsection(doc, text)
    doc.paragraphs[-1].paragraph_format.keep_with_next = True


def bullets(doc, items):
    for it in items:
        bullet(doc, it)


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

SHORT_VERSION = [
    "Month 6 of the twelve-month Strategic Execution Advisory engagement "
    "(began 21 April 2026); about ten months after the two-day planning sprint.",
    "Measured against three commitments: the Strategic Report (six action plans, "
    "41 deliverables, a 90-day sprint, a 24-month roadmap), the Alberta "
    "Expansion Plan (four phases, four decision gates), and the retainer's "
    "Month 3 / 6 / 9 / 12 milestones.",
    "**Built, and in places built past the plan:** two Regional Managers where one "
    "role definition was asked for; sixteen approved job descriptions where ten "
    "were asked for; a nineteen-procedure SOP library and a firm-wide authority "
    "matrix; the first Leadership Summit (1" + EN + "2 October); the Genesis "
    "Operating System approaching launch.",
    "**Not far enough:** the Calgary estimator hire, the safety program, and the "
    "financial visibility rhythm (KPIs, bid log, monthly review, location-level "
    "profit and loss). Alberta slipped about one quarter as a result.",
    "Every behind-plan item now carries a named owner and a date, either in the "
    "Summit ninety-day commitments or in the student program that began 13 October.",
    "The next six months are about executing and measuring what was built, and "
    "getting a Calgary estimator in seat. Renewal decision requested by 21 March "
    "2027 so the 2027 plan is built inside the engagement.",
]

COMMITTED = [
    "**Consulting Service Agreement (5 December 2025).** Two-day sprint, staff "
    "survey, external interviews, report within 45 days, Alberta plan. Done: sprint "
    "21" + EN + "22 January; 23 survey responses; nine staff interviews "
    "2" + EN + "3 March; four external interviews; Report, Alberta Plan and "
    "presentation delivered April 2026.",
    "**Strategic Report (April 2026).** Six action plans, 41 deliverables, 24-month "
    "roadmap, 11-item 90-day sprint, 13-risk register, workforce model to "
    "$10 million. Measured in sections 3, 5 and 6 below.",
    "**Alberta Expansion Plan (April 2026).** Foundation (Q1" + EN + "Q2 2026), "
    "Preparation (Q3 2026), Soft Launch (Q4 2026" + EN + "Q1 2027), Operational "
    "(Q2 2027 on); four gates; five-condition ready-to-recruit test; financial "
    "prerequisites. Measured in section 4.",
    "**Strategic Execution Advisory Agreement (effective 21 April 2026).** Twelve "
    "months of weekly working sessions, weekly action-register tracking, monthly "
    "check-ins against Month 3 / 6 / 9 / 12, quarterly step-backs. Month to month "
    "after 21 April 2027 unless renewed or ended on 30 days' notice. Month 6 "
    "passed 21 October 2026; milestone check in section 7.",
    "**AI integration track (from May 2026).** Pilot on estimating and "
    "project-management workflows, weekly demonstrations, three-month decision "
    "gate. Became the Genesis Operating System; status in sections 5 and 6.",
]

SCORECARD = {
    "1. Formalize Operations (10 deliverables)" + D + "Built; adoption pending": [
        "Nineteen procedures and a firm-wide authority matrix issued 10 August 2026 "
        "as version 1.0: bid-to-kickoff, closeout and billing, field checklists, "
        "service intake and verification, estimating, purchasing, energized-work safety.",
        "Every document carries a named owner and approver.",
        "All twenty in team review; 150 open questions logged; the student SOP team "
        "closes them through November and tests three procedures for adoption in "
        "January" + EN + "February 2027.",
        "Not yet covered: project binder templates, digital deployment (moving into "
        "the Operating System), the review cycle.",
    ],
    "2. Organizational Structure and Role Clarity (8 deliverables)" + D + "Largely complete": [
        "Five-tier architecture locked 19 August.",
        "Derrick became Regional Manager, Metro Vancouver on 1 June; Lance Carroll "
        "became Regional Manager, Okanagan on 1 July.",
        "Sixteen job descriptions approved (September and October 2026) against the "
        "ten the Report asked for.",
        "Authority matrix, Owner Accountability Document and Delegation Register set "
        "decision rights and the staged transfer of authority.",
        "Org chart v2 produced 30 September; communicating it to all staff is "
        "Trent's ninety-day commitment.",
        "Operating Cadence v3 (19 October) sets the meeting rhythm seat by seat.",
        "Still open: onboarding program (student task, April 2027), performance "
        "review template (annual October cycle now set), written communication "
        "protocols.",
    ],
    "3. Talent Retention and Compensation (4 deliverables)" + D + "In progress": [
        "Group RRSP rolled out 27 and 30 July as the long-term incentive plan; well received.",
        "Referral bonus raised to $2,500.",
        "Service commission plan for the Service and Warranty Lead in its October 2026 revision.",
        "The Charles project-manager seat gives Metro Vancouver an internal succession path.",
        "Open: company match or profit share, keyman insurance, regional wage "
        "structures, Foreman A / B classifications (all flagged at the Summit for "
        "settlement before the October review cycle).",
    ],
    "4. Financial Visibility and KPIs (9 deliverables)" + D + "Behind plan; now scheduled": [
        "RBC company-wide banking signed 6 July.",
        "QuickBooks carries Kelowna and Lower Mainland classes; cost-allocation "
        "methodology issued 9 July; location-level profit and loss in the monthly "
        "routine is Tanya's ninety-day commitment.",
        "Progress billing moved to the project managers (report by the 10th, bill by the 15th).",
        "Not started: KPI set, bid log, monthly review pack, project variance tracking.",
        "Student finance team delivers the bid log (6 November), KPI list (November), "
        "monthly review pack (January" + EN + "February), variance pilot "
        "(January" + EN + "March).",
        "Cash-flow improvements untouched.",
    ],
    "5. Service Department and Recurring Revenue (5 deliverables)" + D + "Ahead on the seat; behind on the catalog": [
        "Nathan appointed Service and Warranty Lead effective 15 August, reporting to Derrick.",
        "Service pricing and discount authority locked 28 July.",
        "Four service procedures issued.",
        "Regional service technicians proposed at the Summit.",
        "Open: service contract catalog and renewal calendar (student task, March "
        "2027); bundled packages and the upsell process (both wait on the Operating "
        "System's warranty module).",
    ],
    "6. Alberta Expansion Readiness (5 deliverables)" + D + "Behind plan": [
        "Corporate structure decided 14 July: remain a BC company; register "
        "extra-provincially in Alberta.",
        "Estimator job description and Calgary posting live; Alberta wage band "
        "$80,000" + EN + "$95,000.",
        "26-name Calgary prospect list prepared; four relationships active.",
        "Open: the estimator hire itself, the safety program, the hiring scorecard, "
        "the cash reserve earmark, the readiness checklist score (student task, "
        "March" + EN + "April 2027).",
    ],
}

ALBERTA_PHASES = [
    "**Phase 1" + D + "Foundation (planned Q1" + EN + "Q2 2026).** Substantially "
    "complete. Roles, decision rights and SOPs complete by August; Trevor confirmed "
    "as Lead Estimator; assemblies rebuild under way; second BC estimator not hired. "
    "Three of five ready-to-recruit conditions met; open: hiring scorecard, BC "
    "capacity relief, cash reserve earmark. Recruiting began in July regardless, "
    "which is right given the 12" + EN + "18 month ramp.",
    "**Phase 2" + D + "Preparation (planned Q3 2026).** Slipped about one quarter; "
    "now Q4 2026" + EN + "Q1 2027. Posting live since July, Calgary-only since "
    "28 July; no hire at 2 November. Summit widened the commitment to two "
    "estimators (Calgary and Vancouver), named internal candidates for one-on-ones, "
    "and planned an Alberta trip for October or November.",
    "**Phase 3" + D + "Soft Launch (planned Q4 2026" + EN + "Q1 2027).** Not "
    "started; realistically Q2" + EN + "Q3 2027. Cannot start before the "
    "estimator is in seat; the Summit set roughly six months between that hire "
    "and accepting Calgary bids.",
    "**Phase 4" + D + "Operational (planned Q2 2027 on).** Not started; "
    "realistically Q4 2027 on. Estimator first, then a hybrid project manager in "
    "Calgary, then field crew six months after the first award.",
]

ALBERTA_PREREQS = [
    "**Safety program.** No manual, no training, no named owner. Student tasks: "
    "gap check (October), manual and permit forms (December), training with a "
    "tracker. Regional Managers hold safety until a safety officer is named.",
    "**Hiring scorecard.** The Plan's cultural prerequisite; not yet built; needed "
    "before a Calgary offer.",
    "**Cash reserve and Alberta budget.** $100,000" + EN + "$150,000 earmark, an "
    "approved Alberta budget with burn-rate expectations, a 13-week rolling cash "
    "forecast. None evidenced yet. Summit picture ($9.7 million in current "
    "contracts, approximately $950,000 profit so far this fiscal year, positive "
    "cash) means Alberta is planned from strength; the earmark still has to be "
    "made explicit before the hire starts.",
    "**Location-level profit and loss.** Classes in QuickBooks; methodology "
    "written; first monthly view is Tanya's ninety-day commitment; monthly review "
    "pack follows January" + EN + "February.",
]

EXTRAS = [
    "**A second Regional Manager.** Two regional verticals, each with its own "
    "leader, project manager and senior controls technologist; affirmed by the "
    "leadership team at the Summit.",
    "**The Leadership Summit, 1" + EN + "2 October 2026.** Leadership team "
    "commissioned by name with signed job descriptions; binder with accountability "
    "map, RACI, operating cadence and day sheets; Working Genius team map; team "
    "brief in Trent's voice; recap carrying every leader's ninety-day commitments.",
    "**The Genesis Operating System.** The three-month pilot became a custom "
    "estimating and project-management platform: eight modules scoped, estimating "
    "and project modules roughly three-quarters built by June, self-hosted on "
    "Genesis's own server, Outlook / QuickBooks / Procore integrations on the "
    "roadmap, twelve-month path to in-house management. Replaces the broken "
    "Sitemax" + EN + "QuickBooks bridge.",
    "**Owner Accountability Document and Delegation Register.** What Trent keeps, "
    "what he has handed over, and the three-stage ladder on which hiring, "
    "discipline and termination authority advance on conditions, with reversal triggers.",
    "**Operating Cadence v3, Vacation Policy, Working Genius.** Meeting rhythm "
    "rebuilt seat by seat; vacation policy effective 15 November 2026 with the "
    "announcement drafted; team map showing where invention sits.",
    "**Alberta corporate structure and cost allocation memos.** The analysis behind "
    "staying a BC company, and the hybrid method for splitting shared costs so "
    "Calgary does not look unprofitable by construction in year one.",
    "**Offer letters and the service commission plan.** Regional Manager, Metro "
    "Vancouver and Service and Warranty Lead appointments on paper; a commission "
    "plan for the service book.",
    "**The student consulting program.** 700 hours from the Trinity Student "
    "Consulting Association, October 2026 to April 2027, funded and directed by "
    "JIRAH for Genesis, on fifteen tasks from the Report: SOP close-out and "
    "adoption testing, safety gap check and manual, KPI list, bid log and pipeline "
    "forecast, monthly review pack, variance pilot, apprentice tracker, service "
    "procedures, service contract list, Alberta readiness scorecard, onboarding "
    "program, scorecard of all 41 plan items.",
]

BEHIND = [
    "**Calgary estimator hire.** Committed: by March 2026 (Report); Phase 2, Q3 2026 "
    "(Alberta Plan). At 2 November: posting live since July, no hire; Summit widened "
    "the ask to two estimators. Moves it: Alberta trip, one-on-ones with staff who "
    "have expressed Calgary interest, Charles's network, the $2,500 referral bonus, "
    "a hiring scorecard before the offer. Owner: Trent, 31 December 2026.",
    "**Safety program.** Committed: Months 2" + EN + "4, Critical, pre-Alberta. "
    "Status: one energized-work procedure issued; no manual, no training, no named "
    "representative. Moves it: student gap check (October), manual and permit forms "
    "(December), training and tracker; Trent names the owner. Owner: Trent and the "
    "student team, December 2026.",
    "**KPI set, bid log, monthly financial review.** Committed: Months 1" + EN + "2. "
    "Status: KPI set not defined, bid log not started, one monthly financial update "
    "to Trent agreed at the Summit. Moves it: student finance team (bid log 6 "
    "November, KPI list November, review pack January" + EN + "February); first "
    "monthly update from Tanya in November. Owners: Tanya, Trevor and the student "
    "team, November 2026 to February 2027.",
    "**Location-level P&L, cash reserve, Alberta budget.** Committed: Months "
    "6" + EN + "9; Alberta Plan prerequisites. Status: classes in QuickBooks, "
    "methodology issued, not yet monthly; no reserve earmark or Alberta budget on "
    "record. Moves it: Tanya's ninety-day commitment; accountant session on the "
    "allocation model; Alberta budget approved before the hire starts. Owners: "
    "Tanya and Trent, December 2026.",
    "**SOP adoption.** Committed: Month 6, SOPs in use across BC. Status: issued and "
    "owned, 150 open questions, no measure of use. Moves it: close the questions "
    "and reissue as v1.1 (November); test three procedures for 80 percent adherence "
    "(January" + EN + "February); load the library into the Operating System. "
    "Owners: SOP owners, student team, JIRAH, February 2027.",
    "**Operating System go-live and handoff.** Committed: Month 6, tools handed to "
    "an internal champion. Status: not live; Trent took ownership of driving it to "
    "launch at the Summit. Moves it: deploy on the Genesis server after the "
    "Microsoft 365 migration; feedback gated to Trent, Trevor and Tanya; two-week "
    "iteration waves; shared development environment for the champion. Owners: "
    "Trent and JIRAH; go-live date set at the November session (see section 10).",
    "**Scheduled or deferred by design.** Onboarding program (student, April 2027); "
    "service contract list (student, March 2027); keyman insurance quotes (Trent); "
    "performance review template (before October 2027); mission, vision and values "
    "and the meetup cadence (next quarterly leadership meeting); binder templates "
    "superseded by the Operating System project record. By April 2027.",
]

MILESTONES = [
    "**Month 3 (21 July 2026).** Core SOPs drafted" + D + "met (twelve drafts in "
    "May, twenty documents in August). Roles and decision rights written" + D + "met, "
    "three weeks late (19 August). AI piloted on estimating and project "
    "management" + D + "met (build sessions 1 June; modules three-quarters built by "
    "26 June). Cash reserve plan reviewed with the accountant" + D + "not met.",
    "**Month 6 (21 October 2026).** SOPs in use across BC" + D + "partly (issued "
    "and owned; adoption test Q1 2027). Regional Manager model working" + D + "met "
    "(two seats filled; the Metro Vancouver rollout still has to be said plainly to "
    "that team). Alberta role description and hiring scorecard" + D + "partly "
    "(posting live; scorecard not built). BC estimating capacity plan "
    "moving" + D + "partly (seat, assemblies rebuild, two hires committed, none "
    "made). AI tools handed to an internal champion" + D + "not met.",
    "**Month 9 (21 January 2027).** Alberta hire onboarded, Calgary relationships "
    "warmed, service in the strategy, first Alberta bids" + D + "at risk on the hire "
    "and the bids; relationships warming; service seat exists; first bids unlikely "
    "before Q2 2027.",
    "**Month 12 (21 April 2027).** Active Calgary bidding rhythm; less Trent time in "
    "the day to day; 2027 plan built together" + D + "bidding rhythm depends on a "
    "hire by year end; the structure for Trent's shift is in place and measured by "
    "the Delegation Register; the 2027 plan is proposed in section 9.",
]

NEXT = [
    "**November 2026.** Student fall midpoint (3 November); bid log (6 November); "
    "tracker of all 41 plan items (13 November); vacation window opens "
    "(15 November); first monthly financial update from Tanya; Trent's Alberta trip "
    "and all-staff communication of the leadership structure; safety gap check. "
    "JIRAH: decision-making tree, thirty-day resurfacing of Summit commitments, "
    "hiring scorecard, Operating System go-live date.",
    "**December 2026.** Student fall readout to Trent (1 December); safety manual "
    "and permit forms; KPI list; SOP questions closed and v1.1 reissued; Alberta "
    "budget and cash reserve earmark confirmed; ninety-day commitments close "
    "(31 December): estimator offer, third senior controls technologist settled, "
    "location-level P&L in the monthly routine.",
    "**January" + EN + "February 2027.** Month 9 check-in (21 January); quarterly "
    "leadership meeting opening against the Summit recap page; winter student term "
    "from 11 January (SOP adoption test, monthly review pack, variance pilot, "
    "safety training); renewal conversation opens; JIRAH tables the second-year "
    "proposal.",
    "**March" + EN + "April 2027.** Service contract list and renewal calendar; "
    "Alberta readiness scorecard; onboarding program; student final readout "
    "(27 April); Month 12 (21 April): the 2027 plan built together; renewal terms "
    "agreed by 21 March 2027.",
]

YEAR_TWO = [
    "**Alberta from soft launch to operating region.** Phases 3 and 4 and the gates "
    "as designed: estimator in seat, relationships activated, controlled bid "
    "selection, first wins, then the Calgary pod and the monthly visit rhythm.",
    "**Measurement.** Monthly KPI scorecard, quarterly regional reviews on "
    "location-level profit and loss, a defined win-rate method, SOP adherence "
    "measured rather than assumed.",
    "**The Operating System in production.** Launched, integrated with Outlook, "
    "QuickBooks and Procore in sequence, handed to Genesis to self-manage by "
    "mid-2027, with the SOP library and job descriptions living inside it.",
    "**People system, round two.** Position agreements for the leadership team, "
    "field-tier rollout, onboarding program in use, first full October review "
    "cycle, Technical and Engineering Lead seat activated, a named safety officer.",
    "**Leadership rhythm.** Quarterly leadership meetings held, the second "
    "Leadership Summit in October 2027, the 2028 plan built from the scorecard.",
    "**The owner's shift.** Delegation advancing stage by stage on its conditions, "
    "business development transferring account by account at the October review, "
    "Trent's time moving to Alberta and the market.",
]

SINCE = [
    "**Calgary estimator (3 November).** James accepted the third-estimator seat, "
    "Calgary; relocation after his April wedding, most likely summer 2027; hands-on "
    "Kelowna training first. Jay is the likely project-manager backfill (Lance "
    "consulted first). Trent expects Alberta to land no more than one quarter "
    "behind, with end of Q2 2027 possible. James's package (wage, moving allowance, "
    "role, expectations) was Trent's item for the week of 16 November; the staff "
    "announcement follows.",
    "**Calgary market (17 November).** BAS, the largest Honeywell contractor in "
    "Calgary, treats controls as a complement to its electrical business and is not "
    "expanding it; Canada Controls sees no issue with Genesis entering; Alberta "
    "Health Services accepts any system that integrates. Trent's target: largest "
    "Honeywell contractor in Calgary within two years. Calgary journeyman benchmark "
    "$48 per hour; Trent is building a single-baseline wage scale.",
    "**Engagement (3 November).** Trent affirmed continuing under the current "
    "agreement to April 2027, with the Operating System piece reducing after its "
    "late-January go-live; the May-onward conversation happens in February or March "
    "2027 at about the same monthly budget. Biweekly 30-minute one-on-ones between "
    "Joshua and Trevor, Tanya, Lance and Derrick requested.",
    "**Operating System (3 November).** Jason estimates eight working weeks to go "
    "live on finance, bid / estimating and project management: mid-to-late January "
    "2027, with end of January held as the buffer.",
    "**Annual review (16" + EN + "17 November).** Reviewer guide and three-part "
    "Annual Review form drafted and walked with Trent; reviews delegated to Regional "
    "Managers and the Lead Estimator; Trent pilots with Trevor before the fillable "
    "PDF is built. This closes the performance review template line in section 6.",
    "**Job descriptions (16 November).** All sixteen live in Rascal, without "
    "compensation paragraphs by Trent's preference. Two seats still to define: "
    "Controls Technologist and Anita's controls designer seat.",
    "**Commission plan (3 and 17 November).** November drafts A and B carry the "
    "annual target and the leadership-path principle; the choice sits with Trent "
    "and Derrick after Derrick speaks with Nathan (week of 23 November).",
    "**Safety (3 November).** Mapped within 90 days, no later than 120; Jay has "
    "expressed interest in the safety officer role; allocation to be set with Lance "
    "before assignment.",
    "**Communication (17 November).** Year-end summary to all staff from Trent, "
    "plus a standing rule: an early notice when work is in progress, then the full "
    "announcement when it is final.",
]


# ---------------------------------------------------------------- build

def main():
    doc = new_genesis_doc(footer=False)
    genesis_footer(doc.sections[0])

    normal = doc.styles["Normal"]
    normal.paragraph_format.space_after = Pt(3)
    normal.paragraph_format.line_spacing = 1.0

    title(doc, "GENESIS BUILDING CONTROLS " + EN + " ENGAGEMENT REVIEW")
    subtitle(
        doc,
        "Point-form edition  |  Progress against the Strategic Report and the "
        "Alberta Expansion Plan  |  Review dated 2 November 2026; updates to "
        "24 November  |  Prepared by JIRAH Growth Partners",
    )

    section(doc, "1. The Short Version")
    bullets(doc, SHORT_VERSION)

    heading(doc, "2. What Was Committed")
    bullets(doc, COMMITTED)

    heading(doc, "3. Scorecard by Action Plan")
    body(doc, "The Report's six action plans carry 41 deliverables. Status words "
              "are those used in the 2 November review.")
    for head, items in SCORECARD.items():
        subheading(doc, head)
        bullets(doc, items)

    heading(doc, "4. The Alberta Expansion Plan")
    body(doc, "The Plan's rule was readiness before speed. Phase 1 was delivered; "
              "Phase 2 slipped one quarter because the estimator hire had not landed. "
              "A slip, not a change of direction.")
    bullets(doc, ALBERTA_PHASES)
    subheading(doc, "Prerequisites still to be put in place")
    bullets(doc, ALBERTA_PREREQS)

    heading(doc, "5. Delivered Beyond the Plan")
    bullets(doc, EXTRAS)

    heading(doc, "6. Behind Plan, and What Moves Each Item")
    bullets(doc, BEHIND)

    heading(doc, "7. Retainer Milestone Check")
    bullets(doc, MILESTONES)

    heading(doc, "8. Next Steps, November 2026 to April 2027")
    bullets(doc, NEXT)

    heading(doc, "9. Looking Past April 2027")
    bullets(doc, YEAR_TWO)
    subheading(doc, "Decision requested")
    body(doc, "Confirm by 21 March 2027 whether to renew for a second twelve-month "
              "term. JIRAH tables the second-year proposal in January 2027, after "
              "the Month 9 check-in.")

    heading(doc, "10. What Has Moved Since 2 November")
    bullets(doc, SINCE)

    note(doc, "Evidence for every status is on file in the Genesis client folder: the "
              "Final deliverables, the weekly trackers and meeting notes, the SOP "
              "library, the Summit recordings and recap, the student program "
              "charters, and the 3 and 17 November session recordings.")

    force_field_update(doc)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    print("Wrote:", OUT_PATH)
    if "--no-open" not in sys.argv:
        os.startfile(OUT_PATH)


if __name__ == "__main__":
    main()
