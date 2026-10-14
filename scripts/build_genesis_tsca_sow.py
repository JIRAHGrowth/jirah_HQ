"""
Build the Statement of Work between JIRAH Growth Partners and the Trinity
Student Consulting Association (TSCA, Trinity Western University) for student
teams working the Genesis Building Controls strategic plan.

v3 (6 Oct 2026) on Joshua's direction after reviewing v2:
  * Six pages. v2 ran to fourteen and read as daunting. This is the
    presentation copy; the fuller v2 stays on file for questions.
  * Status and sequence updated from the 1-2 October Leadership Summit
    (four Fireflies session summaries plus the Summit Recap v1). What moved:
      - Cash flow is healthy ($950K profit YTD, positive cash, $9.7M in
        contracts). The 13-week cash forecast drops to the backlog.
      - Tanya committed to monthly financial reporting and location-level
        P&L; QuickBooks location classes are in. The student task becomes
        the review pack template, not the reporting itself.
      - Estimating is the binding constraint. Trent is recruiting estimators
        for Calgary and Vancouver. Bid log widens into a pipeline forecast
        (closed bids, likely awards, expected starts), which Joshua owns.
      - A missed apprentice raise exposed a tracking gap. Tanya now owns
        apprentice hours, schooling and pay progression. New task C7.
      - Safety still has no named owner; regional managers hold it. The
        three safety tasks stay funded.
      - Monthly project reviews (labour and material variance, data by the
        10th) were agreed. B5 project variance pilot moves into the funded
        plan.
  * Grade-10 reading level kept from v2. $25/hour, 100 hours a month,
    October 2026 to April 2027. One hour figure per task. Every month sums
    to exactly 100 hours (asserted at build).

Sources (all in 01 - Clients/Active/Genesis Systems/ unless noted):
  07 - Deliverables/Final/Genesis Building Controls Strategic Report.docx
  07 - Deliverables/Final/Alberta Expansion Plan.docx
  08 - Monthly Retainer/Monthly Meetings/2026-07-14-Q3-90-Day-Priority-List-v1.1.html
  08 - Monthly Retainer/SOP and Job Desc/ (Ops Library v1.0, question packs, master list)
  07 - Deliverables/Drafts/2026-08-19-Genesis-Org-Architecture-CLIENT-v1.html
  07 - Deliverables/Drafts/Genesis-Leadership-Summit-Recap-v1.docx
  ~/Downloads/Genesis Leadership Summit Recordings/ (Fireflies summaries, 1-2 Oct)

Run:
    python scripts/build_genesis_tsca_sow.py
"""

import os
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    FONT, MUTED, new_genesis_doc, title, subtitle, subsection,
    body, bullet, make_table,
)

OUT_PATH = (
    ACTIVE_CLIENTS
    / "Genesis Systems"
    / "07 - Deliverables"
    / "Drafts"
    / "Genesis-TSCA-Statement-of-Work-v3.docx"
)
assert_no_legacy_segment(OUT_PATH)

NAVY = RGBColor(0x1F, 0x33, 0x52)

RATE = 25
HOURS_PER_MONTH = 100
MONTHS = 7  # Oct 2026 to Apr 2027


def section(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text.upper())
    r.bold = True
    r.font.name = FONT
    r.font.size = Pt(11.5)
    r.font.color.rgb = NAVY


