"""
Build the v2 Controls Technologist JD as a docx, in Genesis canonical
format (scripts/jirah_docx.py).

Source material:
  - Senior-Controls-Technologist-v2.docx (structure and section order)
  - Controls-Technologist-v1.docx (2026-06-10, superseded)
  - Transcript: "Technologist JD - Lance x Joshua", 2026-09-25 (69 min)

What v2 changes, and who decided it (Lance Carroll x Joshua Marshall,
2026-09-25 review):

  * RATCHET DOWN from the Senior JD. Lance @15:55-17:24: this seat does
    not work "the most technically complex" projects; it provides
    "input" and "support" on HVAC controls design rather than oversight;
    the "decides how a building behaves" and "how cleanly the work
    travels project to project" language comes out entirely -- "they're
    not a standards role."
  * Joshua @26:23: key responsibilities move from oversight + review +
    hands-on down to execution + input.
  * JUNIOR CONTROLS TECHNOLOGIST TIER STRUCK. Joshua @04:07: "I don't
    think that there's a junior one -- we're gonna strike that out."
    Confirms the Aug 2026 org-architecture decision. Every v1 reference
    to a junior tier is removed; this is now the entry tier of the
    controls bench.
  * COMP: performance variable removed across the board (Lance @47:14 --
    "are we taking out the variable? Yeah, that was just coming out
    across the board"). Base + on-call. Phone $60/mo (Lance @47:51:
    "this is our on-call group"). Vehicle = mileage per Genesis policy,
    not a vehicle or allowance. October review + April mid-year touch.
  * ON-CALL is a stated requirement of this seat. Lance @48:29: the
    senior rotation is loose, "but Controls Technologists -- it would
    definitely be a requirement that they must be able to be on call."
  * QUALIFICATIONS: AScT added ahead of CET / RET (Lance @51:16 -- his
    own designation, a two-year mechanical engineering diploma).
    Master's degree DROPPED from Preferred -- Lance @52:25: in Canada it
    reads as overqualifying and no one in the bench holds one.
  * PLATFORM / VERSION ESCALATION reframed from dollars to impact.
    Lance @31:34-35:02: version upgrades rarely carry a direct cost --
    Honeywell prices older controller lines higher. The real triggers
    are building-owner approval and staff time; Lance's threshold is
    roughly an hour of impact, or anything requiring a site shutdown or
    on-site attendance.
  * SOFTWARE LICENCE threshold: above $20/month or ~$250/year must be
    discussed (Lance @38:01).
  * EXTERNAL INTEGRATION PARTNERS route through the Project Manager, and
    escalate when the engagement falls outside the project's scope of
    work (Lance @40:40, @41:16).
  * "Owner-mindset" reworded to BUILDING-owner mindset (Joshua @54:19 --
    "we're not talking about Trent, we're talking about the building").

Tier: entry / working tier of the controls bench. Reports to the Senior
Controls Technologist (technical line) and the regional Project Manager
(delivery line). No direct reports. Genesis uses Engineer / Technologist
/ Programmer interchangeably; "Controls Technologist" is canonical.

Output:
  [Genesis]/07 - Deliverables/Drafts/Controls-Technologist-v2.docx
"""

from pathlib import Path
import sys

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))
from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    EM, LDQ, RDQ,
    title, subtitle, section, subsection, body, bullet, make_table,
    new_genesis_doc,
)

OUT_DIR = ACTIVE_CLIENTS / "Genesis Systems" / "07 - Deliverables" / "Drafts"
OUT_PATH = OUT_DIR / "Controls-Technologist-v2.docx"
assert_no_legacy_segment(OUT_PATH)


