"""
Build the v1 Technical & Engineering Lead JD as a docx, in Genesis
canonical format (scripts/jirah_docx.py).

This is a FUTURE seat. It is being written now so the carve-out from the
Regional Manager -- Okanagan is deliberate rather than improvised when
the seat activates.

Source material:
  - Senior-Controls-Technologist-v2.docx (the seat immediately below)
  - Transcript: "Technologist JD - Lance x Joshua", 2026-09-25 (69 min)
  - Genesis org architecture v3, locked 2026-08-19

Decisions from the 2026-09-25 review (Lance Carroll x Joshua Marshall):

  * TITLE. "Chief Engineer / Technical Lead" is retired. The seat is
    TECHNICAL & ENGINEERING LEAD. Joshua @10:47-13:05: the naming
    deliberately parallels Nathan's Service & Warranty Lead -- both are
    function leads "on the cusp" of the senior leadership table, and
    both scale into a manager-of-function seat as their teams grow
    across regions. Lance @13:00: "Technical and engineering lead --
    which is kind of like Nathan's service and warranty lead." Both
    tried and failed to find a single-word title (@12:19-13:00); two
    words is the accepted outcome.
  * IT IS A FUTURE SEAT. Lance @06:20 flagged that he had been
    conflating this role with the Senior Controls Technologist. The two
    are now explicitly separated: the Senior seat is the region's
    technical anchor (multiple instances, peer to the Project Managers
    per Lance @06:42); this seat is the firm's accountable owner of the
    engineering function.
  * REPORTING LINE. Reports to the Regional Manager -- Okanagan, who
    holds the function on an interim basis today. Joshua @21:49: "without
    somebody yet ready to take on the technical and engineering lead
    role, it sitting with you makes the most sense." Lance @22:15
    agreed. Joshua @22:19: it balances Derrick holding the Service &
    Warranty Lead, and both lead seats take the leadership table once
    they are filled and the volume is there.
  * APPOINTED, NOT POSTED. The seat is expected to be filled from the
    Senior Controls Technologist bench. Joshua @25:22 framed the
    Regional Manager's 1:1 and leadership-team work as how the successor
    surfaces: "finding out is one of the two going to potentially rise
    to the top for that technical and engineering lead."
  * HVAC CONTROLS DESIGN MOVES HERE. Lance @19:32: "the HVAC design is
    kind of a separate thing altogether that would be more directly
    under the technical lead." The Senior Controls Technologist bench
    splits new-construction vs support/service, not programming vs HVAC
    design (Lance @18:16, Joshua @19:01).
  * PLATFORM / VERSION DECISIONS. Lance @33:49: historically "the senior
    technologists make those -- they've just made the decision on their
    own," and @34:02: "having a discussion around that kind of thing at
    all is an improvement." The escalation trigger is impact, not
    dollars: building-owner approval, site shutdown, on-site attendance,
    or more than roughly an hour of staff time (@34:09-35:02). The RM is
    the endpoint; the Owner is involved only on large-scale issues
    (@35:17).
  * SOFTWARE LICENCE / SUBSCRIPTION posture. Lance @36:38-38:15: Trent
    historically resisted subscriptions; that has shifted. Lance's own
    threshold for the Senior seat is $20/month or ~$250/year. The
    higher threshold proposed here for the function-lead seat is a
    recommendation to confirm at appointment, not a decided number.
  * EXTERNAL PARTNERS route through the Project Manager; escalate when
    the engagement is outside the project's scope of work (@40:40,
    @41:16).
  * COMP: performance variable removed across the board (@47:14). Base +
    on-call per Genesis policy, phone $60/mo, vehicle = mileage per
    policy, PD included, October review with an April mid-year touch.
  * QUALIFICATIONS: AScT ahead of CET / RET (@51:16). Master's degree
    deliberately omitted -- Lance @52:25 reads it as overqualifying in
    the Canadian market.

OPEN ITEM (cover-note, not JD content): Joshua @01:04:30 flagged that
the IT Lead role-scope addendum currently sitting with Tobias may
consume enough capacity to affect whether he could take this seat. That
is being worked with Trent separately.

Output:
  [Genesis]/07 - Deliverables/Drafts/Technical-Engineering-Lead-v1.docx
"""