def meta(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.name = FONT
    r.font.size = Pt(9.5)
    r.font.color.rgb = MUTED


# ---------------------------------------------------------------------------
# Funded tasks. Order is the order they start. Hours are total for the task.
# Columns: ID, task (with who you work with), done when, hours, month(s), priority
# ---------------------------------------------------------------------------

FUNDED = [
    ["G1",
     "**Plan scorecard.** One tracker for all 41 plan items and the Alberta readiness gates: "
     "status, owner, proof, next step. Updated monthly and handed to JIRAH. Works with JIRAH "
     "weekly, Trent 30 minutes a month.",
     "First version accepted by JIRAH within two weeks of kickoff. Updated every month to April "
     "with a one-page note on what moved.",
     "66", "Oct to Apr", "Critical"],
    ["F1",
     "**Safety gap check.** Compare Genesis safety practice today with WorkSafeBC and Alberta "
     "rules for an electrical and controls contractor. Works with the Regional Managers, who "
     "hold safety until a safety officer is named.",
     "A ranked gap list reviewed by both Regional Managers.",
     "35", "Oct", "Critical"],
    ["A1",
     "**Close the SOP questions.** Genesis has 20 written procedures (SOPs) and 150 open "
     "questions on them. Get the answers, write them down, re-issue the changed SOPs. Works "
     "with Trent, Lance, Derrick, Tanya and Trevor in sessions JIRAH books.",
     "100 of 150 questions answered with owner initials. 10 SOPs re-issued as version 1.1 with "
     "the sign-off box filled in.",
     "60", "Oct to Nov", "Critical"],
    ["B1",
     "**KPI list.** A KPI is a number a company tracks to see if it is on plan. Define the five to "
     "seven KPIs Genesis reviews monthly, with formula, data source, owner and target. The summit "
     "set the measures by role; this task makes them countable. Works with Tanya and Trevor.",
     "Trent and Tanya sign the list. Last three months calculated for every KPI that has data.",
     "45", "Nov", "Critical"],
    ["B2",
     "**Bid log and pipeline forecast.** Record every bid: project, type, size, contractor, "
     "estimator, date, result. Add the forecast view the summit asked for: closed bids, likely "
     "awards, expected start dates, and the workload they bring. Works with Trevor.",
     "Last 90 days of bids filled in. First monthly pipeline view produced. Field list handed to "
     "Jason for the Operating System.",
     "38", "Nov to Dec", "High"],
    ["F2",
     "**Safety manual and permit forms.** Adapt a recognized small-employer safety manual to "
     "Genesis. Build the lockout-tagout and working-at-height permit forms. Works with the "
     "Regional Managers and Trent.",
     "Manual version 1 and both forms reviewed by Genesis and checked by a qualified safety "
     "consultant Genesis hires. Nothing is used in the field before that check.",
     "60", "Dec", "Critical"],
    ["B3",
     "**Monthly review pack.** Tanya now sends Trent one financial update a month. This task "
     "builds the standard pack and agenda around it: profit and loss, receivables by age, cash, "
     "unbilled work, margin on the five biggest projects, the KPI page, and the first "
     "location-level view. Works with Tanya.",
     "Two months in a row produced from the template and used in the monthly meeting.",
     "35", "Jan to Feb", "High"],
    ["B5",
     "**Project variance pilot.** The summit agreed project managers will review labour and "
     "material against the estimate every month. Build the template (work buckets, labour cost "
     "not just hours, material bought versus estimated) and run it on two live projects. Works "
     "with a Project Manager, Trevor and Tanya.",
     "Two projects tracked for eight weeks. A variance report with the gaps named and how sure "
     "you are about each.",
     "45", "Jan to Mar", "High"],
    ["A2",
     "**Are the SOPs being used?** Test three procedures on real work in one region: foreman "
     "time tracking, award-to-kickoff handoff, service site verification. Check weekly whether "
     "the steps were followed. Works with a Regional Manager, Charles and Hayden.",
     "Six weeks of weekly results, at 80% or better by week six. A short report with fixes, "
     "accepted by the Regional Manager.",
     "50", "Jan to Feb", "Critical"],
    ["F3",
     "**Safety training and tracker.** New-hire safety orientation, yearly refresher outline, "
     "toolbox-talk calendar, quarterly safety meeting agenda, and a tracker of who has done what. "
     "Works with the Regional Managers and Tanya.",
     "Orientation delivered once. Tracker lists every field employee.",
     "32", "Jan to Feb", "High"],
    ["C7",
     "**Apprentice tracker.** An apprentice finished school in July and his raise was missed "
     "because no one tracked it. Tanya now owns apprentice hours, schooling and pay steps. Build "
     "the tracker and the reminder rhythm. Works with Tanya and the Project Managers.",
     "Every apprentice listed with hours, school dates and next pay step. Tanya runs it once "
     "unaided.",
     "20", "Jan to Feb", "High"],
    ["A3",
     "**Service SOPs from visits at Trinity Western.** Genesis holds the controls contract at "
     "TWU. Shadow Genesis technicians on campus and write three procedures from what you see: "
     "quarterly preventive maintenance, software-agreement renewals, and after-hours service "
     "intake. Works with Nathan, Hayden and Derrick. Genesis arranges access with TWU Facilities.",
     "Three SOPs in Genesis format, reviewed by Nathan and Derrick, at least one issued as "
     "version 1.0.",
     "60", "Mar to Apr", "High"],
    ["D1",
     "**Service contract list.** Every service and maintenance contract: client, site, term, "
     "renewal date, yearly value, contact. Renewal calendar with 60-day reminders. Works with "
     "Nathan and Tanya.",
     "List complete and Nathan signs as owner. Field list handed to Jason.",
     "30", "Mar", "Critical"],
    ["E1",
     "**Alberta readiness scorecard.** The Alberta Plan lists what must be true before Genesis "
     "hires in Calgary and before it bids there. Score each item with proof. Works with Trent.",
     "Scorecard reviewed with Trent in March and updated with proof in April.",
     "35", "Mar to Apr", "Critical"],
    ["C1",
     "**Onboarding program.** A 90-day checklist for each kind of hire (field, technologist, "
     "estimator, office), a day-one kit, and 30, 60 and 90-day check-in scripts, with a remote "
     "version for the Calgary estimator. Works with Tanya and a Regional Manager.",
     "Approved by Tanya and one Regional Manager. Ready for the first Calgary hire.",
     "37", "Apr", "High"],
]

PLAN = [
    ("Oct", [("Kickoff and charters", 6), ("G1 scorecard first version", 30),
             ("F1 safety gap check", 35), ("A1 SOP questions, part one", 29)]),
    ("Nov", [("Check-ins", 8), ("G1 update", 6), ("A1 SOP questions, part two", 31),
             ("B1 KPI list", 45), ("B2 bid log, start", 10)]),
    ("Dec", [("Check-ins (exams)", 6), ("G1 update and fall readout", 6),
             ("F2 safety manual and forms", 60), ("B2 bid log, finish", 28)]),
    ("Jan", [("Check-ins", 8), ("G1 update", 6), ("B3 review pack, month one", 20),
             ("B5 variance pilot, start", 20), ("A2 SOP use test, weeks 1 to 3", 25),
             ("F3 safety training, start", 11), ("C7 apprentice tracker, start", 10)]),
    ("Feb", [("Check-ins", 8), ("G1 update", 6), ("B3 review pack, month two", 15),
             ("B5 variance pilot, continue", 15), ("A2 SOP use test, weeks 4 to 6", 25),
             ("F3 safety training, finish", 21), ("C7 apprentice tracker, finish", 10)]),
    ("Mar", [("Check-ins", 8), ("G1 update", 6), ("B5 variance report", 10),
             ("A3 TWU service SOPs, observe and draft", 40), ("D1 service contract list", 30),
             ("E1 Alberta scorecard, start", 6)]),
    ("Apr", [("Check-ins", 8), ("G1 final update and readout", 6),
             ("A3 TWU service SOPs, review and issue", 20), ("E1 Alberta scorecard, finish", 29),
             ("C1 onboarding program", 37)]),
]

BACKLOG = [
    ["B4", "13-week cash forecast and holdback list (dropped from funded: cash flow is now healthy)", "45"],
    ["A4", "Six more SOPs from the candidates list, 22 hours each", "132"],
    ["A5", "Field coordination: crew board, stock levels, truck kit", "50"],
    ["B7", "Owner time audit: what still reaches Trent, and why", "35"],
    ["C2", "Performance review template and career ladder (summit set the timelines)", "45"],
    ["C3", "Communication rules: channels, urgency, escalation", "25"],
    ["C5", "Mission, vision, values and a hiring scorecard", "45"],
    ["D2", "Past-client database and top-30 service targets", "45"],
    ["D3", "Three priced service packages", "45"],
    ["D6", "Service quote-to-install turnaround study", "35"],
    ["E2", "Alberta wage benchmarks, six to eight roles", "35"],
    ["E3", "Shared services model: what stays in Kelowna", "25"],
    ["E4", "Calgary prospect list, verified and grown to 50", "45"],
    ["D5", "Service revenue baseline, twelve months", "25"],
    ["A6", "Project binder templates by project type", "35"],
    ["B8", "One-page KPI dashboard", "35"],
    ["E6", "Calgary hire first 90 days plan", "30"],
    ["D4", "Service upsell field form", "25"],
    ["E5", "Alberta registration and licence tracker", "25"],
    ["B6", "Supplier terms and early-pay discounts", "18"],
    ["E7", "Alberta year-one budget refresh", "18"],
    ["A7", "SOP review cycle", "15"],
    ["C4", "Employee referral program", "12"],
    ["C6", "Team meetups", "12"],
]


def build():
    doc = new_genesis_doc()
    normal = doc.styles["Normal"]
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.line_spacing = 1.0

    title(doc, "STATEMENT OF WORK")
    subtitle(doc, "Student consulting support for the Genesis Building Controls growth plan")
    meta(doc, "JIRAH Growth Partners  |  Trinity Student Consulting Association, Trinity Western "
              "University  |  For the benefit of Genesis Building Controls Ltd.")
    meta(doc, "Version 3  |  6 October 2026  |  October 2026 to April 2027")

    # ------------------------------------------------------------------ 1
    section(doc, "1. What this is")
    body(doc,
         "This is an agreement between JIRAH Growth Partners (JIRAH) and the Trinity Student "
         "Consulting Association (TSCA). It says what student teams will do, how long it will take, "
         "what it costs, and how we will know it is done.")
    body(doc,
         "The work is for Genesis Building Controls (Genesis), a building controls company in "
         "Kelowna and Surrey with about 35 staff. JIRAH is the outside team that helps the owner, "
         "Trent Novakowski, run his growth plan. JIRAH directs the student work and is the one door "
         "into Genesis. Trent accepts finished work through JIRAH.")
    body(doc,
         "Genesis holds the building controls contract at Trinity Western. Its technicians are on "
         "campus from time to time for maintenance and service. Students can watch that work on "
         "their own campus and write down how it is done. Students never speak for Genesis to TWU "
         "Facilities or to any Genesis client.")

    # ------------------------------------------------------------------ 2
    section(doc, "2. The plan, and where it stands")
    body(doc,
         "Genesis sold $6.1 million last year and wants $10 million by the end of 2028, by opening "
         "in Calgary and growing its service business. JIRAH's plan for getting there has 41 items "
         "in six parts: write down how the work is done, make roles clear, keep good people, see "
         "the numbers, grow service, and get ready for Alberta. The full plan goes to every student "
         "who signs the confidentiality form.")
    body(doc,
         "Genesis held its first leadership summit on 1 and 2 October 2026. The table shows where "
         "the plan stands after it. Task G1 re-checks every line in the first two weeks.")
    make_table(
        doc,
        ["Done or well under way", "Still open (where students focus)"],
        [
            ["Leadership team of four named, with job descriptions signed. Regional Managers in "
             "Metro Vancouver and the Okanagan. Who decides what is written down.",
             "Safety program. No manual, no training, no named owner. A critical risk and a "
             "must-do before Alberta."],
            ["20 written procedures issued in August. 150 open questions on them are not yet "
             "answered, and no one measures whether the steps are followed.",
             "The numbers. No KPI list, no bid log, no project-level view of labour and material "
             "against the estimate."],
            ["Cash flow is healthy: $950,000 profit so far this year, $9.7 million in contracts, "
             "positive cash. Tanya will send Trent one financial update a month.",
             "Service business. Nathan holds the seat, but there is no list of service contracts, "
             "no renewal calendar, and no service procedures."],
            ["Genesis Operating System (custom software) is built for estimating and projects. "
             "Trent is driving it to launch.",
             "Alberta. Trent is recruiting a Calgary estimator. The readiness checklist in the "
             "Alberta Plan is not scored."],
            ["Alberta company setup decided: stay a BC company, register in Alberta.",
             "People programs. No onboarding, no apprentice tracking (a raise was missed in July), "
             "no review template."],
        ],
        col_widths_in=[3.35, 3.35],
    )

    # ------------------------------------------------------------------ 3
    section(doc, "3. Budget and hours")
    total = HOURS_PER_MONTH * MONTHS
    make_table(
        doc,
        ["Rate", "Monthly cap", "Period", "Total"],
        [[f"${RATE} per student hour",
          f"{HOURS_PER_MONTH} hours (${HOURS_PER_MONTH * RATE:,})",
          "October 2026 to end of April 2027",
          f"{total} hours (${total * RATE:,})"]],
        col_widths_in=[1.5, 1.6, 2.1, 1.5],
    )
    body(doc,
         "Hours include task work, meetings with Genesis and JIRAH, time on campus at TWU, and "
         "the weekly status note. Travel to Surrey is not billed. The 100-hour cap is firm; unused "
         "hours move to a later month only if JIRAH agrees in writing. TSCA invoices JIRAH at the "
         "end of each month with hours by task and by student. JIRAH pays within 15 days. If a "
         "task is running over, the team says so at the weekly check-in and JIRAH decides whether "
         "to add hours, trim the task, or stop it.")

    # ------------------------------------------------------------------ 4
    section(doc, "4. The plan, month by month")
    body(doc,
         "The full menu is 38 tasks and about 1,650 hours. The budget is 700. We funded 15 tasks "
         "in this order: safety first, then the numbers, then proving the procedures are used, "
         "then service and Alberta, then onboarding before the Calgary hire. The scorecard runs "
         "the whole time. The rest of the menu is in Section 6.")
    rows = []
    grand = 0
    for label, lines in PLAN:
        mt = sum(h for _, h in lines)
        assert mt == HOURS_PER_MONTH, (label, mt)
        grand += mt
        rows.append([label, "  |  ".join(f"{t} ({h})" for t, h in lines), str(mt)])
    rows.append(["Total", "15 tasks plus check-ins and two readouts", str(grand)])
    make_table(doc, ["Month", "Work (hours)", "Hours"], rows, col_widths_in=[0.6, 5.5, 0.6])

    # ------------------------------------------------------------------ 5
    section(doc, "5. The 15 funded tasks")
    body(doc,
         "Hours are the total for the task. Critical means Genesis is exposed while it stays open. "
         "High means it unblocks other work. Each task names the Genesis people you work with; "
         "JIRAH books that time for you.", justify=False)
    make_table(
        doc,
        ["ID", "The task, and who you work with", "It is done when", "Hours", "When", "Priority"],
        FUNDED,
        col_widths_in=[0.4, 2.75, 2.05, 0.45, 0.6, 0.55],
    )

    # ------------------------------------------------------------------ 6
    section(doc, "6. Next in line if hours free up")
    body(doc,
         "In the order JIRAH would start them. About 950 hours in total. A team may propose one of "
         "these instead of a funded task if they can show JIRAH a good reason.", justify=False)
    half = (len(BACKLOG) + 1) // 2
    left, right = BACKLOG[:half], BACKLOG[half:]
    rows = []
    for i in range(half):
        l = left[i]
        r = right[i] if i < len(right) else ["", "", ""]
        rows.append([l[0], l[1], l[2], r[0], r[1], r[2]])
    make_table(doc, ["ID", "Task", "Hrs", "ID", "Task", "Hrs"], rows,
               col_widths_in=[0.4, 2.55, 0.4, 0.4, 2.55, 0.4])

    # ------------------------------------------------------------------ 7
    section(doc, "7. How the work runs")
    bullet(doc, "**Teams.** Two to four students. Every task has at least two people on it. Each team writes a one-page charter within three business days of kickoff: which tasks, hours each person commits, which Genesis people they need, and the first two weeks of work. JIRAH approves charters and books Genesis time before work starts.")
    bullet(doc, "**Weekly.** Each team meets the JIRAH lead for 30 minutes. Before the meeting the team sends a one-page note: done last week, in progress this week, planned for the next two weeks, blocked. Students do not email Genesis staff directly unless JIRAH has opened that channel for the task.")
    bullet(doc, "**Milestones.** Midpoint reviews with JIRAH in early November and early March. Readouts to Trent on 1 December and 27 April, twenty minutes per team, finished work in hand.")
    bullet(doc, "**Standards.** Every finding says how sure you are (Very High, High or Medium, where one interview is Medium). Recommendations are ranked, point to the plan item, and name a Genesis owner and date. Procedures use the Genesis SOP format JIRAH gives you at kickoff. Numbers beat adjectives. Nothing is handed in with a blank in it. Only Genesis sign-off makes a task Delivered.")
    bullet(doc, "**Acceptance.** A task is finished when its finish line is met, the Genesis owner signs it off, and JIRAH's quality check passes. We count tasks finished, not hours spent. Target by April: all 15 funded tasks finished, at least 12 accepted on the first pass.")

    # ------------------------------------------------------------------ 8
    section(doc, "8. What is not in scope")
    body(doc,
         "HR policy, the employee handbook, employment law and firing decisions (Genesis uses an "
         "outside HR consultant). Legal, tax and banking advice. Anyone's pay, commission or offer "
         "letter. Touching any control system or client site; at TWU students watch only. Contacting "
         "prospects, clients or candidates in Genesis's name. Writing software for the Operating "
         "System; students may hand Jason Lotoski a list of fields. Safety material is preparation "
         "only until Genesis and a qualified safety consultant have checked it.")

    # ------------------------------------------------------------------ 9
    section(doc, "9. Confidentiality and ownership")
    body(doc,
         "Every student signs JIRAH's confidentiality form before receiving anything; TSCA signs as "
         "the association. On signing, students get the plan, the Alberta Plan, the procedures "
         "library, the org structure and the job descriptions. Financial summaries, bid and job "
         "lists and contract lists come through JIRAH for a named task. Pay, commission, offer "
         "letters, meeting recordings and anything about a named employee are never shared. "
         "Material stays in the shared workspace JIRAH sets up and is returned or deleted at the "
         "end. All work belongs to Genesis on delivery. With JIRAH's written OK, students may "
         "describe the project in applications without the client name or numbers.")

    # ------------------------------------------------------------------ 10
    section(doc, "10. People and dates")
    make_table(
        doc,
        ["Who", "Role"],
        [
            ["Joshua Marshall, JIRAH, Principal and Founder", "Directs the work, approves charters, runs check-ins, books Genesis time, checks quality, runs readouts."],
            ["Jason Lotoski, JIRAH, Senior Consultant", "Takes field lists from B2 and D1 into the Operating System. Arranges financial data extracts."],
            ["Trent Novakowski, Genesis Owner", "Accepts finished work through JIRAH. Monthly scorecard review."],
            ["Genesis task owners", "Derrick and Lance (Regional Managers), Tanya (Office Manager), Trevor (Lead Estimator), Nathan (Service and Warranty), Charles, Hayden. Named on each task."],
            ["TSCA project lead", "Named at signing. Forms teams, confirms hours, tells JIRAH early if capacity drops."],
        ],
        col_widths_in=[2.3, 4.4],
    )
    make_table(
        doc,
        ["Date", "What happens"],
        [
            ["Tue 13 Oct 2026", "Agreement signed. Confidentiality forms in. Kickoff briefing, 90 minutes. Teams formed."],
            ["Fri 16 Oct 2026", "Charters due. JIRAH approves by Tue 20 Oct and books Genesis sessions."],
            ["Tue 27 Oct 2026", "G1 scorecard first version accepted."],
            ["Tue 3 Nov / Tue 1 Dec 2026", "Fall midpoint review / fall readout to Trent."],
            ["Mon 11 Jan 2027", "Winter term starts. New charters if teams change."],
            ["Tue 2 Mar / Fri 23 Apr 2027", "Winter midpoint review / final deliverables and sign-offs complete."],
            ["Tue 27 Apr 2027", "Final readout to Trent and JIRAH."],
        ],
        col_widths_in=[1.9, 4.8],
    )
    body(doc,
         "Tuesdays are Trent's standing meeting with JIRAH, so sign-offs and readouts use time he "
         "already holds. Either party may end this agreement on two weeks' written notice; work in "
         "progress is handed over with notes, and Section 9 survives.", justify=False)

    # ------------------------------------------------------------------ 11
    section(doc, "11. Sign-off")
    make_table(
        doc,
        ["JIRAH Growth Partners", "Trinity Student Consulting Association", "Genesis Building Controls Ltd."],
        [
            ["Name: Joshua Marshall", "Name:", "Name: Trent Novakowski"],
            ["Signature:", "Signature:", "Signature:"],
            ["Date:", "Date:", "Date:"],
        ],
        col_widths_in=[2.23, 2.24, 2.23],
    )

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_PATH))
    print(f"Saved: {OUT_PATH}")
    try:
        os.startfile(str(OUT_PATH))
    except Exception:
        pass


if __name__ == "__main__":
    funded_hours = sum(int(t[3]) for t in FUNDED)
    plan_hours = sum(h for _, lines in PLAN for _, h in lines)
    assert plan_hours == HOURS_PER_MONTH * MONTHS, plan_hours
    # Every funded task's hours must equal the sum of its month lines.
    for t in FUNDED:
        tid = t[0]
        got = sum(h for _, lines in PLAN for name, h in lines if name.startswith(tid + " "))
        assert got == int(t[3]), (tid, got, t[3])
    print(f"Funded task hours: {funded_hours}, overhead: {plan_hours - funded_hours}, "
          f"total: {plan_hours}")
    build()