def build():
    doc = new_genesis_doc()

    title(doc, "CONTROLS TECHNOLOGIST")
    subtitle(doc, "Genesis Building Controls  |  Engineering & Programming Function  |  Technical Track  |  v2")

    # === ABOUT THE ROLE ===
    section(doc, "About the Role")
    body(doc,
         "The Controls Technologist designs, programs, commissions, and maintains the HVAC control "
         "systems Genesis delivers. The role owns the controls work on its assigned projects end to "
         "end " + EM + " from sequence interpretation, through programming, to a commissioned and "
         "owner-accepted system " + EM + " and provides **input and support** on HVAC controls design "
         "rather than oversight of it. The seat executes to Genesis' standards; it does not set them.")
    body(doc,
         "Genesis treats Engineer, Technologist, and Programmer as functionally synonymous titles "
         "within the controls trade. The work is the same; the title reflects the seat's position in "
         "the bench rather than a separate function. The Controls Technologist is the working tier of "
         "that bench " + EM + " the seat where technical depth is built, project by project, under the "
         "technical direction of the Senior Controls Technologist.")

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
         "**Reports to:** Senior Controls Technologist on the technical line " + EM + " standards, code "
         "review, technical escalation, and professional development " + EM + " and the regional Project "
         "Manager on the delivery line " + EM + " project scheduling, client coordination, and scope "
         "clarity.")
    body(doc,
         "**Direct reports:** None. The seat carries no hiring, performance, or bench-development "
         "accountability. It provides on-the-job guidance to field crews and apprentices on assigned "
         "projects; guidance is not supervision.")
    body(doc,
         "**Standards travel to this seat, not from it.** Genesis' controls design and programming "
         "standards " + EM + " sequence-of-operations templates, controller conventions, BACnet object "
         "naming, graphics, alarming, and trending discipline " + EM + " are set by the Senior Controls "
         "Technologist bench. The Controls Technologist works to them, flags where they break down, "
         "and contributes patterns back through the controls library. The seat does not amend a "
         "standard on its own.")

    subsection(doc, "Primary internal partners")
    bullet(doc, "**Senior Controls Technologist** " + EM + " technical direction, sequence-of-operations review, code review on submitted work, technical escalation point, development conversations.")
    bullet(doc, "**Project Manager(s)** " + EM + " day-to-day project delivery, scheduling, client coordination, project-side escalation.")
    bullet(doc, "**Regional Manager** " + EM + " bench-level matters: assignment across pods, capacity, and anything the technical and delivery lines cannot resolve between them.")
    bullet(doc, "**Lead Estimator / Estimators** " + EM + " site-survey and controls-effort input on assigned pursuits.")
    bullet(doc, "**Controls Electricians (Lead Foreperson, Journeypersons, Apprentices)** " + EM + " installation coordination and field commissioning support.")
    bullet(doc, "**Service & Warranty Lead** " + EM + " service-side and retrofit programming, post-handover defect resolution on assigned projects.")
    bullet(doc, "**Office Manager** " + EM + " software licence administration, professional-development support, contract administration touchpoints.")

    # === CADENCE ===
    section(doc, "Cadence & Support Commitments")
    body(doc,
         "The Controls Technologist is supported by a defined cadence on both reporting lines. "
         "Blockers, technical questions, and development conversations have a scheduled home rather "
         "than an ad-hoc scramble.")
    bullet(doc, "**Weekly 1:1 with the Senior Controls Technologist** " + EM + " 30 minutes, recurring, agenda-driven. Active project work, blockers, code-review feedback, development.")
    bullet(doc, "**Weekly engineering sync** " + EM + " regional Controls Technologists with the Senior Controls Technologist. Active project programming, sequence-of-operations review, integration milestones, standards updates.")
    bullet(doc, "**Project review with the assigned Project Manager(s)** " + EM + " cadence calibrated to project rhythm; standing check-in for delivery, scheduling, and client coordination.")
    bullet(doc, "**Quarterly development conversation** with the Senior Controls Technologist " + EM + " progression on the technical ladder, certification path, project-mix breadth.")
    bullet(doc, "**Standing first question:** " + LDQ + "How can I support you in this role? What do you need from me?" + RDQ + " The Senior Controls Technologist asks it of the Controls Technologist; the Controls Technologist brings the answer to the next 1:1. Genesis cultural primitive.")

    # === KEY RESPONSIBILITIES ===
    section(doc, "Key Responsibilities")
    body(doc,
         "The role sits at **execution plus input**. The Controls Technologist is a doer with a voice "
         + EM + " does the work, brings the observation, raises the flag " + EM + " but does not own "
         "oversight, review, or standards. Programming and integration are the primary craft; HVAC "
         "controls design is a support and input lane.")

    subsection(doc, "Programming & Integration " + EM + " Primary")
    bullet(doc, "Program and configure building automation systems and control devices on assigned projects " + EM + " BAS platforms, PLCs, DDC controllers, and thermostats " + EM + " within Genesis' approved platforms and patterns.")
    bullet(doc, "Build the integration logic between Genesis controls work and third-party hardware, building-management overlays, mechanical and life-safety panels, and owner-side dashboards on assigned projects, working to established patterns.")
    bullet(doc, "Work to Genesis' programming standards. Deviations are flagged to the Senior Controls Technologist, not improvised.")
    bullet(doc, "Submit programming work through code review on schedule and to standard. Code review is the developmental spine of this seat " + EM + " collaboration, not gatekeeping.")
    bullet(doc, "Contribute reusable logic blocks and design patterns developed on assigned projects back to the controls library, so the next technologist starts ahead.")

    subsection(doc, "Commissioning & Field Support")
    bullet(doc, "Own commissioning of the controls scope on assigned projects " + EM + " system testing, troubleshooting, and programming-side resolution of commissioning issues within approved method.")
    bullet(doc, "Provide technical support to field technicians and subcontractors during installation, startup, and maintenance.")
    bullet(doc, "Take first-line field escalations on assigned projects. Novel integrations, cross-project pattern questions, and anything outside approved method route to the Senior Controls Technologist.")
    bullet(doc, "Support post-commissioning defect resolution on assigned projects and surface root-cause observations. What becomes a standard change is the Senior Controls Technologist's call.")
    bullet(doc, "Carry the on-call rotation as scheduled, including site attendance outside business hours where the call requires it.")

    subsection(doc, "HVAC Controls Design " + EM + " Input & Support")
    bullet(doc, "Provide input and support on HVAC controls design for assigned projects " + EM + " site surveys and assessments, control component, sensor and actuator selection within approved vendor lists, and control-system drawings, schematics, and diagrams in CAD.")
    bullet(doc, "Draft sequences of operation on assigned projects to Genesis' templates, for review by the Senior Controls Technologist before programming starts.")
    bullet(doc, "Read the sequence-of-operations documents before programming and name ambiguities, drawing errors, or consulting-engineer assumptions to the Senior Controls Technologist before they cost field time. Surfacing the gap is the accountability here; resolving it sits above the seat.")
    bullet(doc, "Walk assigned jobs before programming starts on anything beyond routine scope " + EM + " catch the mechanical realities the drawings do not show.")

    subsection(doc, "Bid-Stage & Coordination Support")
    bullet(doc, "Supply site-survey findings and controls-effort input to the Lead Estimator and the Senior Controls Technologist on assigned pursuits. Input, not a go / no-go call.")
    bullet(doc, "Coordinate project tasks in partnership with the assigned Project Manager " + EM + " scope clarity, scheduling, site coordination, change management.")
    bullet(doc, "Consult and communicate with engineers, architects, owners, contractors, and subcontractors at the technical level appropriate to the project. Schedule, scope, and cost commitments go through the Project Manager.")
    bullet(doc, "Stay current on Genesis-approved platforms and on advancements in HVAC controls technology. Bring observations into the weekly engineering sync.")
    bullet(doc, "Provide on-the-job guidance to Controls Electricians and apprentices on assigned projects " + EM + " paired commissioning, walk-throughs of sequence logic.")

    # === AUTHORITY MATRIX ===
    section(doc, "Authority Matrix")
    body(doc,
         "Authority is calibrated to the working tier. The Controls Technologist decides **how the "
         "work gets done** inside Genesis' standards and approved platforms. Decisions that change a "
         "standard, commit money, bind a third party, or affect a building owner sit above the seat.")
    auth_rows = [
        ["Day-to-day controls design and programming decisions within approved project scope and standards",
         "Full",
         "Outside approved standards or platforms " + EM + " Senior Controls Technologist"],
        ["Component, sensor, and hardware selection within approved vendor lists",
         "Full",
         "New vendor or non-standard component " + EM + " Senior Controls Technologist"],
        ["Sequence-of-operations interpretation where consulting-engineer drawings are ambiguous",
         "Advisory " + EM + " surfaces the ambiguity",
         "All ambiguities " + EM + " Senior Controls Technologist, before programming starts"],
        ["Controls standards, programming conventions, code-review methodology",
         "None " + EM + " works to the standard",
         "Standard does not fit the project " + EM + " Senior Controls Technologist"],
        ["Controls library and template changes",
         "Contributes patterns; does not amend templates",
         "All template changes " + EM + " Senior Controls Technologist"],
        ["Platform, controller family, or major version change on a live site",
         "None",
         "All " + EM + " Senior Controls Technologist. Anything requiring building-owner approval, a site shutdown, on-site attendance, or more than an hour of staff time is raised **before** it is scheduled."],
        ["Software licence and tooling requests",
         "Recommends",
         "All " + EM + " Senior Controls Technologist; above $20 per month or $250 per year " + EM + " Regional Manager + Office Manager"],
        ["Bid-stage input on retrofit and integration pursuits",
         "Supplies site-survey and controls-effort input",
         "Go / no-go recommendation sits with the Senior Controls Technologist; final call with Lead Estimator + Owner"],
        ["Field escalation resolution within approved scope and method",
         "Full on assigned projects",
         "Novel integration or cross-project pattern " + EM + " Senior Controls Technologist; outside controls scope " + EM + " Project Manager"],
        ["External integration partner or specialist contractor engagement",
         "None " + EM + " routes through the Project Manager",
         "Outside the project's scope of work " + EM + " Project Manager + Regional Manager"],
        ["Project schedule, scope change, and client commitments",
         "Technical clarification only",
         "Any schedule, scope, or cost commitment " + EM + " Project Manager"],
        ["Material legal, financial, or reputational exposure",
         "Owner-owned",
         "Immediate notification " + EM + " Senior Controls Technologist + Regional Manager"],
    ]
    make_table(
        doc,
        ["Decision Area", "Controls Technologist Authority", "Escalation Trigger"],
        auth_rows,
        col_widths_in=[2.4, 2.1, 2.2],
    )

    # === SUCCESS METRICS ===
    section(doc, "Success Metrics")
    body(doc, "The Controls Technologist's performance is reviewed against:")
    bullet(doc, "**Project controls on-time / on-spec rate** on assigned projects " + EM + " controls-side delivery against the schedule and commissioning targets the Project Manager holds.")
    bullet(doc, "**Commissioning defect rate** on assigned projects " + EM + " rework attributable to controls work. Trend over rolling quarter.")
    bullet(doc, "**Code-review first-pass rate** " + EM + " share of submitted work that clears review without substantive rework. Tracked as a development metric, not a punitive one.")
    bullet(doc, "**Standards adoption** " + EM + " share of work shipped through Genesis' templates, library, and code-review process versus one-off improvisation.")
    bullet(doc, "**Sequence-of-operations flag timing** " + EM + " ambiguities raised before programming starts versus surfacing at commissioning.")
    bullet(doc, "**Field support responsiveness** " + EM + " turnaround on escalations from assigned projects.")
    bullet(doc, "**On-call reliability** " + EM + " availability and response within the scheduled rotation.")
    bullet(doc, "**Professional development progression** " + EM + " certification milestones, technical-ladder progression, breadth across controller families and project types.")

    # === COMPENSATION ===
    section(doc, "Compensation Framework")
    bullet(doc, "**Structure:** base salary plus on-call (as per Genesis policy and agreements). On-call availability is a requirement of this seat; the rotation is scheduled by the Senior Controls Technologist with the Regional Manager.")
    bullet(doc, "**Phone:** $60/mo")
    bullet(doc, "**Vehicle:** mileage as per Genesis Policy")
    bullet(doc, "**Professional development:** included. Covers certifications (Tridium / Niagara, BACnet, integration platforms) and conference attendance on the development path agreed with the Senior Controls Technologist.")
    bullet(doc, "**Review cadence:** annual, October; informal mid-year touch in April.")

    # === PERFORMANCE REVIEW ===
    section(doc, "Performance Review & Role Confirmation")
    bullet(doc, "**30-day check-in** " + EM + " Senior Controls Technologist and Controls Technologist review onboarding, first project assignment, and standards orientation.")
    bullet(doc, "**90-day check-in** " + EM + " first-quarter performance, first independently supported commissioning, and code-review trajectory.")
    bullet(doc, "**Six-month role confirmation review** " + EM + " formal review at the end of the second quarter in seat. Outcome is one of: role confirmed (default expectation), role confirmed with development plan, or role not yet confirmed " + EM + " extended review. This is a fairness mechanism, not a probationary trap. Both parties walk in with prepared input.")
    bullet(doc, "**Annual performance review** " + EM + " every October, against the full Success Metrics scorecard, with the Regional Manager informed.")

    # === QUALIFICATIONS ===
    section(doc, "Qualifications & Experience")
    subsection(doc, "Required")
    bullet(doc, "Minimum 3 years of HVAC building controls experience or a related field " + EM + " design, programming, commissioning.")
    bullet(doc, "Bachelor's degree in Mechanical Engineering, Electrical Engineering, or a related field " + EM + " or an equivalent technologist credential (AScT / CET / RET) backed by a demonstrable track record.")
    bullet(doc, "Strong working knowledge of HVAC systems " + EM + " air handling units, chillers, boilers, and VAV systems.")
    bullet(doc, "Working knowledge of building automation systems and control protocols " + EM + " BACnet (MS/TP and IP), Modbus, and LonWorks.")
    bullet(doc, "Proficient in at least one programming language commonly used in HVAC controls " + EM + " ladder logic, C/C++, Java, Python, or equivalent.")
    bullet(doc, "Proficiency in CAD software for control system design and documentation.")
    bullet(doc, "Strong problem-solving skills and attention to detail on logic, alarming, trending, and graphics.")
    bullet(doc, "Effective written and verbal communication with engineers, contractors, and building owners.")
    bullet(doc, "Ability to work independently on an assigned project and within a bench that shares standards.")
    bullet(doc, "Availability for the on-call rotation.")
    bullet(doc, "Valid BC driver's licence and access to reliable transportation.")

    subsection(doc, "Preferred")
    bullet(doc, "Tridium Niagara certification (TCP or equivalent).")
    bullet(doc, "Experience in the controller stacks Genesis works in " + EM + " Distech, Honeywell, Johnson Controls, Schneider Electric.")
    bullet(doc, "Professional certifications such as Certified Energy Manager (CEM) or Certified Automation Professional (CAP).")
    bullet(doc, "Familiarity with the BC consulting engineer and general contractor market.")
    bullet(doc, "Prior experience pairing with apprentices or field crews on commissioning days.")

    # === BEHAVIOURAL COMPETENCIES ===
    section(doc, "Behavioural Competencies")
    body(doc, "These are the behaviours expected in role and the spine of every coaching 1:1.")
    comp_rows = [
        ["**Writes for the next person who reads the code**",
         "Logic is readable. Names are honest. Graphics, alarming, and trending follow the standard. The next technologist to touch the project can find their footing without an interpreter.",
         "Clever shortcuts that compile and ship. " + LDQ + "I'll explain it later" + RDQ + " code that becomes load-bearing on the project."],
        ["**Works to the standard**",
         "Sequence-of-operations templates, BACnet object naming, graphics, alarming, and trending follow the firm standard. Deviations get surfaced and explained, not improvised.",
         "Each project gets a personal style. Standards treated as suggestions. Reusable logic re-derived because the library was not checked first."],
        ["**Brings the question early**",
         "An ambiguous drawing, a missing assumption, or an unfamiliar integration is surfaced at the next 1:1 or sync " + EM + " not at commissioning. " + LDQ + "I'm not sure, let me check" + RDQ + " is a strength, not a weakness.",
         "Programs to the drawings as drawn and lets the gaps land at commissioning. Sits on uncertainty until it becomes a field problem."],
        ["**Owns the assigned project end to end**",
         "Takes the controls scope from sequence through commissioning without needing to be chased. Knows the state of every assigned job and can say so without preparing for the question.",
         "Work stops at the edge of the task that was handed over. Status is only known when someone asks for it."],
        ["**Calm under commissioning pressure**",
         "Commissioning day lands; the team sees the same demeanor as on a normal Tuesday. Solves the actual problem instead of the visible one.",
         "Visible reactivity under pressure. Pulls senior staff into firefighting by tone."],
        ["**Reads the field, not just the spec**",
         "Walks assigned jobs before programming. Knows what the controls have to do in a real building under real load. Notices what the drawings do not show.",
         "Treats the spec as gospel. Programs in isolation from the mechanical reality. Surprises at commissioning that an hour on site would have prevented."],
        ["**Coachable**",
         "Invites code review. Names what they do not know. Takes feedback as development input, not as critique. Asks for the project that stretches the bench.",
         "Defensive about code review. Treats feedback as performance management. Avoids the project that would expose a gap."],
    ]
    make_table(
        doc,
        ["Competency", "Looks Like", "Does Not Look Like"],
        comp_rows,
        col_widths_in=[1.7, 2.5, 2.5],
    )

    # === WORK ENVIRONMENT ===
    section(doc, "Work Environment & Travel")
    bullet(doc, "Based at the assigned regional office (Kelowna headquarters or Metro Vancouver).")
    bullet(doc, "Regular jobsite presence across the assigned region for site surveys, programming, commissioning, and troubleshooting.")
    bullet(doc, "Occasional travel to the counterpart regional office for paired work, training, or commissioning support alongside the Senior Controls Technologist.")
    bullet(doc, "On-call rotation, including site attendance outside business hours where the call requires it.")
    bullet(doc, "Industry training and certification events " + EM + " Tridium / Niagara, BACnet, and equivalent " + EM + " on the development path agreed with the Senior Controls Technologist.")

    # === GROWTH PATHWAY ===
    section(doc, "Growth Pathway")
    body(doc,
         "The Controls Technologist seat sits on Genesis' technical track. The next step is the "
         "**Senior Controls Technologist** seat " + EM + " the region's technical anchor, carrying "
         "standards authority, code review, and bench leadership. Progression is paced by demonstrated "
         "breadth across controller families, project complexity, code-review quality, and "
         "contribution to the controls library. Genesis builds its senior technical bench from the "
         "inside; this is the seat that builds it.")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    return OUT_PATH


if __name__ == "__main__":
    print(f"Wrote: {build()}")