from pathlib import Path
import sys

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))
from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    EM, EN, LDQ, RDQ,
    title, subtitle, section, subsection, body, bullet, make_table,
    new_genesis_doc,
)

OUT_DIR = ACTIVE_CLIENTS / "Genesis Systems" / "07 - Deliverables" / "Drafts"
OUT_PATH = OUT_DIR / "Technical-Engineering-Lead-v1.docx"
assert_no_legacy_segment(OUT_PATH)


def build():
    doc = new_genesis_doc()

    title(doc, "TECHNICAL & ENGINEERING LEAD")
    subtitle(doc, "Genesis Building Controls  |  Function Lead  |  Seat Not Yet Active  |  v1")

    # === ABOUT THE ROLE ===
    section(doc, "About the Role")
    body(doc,
         "The Technical & Engineering Lead is the accountable owner of Genesis Building Controls' "
         "engineering and programming function across every region. Where the Senior Controls "
         "Technologist is the technical anchor of a region " + EM + " coordinator, reviewer, and "
         "selective doer " + EM + " the Technical & Engineering Lead carries the function itself: HVAC "
         "controls design as a discipline, the firm's platform strategy, the standards that make an "
         "Alberta job run on the same logic as a Kelowna job, and the depth and succession of the "
         "technologist bench.")
    body(doc,
         "The distinction is **accountability, not seniority of craft**. This seat is not defined as "
         "the best programmer at Genesis. It is the seat answerable for whether Genesis' engineering "
         "capability keeps pace with the firm's growth, and for whether the bench below it is getting "
         "deeper year over year.")
    body(doc,
         "The seat is the technical counterpart to the **Service & Warranty Lead**. Both are function "
         "leads: one step off the regional management line, each owning a discipline that spans "
         "regions. As each function reaches the depth and volume to warrant it, both lead seats take "
         "a standing place at the senior leadership table " + EM + " this one as the engineering voice.")

    # === SEAT STATUS & ACTIVATION ===
    section(doc, "Seat Status & Activation")
    body(doc,
         "**This seat is not currently filled.** Its accountabilities sit today with the Regional "
         "Manager " + EN + " Okanagan, who holds the technical lead function on an interim basis. This "
         "job description exists now so that the seat is defined before it is needed, and so that the "
         "delegation into it is deliberate rather than improvised.")
    bullet(doc, "**Target activation horizon:** Q2 2027, alongside the Alberta regional launch.")
    bullet(doc, "**Appointment, not a posting.** The seat is appointed by the Regional Manager " + EN + " Okanagan in consultation with the Owner and the senior leadership team. Genesis expects to fill it from the Senior Controls Technologist bench. It is posted externally only if no internal candidate is ready at activation.")
    bullet(doc, "**Activation requires two conditions together:** a candidate ready to hold the accountabilities, and enough engineering-function volume across regions that the work no longer fits inside the Regional Manager's seat. Either one alone is not a trigger.")
    bullet(doc, "**Authority transfers on appointment, not on title.** The Regional Manager " + EN + " Okanagan delegates a defined slice of currently-held authority into the seat. What transfers is set out in the delegation table below; anything not named there stays with the Regional Manager until it is explicitly moved.")
    bullet(doc, "**Until activation,** every reference to the Technical & Engineering Lead in Genesis' other role documents " + EM + " Senior Controls Technologist, Controls Technologist, Project Manager " + EM + " resolves to the Regional Manager " + EN + " Okanagan.")

    # === ABOUT GENESIS ===
    section(doc, "About Genesis Building Controls")
    body(doc,
         "Founded in 2013 inside a large electrical contracting firm and operating as an independent "
         "entity since 2017, Genesis Building Controls is one of British Columbia's fastest-growing "
         "controls and building integration companies. With expansion now active in Metro Vancouver "
         "and preparing for Alberta, Genesis serves hi-rise, commercial, institutional, residential, "
         "industrial, and healthcare clients. The firm's growth has been built on long relationships "
         "with general contractors, consulting engineers, and building owners across BC.")

    # === CORE VALUES ===
    section(doc, "Core Values")
    body(doc,
         "Outstanding customer service through professional excellence, guaranteed workmanship, "
         "innovative technology, competitive pricing, and efficient scheduling " + EM + " held to the "
         "highest standards of safety and environmental protection. Integrity, dedication, and ethical "
         "practice with clients, suppliers, and staff.")

    # === REPORTING & RELATIONSHIPS ===
    section(doc, "Reporting & Relationships")
    body(doc,
         "**Reports to:** Regional Manager " + EN + " Okanagan. This mirrors the Service & Warranty "
         "Lead's line into the Regional Manager " + EN + " Metro Vancouver. As the engineering function "
         "matures and the seat takes a standing place at the senior leadership table, the reporting "
         "line is reviewed with the Owner.")
    body(doc,
         "**Direct reports:** Senior Controls Technologists across all regions, on the technical line. "
         "The Controls Technologist bench continues to report to its regional Senior Controls "
         "Technologist; this seat owns the bench's **depth, standard, and succession**, not its "
         "day-to-day assignment.")
    body(doc,
         "**What this seat does not take over.** Delivery accountability for controls work in a region "
         "stays with the Regional Manager and the Project Managers. Project schedule, scope, and "
         "client commitments are not this seat's to make. The line is clean: the Technical & "
         "Engineering Lead owns **whether Genesis can do the work well**; the Regional Manager and "
         "Project Manager own **whether this project is delivered on time**.")

    subsection(doc, "Primary internal partners")
    bullet(doc, "**Owner / General Manager** " + EM + " platform and capital-tooling recommendations, annual engineering budget, senior technical hiring, and anything carrying commercial or capital commitment.")
    bullet(doc, "**Regional Managers** " + EM + " bench capacity against the regional project book, technologist hiring, delivery escalations that turn out to be capability problems.")
    bullet(doc, "**Service & Warranty Lead** " + EM + " peer function lead. Service-side and retrofit programming standards, software maintenance agreement posture, post-handover code maintenance.")
    bullet(doc, "**Lead Estimator** " + EM + " engineering feasibility and technologist capacity at bid stage, on the clock that runs one to two quarters ahead of the field-capacity question.")
    bullet(doc, "**Project Managers** " + EM + " technical escalation endpoint on complex projects; commissioning support on flagship and first-of-kind work.")
    bullet(doc, "**Office Manager** " + EM + " software licence administration, vendor contract administration, certification and training logistics.")
    bullet(doc, "**IT Lead** " + EM + " controls network segmentation, remote-access posture, and the boundary between building systems and corporate IT.")

    # === CADENCE ===
    section(doc, "Cadence & Support Commitments")
    body(doc,
         "The Technical & Engineering Lead is the engineering function's single accountable point. The "
         "cadence is part of the role's design, not optional:")
    bullet(doc, "**Weekly 1:1 with the Regional Manager " + EN + " Okanagan** " + EM + " 45 minutes, recurring, agenda-driven. Function health, delegation state, bench, blockers.")
    bullet(doc, "**Weekly 1:1 with each Senior Controls Technologist** " + EM + " 45 minutes. Active complex work, standards, bench development, escalations.")
    bullet(doc, "**Bi-weekly cross-regional engineering sync** " + EM + " all Senior Controls Technologists together. Standards, divergences, platform state, complex integration challenges.")
    bullet(doc, "**Monthly engineering scorecard** " + EM + " function performance presented to the Regional Managers and the Owner. Named drift, not just numbers.")
    bullet(doc, "**Quarterly leadership review** at Kelowna headquarters " + EM + " attends as the engineering voice on the senior operational leadership team.")
    bullet(doc, "**Annual engineering capability review** with the Owner " + EM + " bench depth, platform roadmap, capital tooling, certification plan, and the engineering budget recommendation.")
    bullet(doc, "**Standing first question:** " + LDQ + "How can I support you in this role? What do you need from me?" + RDQ + " The Regional Manager asks it of the Technical & Engineering Lead; the Technical & Engineering Lead asks it of each Senior Controls Technologist. Genesis cultural primitive.")

    # === KEY RESPONSIBILITIES ===
    section(doc, "Key Responsibilities")
    body(doc,
         "The seat sits at **accountability, standards ownership, and bench building**, with hands-on "
         "work reserved for the problems only this seat can solve. Its measure is whether Genesis' "
         "engineering capability is deeper, more consistent, and more transferable at the end of the "
         "year than at the start.")

    subsection(doc, "Engineering Function Accountability")
    bullet(doc, "Own the engineering and programming function across all regions " + EM + " capability, capacity, consistency, and succession.")
    bullet(doc, "Own the engineering-function scorecard: controls on-time / on-spec, commissioning defect rate, standards adoption, bench depth. Present monthly to the Regional Managers and Owner, and name drift before it becomes a delivery problem.")
    bullet(doc, "Hold technologist capacity planning with the Regional Managers and the Lead Estimator. Technologist capacity leads field capacity " + EM + " this seat answers " + LDQ + "can we bid this?" + RDQ + " on engineering grounds, one to two quarters ahead of the field-capacity question.")
    bullet(doc, "Serve as the technical escalation endpoint for cross-regional problems the Senior Controls Technologists cannot resolve between them.")

    subsection(doc, "HVAC Controls Design " + EM + " Owned Discipline")
    bullet(doc, "Own HVAC controls design as a firm discipline " + EM + " design methodology, sequence-of-operations practice, drawing and documentation standards, and component and vendor standards.")
    bullet(doc, "Hold final technical review on flagship and first-of-kind projects, before programming starts.")
    bullet(doc, "Own the consulting-engineer relationship at the design-methodology level " + EM + " where Genesis' practice meets the specifying engineer's assumptions, and where recurring gaps get named.")
    bullet(doc, "Stay selectively hands-on where the technical demand or a bench-development need calls for it. Enough craft to stay credible; not enough to become the bottleneck.")

    subsection(doc, "Standards, Platform & Tooling")
    bullet(doc, "Own Genesis' controls standards set across regions. The Senior Controls Technologists maintain and extend it; this seat **ratifies and arbitrates** where regions diverge.")
    bullet(doc, "Own platform strategy and the major version roadmap " + EM + " Tridium Niagara, controller families, integration middleware, and the controls cybersecurity and network-segmentation posture. Recommend to the Owner where the choice carries capital or commercial commitment.")
    bullet(doc, "Own the controls library as a firm asset " + EM + " reusable logic blocks, design templates, integration patterns, commissioning checklists. Measure whether it is being used, not just whether it exists.")
    bullet(doc, "Own the software estate and capital tooling for the engineering function. Recommend the annual budget; hold spend inside it.")

    subsection(doc, "Bench Leadership & Succession")
    bullet(doc, "Own bench depth and the technical ladder " + EM + " the progression criteria from Controls Technologist to Senior Controls Technologist, certification paths, and development plans.")
    bullet(doc, "Hold the succession picture for every senior technical seat, and name the gap while there is still time to close it.")
    bullet(doc, "Lead hiring for senior technical seats jointly with the Regional Manager. Set the technical bar and hold it.")
    bullet(doc, "Run the code-review discipline as a firm-wide developmental system, not a per-region habit.")

    subsection(doc, "Regional Launch & Integration")
    bullet(doc, "Stand up engineering capability in new regions " + EM + " Alberta first. Standards, tooling, licensing, onboarding, and first-project support.")
    bullet(doc, "Own the readiness test for a new region: the point at which local technologists deliver a project without cross-regional support.")

    # === AUTHORITY MATRIX ===
    section(doc, "Authority Matrix")
    body(doc,
         "Authority listed here is what transfers from the Regional Manager " + EN + " Okanagan on "
         "activation. Anything not named stays with the Regional Manager. Numerical thresholds are "
         "confirmed at appointment and calibrated against the engineering function's annual budget.")
    auth_rows = [
        ["Controls standards, programming conventions, sequence-of-operations methodology across regions",
         "Full " + EM + " ratifies the firm standard",
         "None"],
        ["Arbitration where regional standards or practices diverge",
         "Full",
         "None"],
        ["HVAC controls design methodology and documentation standards",
         "Full",
         "None"],
        ["Controls library, templates, and code-review methodology",
         "Full",
         "None"],
        ["Platform strategy and major version roadmap within approved platform families",
         "Full",
         "New platform family, or capital / commercial commitment " + EM + " Owner + Regional Managers"],
        ["Version upgrade or platform change on a live site",
         "Full",
         "Building-owner approval required, site shutdown, on-site attendance, or more than an hour of staff-time impact " + EM + " Regional Manager + Project Manager **before** it is scheduled"],
        ["Software licence and subscription procurement within the approved engineering budget",
         "Up to $1,000 per single licence or annual contract " + EM + " confirm at appointment",
         "> threshold " + EM + " Regional Manager + Office Manager; outside approved budget " + EM + " Owner"],
        ["Capital tooling within the approved engineering budget",
         "Full",
         "Beyond approved budget " + EM + " Owner"],
        ["Annual engineering function budget",
         "Recommends",
         "Owner approves"],
        ["Hiring within approved technologist headcount",
         "Decides with Regional Manager consultation",
         "New seats outside the plan " + EM + " Regional Manager + Owner"],
        ["Termination and disciplinary decisions, technical staff",
         "Recommends " + EM + " joint with Regional Manager and Owner",
         "All cases consult the Regional Manager first. Termination authority deliberately lags hiring authority by one delegation stage."],
        ["Technical go / no-go on pursuits " + EN + " engineering feasibility and technologist capacity",
         "Full",
         "Commercial go / no-go sits with the Lead Estimator, Regional Manager, and Owner"],
        ["Project delivery decisions " + EN + " schedule, scope, client commitments",
         "None " + EM + " sits with the Project Manager and Regional Manager",
         "n/a"],
        ["External integration partner or specialist engagement",
         "Recommends; engagement runs through the Project Manager within the project's scope of work",
         "Outside the project's scope of work " + EM + " Project Manager + Regional Manager"],
        ["Certification and professional-development spend within approved budget",
         "Full",
         "Beyond approved budget " + EM + " Regional Manager + Owner"],
        ["Material legal, financial, or reputational exposure",
         "Owner-owned",
         "Immediate notification"],
    ]
    make_table(
        doc,
        ["Decision Area", "Technical & Engineering Lead Authority", "Escalation Trigger"],
        auth_rows,
        col_widths_in=[2.3, 2.1, 2.3],
    )

    # === WHAT TRANSFERS ON ACTIVATION ===
    section(doc, "What Transfers on Activation")
    body(doc,
         "The seat is a carve-out. This table is the delegation register for the appointment " + EM + " "
         "signed by the Regional Manager " + EN + " Okanagan and the Owner on the day the seat activates, "
         "so both parties know exactly what moved and what did not.")
    transfer_rows = [
        ["Cross-regional controls standards ratification",
         "Regional Manager " + EN + " Okanagan (interim technical lead)",
         "**Transfers** " + EM + " Technical & Engineering Lead"],
        ["HVAC controls design methodology",
         "Regional Manager " + EN + " Okanagan",
         "**Transfers** " + EM + " Technical & Engineering Lead"],
        ["Platform and major version roadmap",
         "Regional Manager " + EN + " Okanagan, with the Owner",
         "**Transfers** " + EM + " Lead recommends, Owner approves capital / commercial impact"],
        ["Senior Controls Technologist 1:1s and development",
         "Regional Manager " + EN + " Okanagan",
         "**Transfers** " + EM + " Technical & Engineering Lead"],
        ["Technologist capacity input at bid stage",
         "Regional Manager " + EN + " Okanagan with the Lead Estimator",
         "**Transfers** " + EM + " Technical & Engineering Lead + Lead Estimator"],
        ["Engineering scorecard to the Owner",
         "Regional Manager " + EN + " Okanagan",
         "**Transfers** " + EM + " Technical & Engineering Lead"],
        ["Senior technical hiring",
         "Regional Manager " + EN + " Okanagan",
         "**Shared** " + EM + " joint Technical & Engineering Lead + Regional Manager"],
        ["Termination of technical staff",
         "Regional Manager " + EN + " Okanagan + Owner",
         "**Stays** " + EM + " lags hiring by one delegation stage"],
        ["Regional controls delivery accountability",
         "Regional Manager",
         "**Stays** with the Regional Manager"],
        ["Project schedule, scope, and client commitments",
         "Project Manager / Regional Manager",
         "**Stays** with the Project Manager and Regional Manager"],
        ["Regional bench assignment across pods",
         "Regional Manager",
         "**Stays** with the Regional Manager"],
    ]
    make_table(
        doc,
        ["Accountability", "Held today by", "On activation"],
        transfer_rows,
        col_widths_in=[2.2, 2.1, 2.4],
    )

    # === SUCCESS METRICS ===
    section(doc, "Success Metrics")
    body(doc,
         "The seat is measured at the level of the function, not the project. Performance is reviewed "
         "monthly against:")
    bullet(doc, "**Engineering-function on-time / on-spec rate** across regions " + EM + " controls-side delivery against project schedules and commissioning targets, firm-wide.")
    bullet(doc, "**Commissioning defect rate, firm-wide** " + EM + " by region and by controller family, trended over rolling four quarters. The number that says whether the standards are working.")
    bullet(doc, "**Standards adoption and cross-regional consistency** " + EM + " share of controls work shipped through the standards, template, and library system; divergence between regions named and closed.")
    bullet(doc, "**Bench depth ratio** " + EM + " qualified technologists per region against the forward project book, and a named successor for every senior technical seat.")
    bullet(doc, "**Technologist retention and ladder progression** " + EM + " retention across the bench and demonstrable movement from Controls Technologist to Senior Controls Technologist.")
    bullet(doc, "**Bid-stage capacity accuracy** " + EM + " forecast engineering effort versus actual on awarded work; the measure of whether the capacity call can be trusted.")
    bullet(doc, "**Platform and tooling spend against approved budget** " + EM + " including whether upgrade decisions landed without unplanned staff-time or building-owner cost.")
    bullet(doc, "**New-region engineering readiness** " + EM + " time from regional launch to the first project delivered without cross-regional support.")

    # === FIRST 180 DAYS ===
    section(doc, "First 180 Days in Seat")
    body(doc,
         "Because the seat activates by appointment out of an existing technical role, the first six "
         "months are about converting delegated authority into held authority " + EM + " making the seat "
         "real to the bench, to the Regional Managers, and to the Owner.")

    subsection(doc, "Days 1" + EN + "60")
    bullet(doc, "Delegation register for the seat signed with the Regional Manager " + EN + " Okanagan and the Owner. Every transferred accountability named and dated; everything retained named too.")
    bullet(doc, "1:1 cadence installed with each Senior Controls Technologist, and the cross-regional engineering sync running on calendar.")
    bullet(doc, "Baseline engineering scorecard built and presented " + EM + " current state, honestly, not target state.")
    bullet(doc, "Standards inventory across all regions: what is documented, what diverges, what lives in heads.")

    subsection(doc, "Days 60" + EN + "120")
    bullet(doc, "Cross-regional standards set ratified. Divergences either resolved or scheduled with an owner and a date.")
    bullet(doc, "Platform roadmap drafted to the Owner " + EM + " current estate, upgrade path, what it costs, what it buys, what it commits Genesis to.")
    bullet(doc, "Bench depth and succession map completed for every technical seat, with the gaps named.")
    bullet(doc, "Technologist capacity model in use at bid stage with the Lead Estimator.")

    subsection(doc, "Days 120" + EN + "180")
    bullet(doc, "Technical ladder published " + EM + " progression criteria from Controls Technologist to Senior Controls Technologist, visible to the whole bench.")
    bullet(doc, "First annual engineering budget recommended to the Owner.")
    bullet(doc, "Alberta engineering readiness plan delivered.")
    bullet(doc, "At least one cross-regional technical decision held in this seat that the Regional Manager or Owner would have stepped into a year earlier " + EM + " the benchmark that the delegation actually landed.")

    # === COMPENSATION ===
    section(doc, "Compensation Framework")
    bullet(doc, "**Structure:** base salary plus on-call (as per Genesis policy and agreements). Structure consistent with Genesis function-lead seats; numerical alignment confirmed at appointment.")
    bullet(doc, "**Phone:** $60/mo")
    bullet(doc, "**Vehicle:** mileage as per Genesis Policy")
    bullet(doc, "**Professional development:** included. Covers certifications (Tridium / Niagara, BACnet, integration platforms), vendor and platform training, and conference attendance.")
    bullet(doc, "**Review cadence:** annual, October; informal mid-year touch in April.")
    bullet(doc, "**Long-term incentive eligibility:** as Genesis formalizes a multi-year incentive plan, this role is eligible.")
    bullet(doc, "**On appointment from an internal seat,** compensation is set against the function-lead structure rather than adjusted from the prior seat. The seat is priced for the accountability it carries, not for the step up from where the incumbent came.")

    # === PERFORMANCE REVIEW ===
    section(doc, "Performance Review & Role Confirmation")
    bullet(doc, "**90-day check-in** " + EM + " Regional Manager and Technical & Engineering Lead review the delegation register against what has actually moved.")
    bullet(doc, "**180-day check-in** " + EM + " full activation arc reviewed against milestones; first engineering scorecard cycle reviewed with the Owner.")
    bullet(doc, "**Twelve-month role confirmation review** " + EM + " outcome is one of: role confirmed (default expectation), role confirmed with development plan, or role not yet confirmed " + EM + " extended review. Because this is an appointment out of a technical seat, the review explicitly addresses whether the accountabilities fit the incumbent and whether any should return to the Regional Manager. This is a fairness mechanism, not a probationary trap. Both parties walk in with prepared input.")
    bullet(doc, "**Annual performance review** " + EM + " every October, against the full Success Metrics scorecard.")

    # === QUALIFICATIONS ===
    section(doc, "Qualifications & Experience")
    subsection(doc, "Required")
    bullet(doc, "Minimum 10 years of HVAC building controls design, programming, and integration experience, with demonstrated depth across multiple controller families and the dominant North American controls platforms.")
    bullet(doc, "A track record at the Senior Controls Technologist level or equivalent " + EM + " standards ownership, code review, and technical leadership of complex projects.")
    bullet(doc, "Bachelor's degree in Mechanical Engineering, Electrical Engineering, or a related field " + EM + " or an equivalent technologist credential (AScT / CET / RET) backed by depth of practice.")
    bullet(doc, "Deep working knowledge of Tridium Niagara (AX and N4), BACnet (MS/TP and IP), Modbus, LonWorks, and at least one major manufacturer controller stack (Distech, Honeywell, Johnson Controls, Schneider Electric, or equivalent).")
    bullet(doc, "Strong knowledge of HVAC systems " + EM + " air handling units, chillers, boilers, VAV systems " + EM + " and their integration with mechanical, electrical, and life-safety systems.")
    bullet(doc, "Demonstrated ability to develop other technologists " + EM + " set standards, run code review, build a progression ladder, hold development conversations.")
    bullet(doc, "Ability to translate a technical choice into commercial implication for an owner audience: what it costs, what it buys, what it commits the firm to.")
    bullet(doc, "Comfort holding accountability for outcomes delivered through other people rather than personally.")
    bullet(doc, "Strong written and verbal communication; able to translate between technologist, engineer, field, and owner-side audiences.")
    bullet(doc, "Valid BC driver's licence, access to reliable transportation, and willingness to travel across regions.")

    subsection(doc, "Preferred")
    bullet(doc, "Niagara certifications (TCP, certified instructor, or equivalent senior-level credentials).")
    bullet(doc, "Professional certifications such as Certified Energy Manager (CEM) or Certified Automation Professional (CAP).")
    bullet(doc, "Experience leading a technical bench across multiple geographies or business units.")
    bullet(doc, "Experience standing up a technical function in a new geography.")
    bullet(doc, "Familiarity with the BC and Alberta consulting engineer and general contractor markets.")
    bullet(doc, "Controls cybersecurity and network-segmentation discipline in commercial buildings.")

    # === BEHAVIOURAL COMPETENCIES ===
    section(doc, "Behavioural Competencies")
    body(doc,
         "These are the behaviours expected in role and the spine of every coaching 1:1. They are "
         "deliberately weighted toward accountability rather than craft " + EM + " the craft is assumed "
         "by the time someone reaches this seat.")
    comp_rows = [
        ["**Leads the function, not the project**",
         "Measures the health of the engineering function and acts on the trend. Steps into a project when the problem is one only this seat can solve, and says why.",
         "Takes the hardest project personally because it is the most interesting work. The function's numbers go unreported while the incumbent programs."],
        ["**Builds the bench deeper than the seat**",
         "Every senior technical seat has a named successor. Development plans are current and used. Raises the bench by teaching, not by absorbing the work.",
         "Indispensability treated as job security. " + LDQ + "It's faster if I do it" + RDQ + " as a standing policy. The bench stays shallow because the depth all sits in one head."],
        ["**Sets the standard once and defends it everywhere**",
         "One standard, ratified, documented, and applied in Kelowna, Metro Vancouver, and Alberta alike. Divergence is named and closed, even when the conversation is uncomfortable.",
         "Each region keeps its own way because challenging it would cost goodwill. Standards exist on paper and are quietly optional in practice."],
        ["**Translates technical choice into commercial language**",
         "Brings the Owner a recommendation framed as cost, benefit, and commitment horizon " + EM + " " + LDQ + "here's what this locks us into for five years." + RDQ,
         "Brings a preference and expects it to be funded. Walks into Owner conversations with open questions instead of recommendations."],
        ["**Holds delegated authority without handing it back**",
         "Uses the authority transferred into the seat. Decides, informs, and carries the outcome. Escalates on the named triggers, not out of habit.",
         "Routes decisions back to the Regional Manager for cover. The delegation register says the authority moved; the behaviour says it did not."],
        ["**Names the capability gap while there is still time**",
         "Flags that the bench is a technologist short two quarters before the bid is won. Brings the capacity problem forward as a business problem, with options.",
         "Discovers the bench cannot resource the job after it is awarded. Capacity surfaces as a delivery crisis rather than a planning input."],
        ["**Building-owner mindset on platform choice**",
         "Reads platform, version, and tooling decisions through what they do to a building owner and to Genesis' next five years. Knows when an upgrade costs a shutdown and prices that honestly.",
         "Treats platform choice as a technologist's preference. Schedules an upgrade without asking what it costs the owner in downtime or Genesis in staff hours."],
    ]
    make_table(
        doc,
        ["Competency", "Looks Like", "Does Not Look Like"],
        comp_rows,
        col_widths_in=[1.7, 2.5, 2.5],
    )

    # === WORK ENVIRONMENT ===
    section(doc, "Work Environment & Travel")
    bullet(doc, "Based at Kelowna headquarters or Metro Vancouver, by incumbent.")
    bullet(doc, "Regular travel between regional offices for engineering sync, standards work, and paired commissioning on flagship projects " + EM + " a standing monthly presence in each region as the function matures.")
    bullet(doc, "Jobsite presence on flagship and first-of-kind projects for design review and commissioning support.")
    bullet(doc, "Travel to Alberta through the regional launch and readiness period; cadence heavier through that window and calibrated to project pace.")
    bullet(doc, "Quarterly leadership review at Kelowna headquarters.")
    bullet(doc, "Industry event attendance " + EM + " Tridium / Niagara user groups, BACnet conferences, and equivalent technical forums.")

    # === GROWTH PATHWAY ===
    section(doc, "Growth Pathway")
    body(doc,
         "The Technical & Engineering Lead is Genesis' senior technical seat. Its forward path is not "
         "another technical rung " + EM + " it is breadth. The immediate step is a standing seat at the "
         "senior leadership table as the engineering voice, alongside the Service & Warranty Lead. For "
         "an incumbent who develops the commercial and people side alongside the technical, the "
         "Regional Manager line or a firm-wide operational seat opens as Genesis scales beyond its "
         "current region set. The seat is designed to be a destination for a career technologist and a "
         "proving ground for a future operator, and Genesis is explicit that it can be either.")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    return OUT_PATH


if __name__ == "__main__":
    print(f"Wrote: {build()}")
