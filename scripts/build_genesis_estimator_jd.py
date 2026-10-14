"""Genesis Building Controls Ltd. - Estimator Job Description.

One general Estimator job description, instanced per region - the same pattern
the pack uses for the Senior Controls Technologist. Region-specific recruiting
copy stays in the posting (e.g. Estimator-Alberta-Remote-LinkedIn.docx); this
is the role document behind every Estimator seat Genesis fills.

Two variations are named inside the document rather than split into separate
files, so a regional variant is a short edit and not a rewrite:

  * **First-in-region** - the first Genesis estimator in a new market carries
    additional market-build scope (its own section, plus a transition arc).
  * **Remote** - a seat working remotely from its region carries the remote
    cadence commitments named under Cadence & Support Commitments.

The Alberta seat is currently both.

Conventions follow Genesis BUILD-NOTES.md and the 2026-09-30 decision
registry: reports to the Lead Estimator; base salary with no variable
component; $60 / month phone; benefits including the group RRSP / LTIP; an
individual development plan built with the Owner; annual review in October;
no abbreviations; no personal names; en-dashes throughout.

Run:  python scripts/build_genesis_estimator_jd.py
"""
from __future__ import annotations

import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from docx.shared import Pt  # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH  # noqa: E402

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    EN, LDQ, RDQ, new_genesis_doc, title, subtitle, section, subsection,
    body, bullet, make_table, genesis_footer, force_field_update,
    FONT, MUTED,
)

OUT = (
    ACTIVE_CLIENTS / "Genesis Systems" / "07 - Deliverables" / "Final"
    / "Job Descriptions" / "Estimator.docx"
)

ABOUT_GENESIS = (
    "Founded in 2013 inside a large electrical contracting firm and operating "
    "as an independent entity since 2017, Genesis Building Controls Ltd. is "
    "one of British Columbia's fastest-growing controls and building "
    "integration companies. With expansion now active in Metro Vancouver and "
    "Washington State, and Alberta in preparation, Genesis serves hi-rise, "
    "commercial, institutional, residential, industrial, and healthcare "
    "clients. The firm's growth has been built on long relationships with "
    "general contractors, consulting engineers, and building owners across BC."
)

CORE_VALUES = (
    "Outstanding customer service through professional excellence, guaranteed "
    "workmanship, innovative technology, competitive pricing, and efficient "
    "scheduling " + EN + " held to the highest standards of safety and "
    "environmental protection. Integrity, dedication, and ethical practice "
    "with clients, suppliers, and staff."
)


def header_stamp(doc):
    sec = doc.sections[0]
    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = hp.add_run("Approved October 2026")
    r.font.name = FONT
    r.font.size = Pt(9)
    r.font.color.rgb = MUTED


def build():
    doc = new_genesis_doc(footer=False)
    header_stamp(doc)
    genesis_footer(doc.sections[0])

    title(doc, "ESTIMATOR")
    subtitle(doc, "Genesis Building Controls Ltd.  |  Estimating Function"
                  "  |  One Seat Per Region")

    # ------------------------------------------------------------ about
    section(doc, "About the Role")
    body(doc,
         "The Estimator owns the takeoff, pricing, and bid package for "
         "assigned pursuits end to end " + EN + " from drawing review and "
         "site assessment, through subcontractor pricing, to a submitted bid "
         "and a clean handoff to delivery. The seat executes to Genesis's "
         "estimating standards; it does not set them.")
    body(doc,
         "This is the working tier of the estimating bench. Pricing "
         "methodology, go / no-go authority, and final bid commitment sit with "
         "the Lead Estimator. What sits here is the quality of the takeoff, "
         "the honesty of the assumptions, and the discipline of the deadline.")

    subsection(doc, "One job description, one seat per region")
    body(doc,
         "Genesis runs one Estimator job description and instances it per "
         "region " + EN + " the same pattern the firm uses for the Senior "
         "Controls Technologist. The accountabilities, authority, and success "
         "metrics below are identical wherever the seat sits. What changes by "
         "region is the market, not the role.")
    body(doc,
         "Two variations are named here rather than left implied. A seat that "
         "is **the first Genesis estimator in a new market** carries "
         "additional market-build scope, set out in its own section below and "
         "reflected in the transition arc. A seat that works **remotely from "
         "its region** carries the remote commitments named under Cadence & "
         "Support Commitments. A seat may be both.")

    section(doc, "About Genesis Building Controls Ltd.")
    body(doc, ABOUT_GENESIS)

    section(doc, "Core Values")
    body(doc, CORE_VALUES)

    # -------------------------------------------------- reporting
    section(doc, "Reporting & Relationships")
    body(doc, "**Reports to:** Lead Estimator.")
    body(doc,
         "**Direct reports:** None. The seat carries no hiring, performance, "
         "or bench-development accountability.")
    body(doc,
         "**Standards travel to this seat, not from it.** Genesis's pricing "
         "methodology " + EN + " labour rates, equipment loading, "
         "subcontractor markup, contingency, and overhead " + EN + " is set by "
         "the Lead Estimator. The Estimator works to it, flags where it breaks "
         "down against local market conditions, and feeds those observations "
         "back. The seat does not amend the methodology on its own.")

    subsection(doc, "Primary internal partners")
    for t in [
        "**Lead Estimator** " + EN + " pricing authority, go / no-go calls, "
        "bid strategy, review on submitted bid packages, and the development "
        "conversation.",
        "**Regional Manager** " + EN + " local market context, and the "
        "capacity hold on any bid above the regional commitment threshold. The "
        "Lead Estimator owns price and go / no-go; the Regional Manager owns "
        "whether the region can build it. Where a region has no Regional "
        "Manager yet, this routes to the Lead Estimator and the Owner.",
        "**Senior Controls Technologist** " + EN + " controls-effort input, "
        "sequence-of-operations complexity, and integration scope on "
        "technically demanding pursuits.",
        "**Project Managers** " + EN + " the bid-to-kickoff handoff on awarded "
        "work: scope clarity, assumption transfer, contingency rationale, and "
        "change-order positioning.",
        "**Office Manager** " + EN + " bond and insurance coordination, "
        "subcontractor onboarding, contract administration, and "
        "extra-provincial registration questions as a new region formalizes.",
    ]:
        bullet(doc, t)

    # -------------------------------------------------- cadence
    section(doc, "Cadence & Support Commitments")
    body(doc,
         "The cadence is part of the role's design, not an optional add-on. "
         "It matters more, not less, where the seat is remote from the "
         "estimating function.")
    for t in [
        "**Weekly 1:1 with the Lead Estimator** " + EN + " 30 minutes, "
        "recurring, agenda-driven. Active bids, pricing judgment calls, "
        "blockers, development.",
        "**Weekly estimating stand-up** " + EN + " all Genesis estimators with "
        "the Lead Estimator. Bid status, blockers, judgment calls, and "
        "knowledge transfer across regions.",
        "**Monthly market review** " + EN + " Estimator presents the regional "
        "pipeline, win rate, competitor pricing signals, and "
        "consulting-engineer intelligence to the Lead Estimator.",
        "**Quarterly development conversation with the Lead Estimator** " + EN
        + " progression on the estimating ladder, certification path, and "
        "breadth across project types. Separate from any bid conversation.",
        "**Remote seats: twice-yearly visit to Kelowna headquarters** " + EN +
        " minimum two full days, paired work with the estimating function. A "
        "remote seat still needs to know the people it works with.",
        "**Standing first question:** " + LDQ + "How can I support you in "
        "this role? What do you need from me?" + RDQ + " The Lead Estimator "
        "asks it of the Estimator. This is a Genesis cultural primitive.",
    ]:
        bullet(doc, t)

    # -------------------------------------------------- responsibilities
    section(doc, "Key Responsibilities")
    body(doc,
         "The seat sits at execution plus input. The Estimator is a doer with "
         "a voice " + EN + " does the takeoff, prices the work, brings the "
         "market observation, raises the flag " + EN + " but does not hold "
         "final pricing authority or the go / no-go call.")

    subsection(doc, "Takeoff & Pricing " + EN + " Primary")
    for t in [
        "Own the takeoff on assigned pursuits " + EN + " read mechanical and "
        "electrical drawings and specifications, quantify controls scope, and "
        "build the takeoff to Genesis's conventions.",
        "Price assigned bids using Genesis's pricing methodology, libraries, "
        "and bid-package templates. Deviations are flagged to the Lead "
        "Estimator, not improvised.",
        "Solicit, compare, and level subcontractor and supplier pricing. "
        "Document what is in and out of each quote so the comparison is "
        "honest.",
        "Build change-order positioning into every bid " + EN + " clarify "
        "scope, name assumptions, document exclusions " + EN + " so field "
        "execution is not left carrying unpriced work.",
        "Submit every bid package through the Lead Estimator's review on "
        "schedule and to standard. Review is the developmental spine of this "
        "seat: collaboration, not gatekeeping.",
        "Contribute region-specific pricing data " + EN + " labour rates, "
        "supplier pricing, permit and inspection costs " + EN + " back to the "
        "Genesis pricing libraries, so the next bid in the region starts "
        "ahead.",
    ]:
        bullet(doc, t)

    subsection(doc, "Bid Coordination & Handoff")
    for t in [
        "Track bid deadlines, addenda, and document reissues on every assigned "
        "pursuit. Nothing is missed because an addendum landed quietly.",
        "Name ambiguities, drawing errors, and consulting-engineer assumptions "
        "to the Lead Estimator before they get priced in. Surfacing the gap is "
        "the accountability here; resolving it sits above the seat.",
        "Request controls-effort input from the Senior Controls Technologist "
        "on technically demanding pursuits rather than guessing at programming "
        "and commissioning hours.",
        "Route any bid above the Regional Manager's commitment threshold "
        "through the regional capacity hold before submission. Price is the "
        "Lead Estimator's call; deliverability is the Regional Manager's.",
        "Lead the bid-to-kickoff handoff to the assigned Project Manager on "
        "awarded work " + EN + " scope, assumptions, contingency rationale, "
        "and the exclusions that protect the margin.",
        "Maintain the regional section of the Genesis pipeline " + EN + " "
        "active bids, forecast bids, response time, win rate, and "
        "margin-at-bid.",
    ]:
        bullet(doc, t)

    subsection(doc, "Market Intelligence")
    for t in [
        "Maintain the regional subcontractor and supplier list " + EN + " who "
        "bids reliably, who prices competitively, who shows up.",
        "Identify the consulting engineers in the region whose specifications "
        "align with Genesis's strengths. These are the pipeline upstream of "
        "every winnable bid.",
        "Hold working relationships with regional general contractors and "
        "mechanical contractors at the bid-invitation level.",
        "Surface market intelligence monthly " + EN + " pricing pressure, "
        "competitor activity, demand signals, and any provincial code, permit, "
        "or inspection difference that changes how Genesis prices or "
        "schedules.",
        "Represent Genesis at regional industry events (mechanical "
        "contractors' association, ASHRAE, and equivalent trade associations) "
        "as agreed with the Lead Estimator.",
    ]:
        bullet(doc, t)

    subsection(doc, "First-in-Region Seats " + EN + " Additional Scope")
    body(doc,
         "Where this seat is the first Genesis estimator in a new market, the "
         "market intelligence above does not yet exist to be maintained " + EN
         + " it has to be built. That is real work and it is named here so it "
         "is resourced rather than assumed. It applies for roughly the first "
         "year in a new region and then folds into the standard scope above.")
    for t in [
        "Build the regional subcontractor and supplier list from nothing, to "
        "at least three comparable sources in each major trade category.",
        "Build the consulting-engineer picture " + EN + " whose "
        "specifications Genesis wins against in this market, and why.",
        "Establish the regional labour, supplier, permit, and inspection cost "
        "baseline, and get it into the Genesis pricing libraries.",
        "Open the bid-invitation relationships that put Genesis on regional "
        "tender lists in the first place.",
        "Name the provincial differences that change Genesis's pricing or "
        "scheduling assumptions, rather than discovering them on a live bid.",
    ]:
        bullet(doc, t)

    # -------------------------------------------------- authority
    section(doc, "Authority Matrix")
    body(doc,
         "Authority is calibrated to a working estimating seat. The Estimator "
         "decides how the takeoff and pricing get built inside Genesis's "
         "methodology. Decisions that commit the firm to a price, bind a third "
         "party, or change the methodology sit above the seat.")
    make_table(
        doc,
        ["Decision area", "Estimator authority", "Escalation trigger"],
        [
            ["Takeoff method and quantification approach within Genesis's "
             "conventions", "Full",
             "Scope that does not fit the conventions " + EN + " Lead "
             "Estimator"],
            ["Pricing application " + EN + " labour rates, equipment loading, "
             "markup, contingency",
             "Applies the methodology; does not set it",
             "Any deviation from methodology " + EN + " Lead Estimator"],
            ["Bid commitment and final price issued under the firm name",
             "None " + EN + " recommends",
             "All bids " + EN + " the Lead Estimator prices and signs, up to "
             "$1,500,000; above that the Owner co-signs"],
            ["Go / no-go on an opportunity",
             "Advisory " + EN + " recommends with a reason",
             "All " + EN + " Lead Estimator decides; strategic pursuits joint "
             "with the Owner"],
            ["Regional capacity hold on a bid",
             "None " + EN + " routes the bid for the hold",
             "Any bid above the Regional Manager's commitment threshold " + EN
             + " Regional Manager confirms deliverability before submission"],
            ["Subcontractor and supplier solicitation within approved lists",
             "Full", "New subcontractor relationships " + EN + " Lead "
             "Estimator"],
            ["Discount or concession on bid pricing", "None",
             "All " + EN + " Lead Estimator, to 5% of bid value; above that "
             "the Owner"],
            ["Drawing ambiguities and consulting-engineer assumptions",
             "Advisory " + EN + " surfaces the ambiguity",
             "All ambiguities " + EN + " Lead Estimator, before the price is "
             "built"],
            ["Bid-package templates, takeoff conventions, pricing libraries",
             "Contributes data; does not amend templates",
             "All template changes " + EN + " Lead Estimator"],
            ["Software, tooling, and takeoff licence requests", "Recommends",
             "All " + EN + " Lead Estimator; above $20 per month or $250 per "
             "year " + EN + " Lead Estimator + Office Manager"],
            ["Client or general contractor commitments on scope, schedule, or "
             "price", "Technical clarification only",
             "Any commitment " + EN + " Lead Estimator"],
            ["Travel and industry-event attendance within approved budget",
             "Full within the agreed plan",
             "Budget-exceeding travel " + EN + " Lead Estimator"],
            ["Material legal, financial, or reputational exposure",
             "Owner-owned",
             "Immediate notification " + EN + " Lead Estimator + Owner"],
        ],
        col_widths_in=[2.4, 2.1, 2.2],
    )

    # -------------------------------------------------- success metrics
    section(doc, "Success Metrics")
    body(doc, "The Estimator's performance is reviewed against:")
    for t in [
        "**Bid response time** " + EN + " submission against client deadline "
        "on assigned pursuits; trend over rolling quarter.",
        "**Takeoff accuracy** " + EN + " quantity variance between bid takeoff "
        "and as-built on completed projects.",
        "**Review first-pass rate** " + EN + " share of bid packages that "
        "clear the Lead Estimator's review without substantive rework. "
        "Tracked as a development metric, not a punitive one.",
        "**Margin-at-close versus margin-at-bid** " + EN + " variance on "
        "completed projects, with the cause attributed.",
        "**Win rate on assigned pursuits** " + EN + " overall and by client, "
        "consulting engineer, and project type. In a new region this is read "
        "against a baseline being established, not against another region's "
        "number.",
        "**Pipeline coverage** " + EN + " bid invitations received per "
        "quarter, as a leading indicator of market presence.",
        "**Subcontractor and consulting-engineer coverage** " + EN + " depth "
        "of the regional list, and the share of bids carrying three or more "
        "comparable subcontractor quotes.",
        "**Standards adoption** " + EN + " share of work shipped through "
        "Genesis's templates, libraries, and review process versus one-off "
        "improvisation.",
        "**Professional development progression** " + EN + " certification "
        "milestones and breadth across project types.",
    ]:
        bullet(doc, t)

    # -------------------------------------------------- transition arc
    section(doc, "Transition Arc " + EN + " First 90 Days")
    body(doc,
         "The arc below is written for the harder case " + EN + " a "
         "first-in-region seat working remotely. Where the seat joins an "
         "established region, the market-build milestones fall away and the "
         "arc compresses to onboarding, paired pricing, and independent "
         "bidding. The Lead Estimator owns the onboarding either way.")

    subsection(doc, "First 30 days")
    for t in [
        "Onboarding week at Kelowna headquarters " + EN + " paired takeoffs, "
        "pricing methodology walkthrough, template and library orientation.",
        "Weekly 1:1 with the Lead Estimator installed and running.",
        "First three bids priced under direct review, with the Lead "
        "Estimator's pricing as the reference.",
        "New region: market map started " + EN + " target general contractors, "
        "mechanical contractors, consulting engineers, and subcontractors.",
    ]:
        bullet(doc, t)

    subsection(doc, "First 60 days")
    for t in [
        "Bidding assigned pursuits with review rather than paired pricing.",
        "New region: subcontractor list populated with at least three "
        "comparable sources in each major trade category.",
        "First region-specific pricing observations fed back into the Genesis "
        "libraries " + EN + " labour rates, supplier pricing, permit and "
        "inspection costs.",
        "First monthly market review delivered to the Lead Estimator.",
    ]:
        bullet(doc, t)

    subsection(doc, "First 90 days")
    for t in [
        "Independent bidding on routine pursuits, with review retained on "
        "complex or high-value work.",
        "Regional pipeline live in the Genesis dashboard, with response time, "
        "win rate, and margin-at-bid tracked.",
        "Consulting-engineer intelligence documented " + EN + " whose "
        "specifications Genesis wins against and why.",
        "At least one bid-to-kickoff handoff completed with an assigned "
        "Project Manager.",
        "Development plan agreed with the Lead Estimator and the Owner.",
    ]:
        bullet(doc, t)

    # -------------------------------------------------- compensation
    section(doc, "Compensation Framework")
    for t in [
        "**Structure:** base salary.",
        "**Vehicle:** paid mileage at the Genesis rate where a personal "
        "vehicle is used for travel between sites and offices during the "
        "working day. This seat does not carry a company vehicle.",
        "**Phone:** $60 / month.",
        "**Remote-work setup:** where the seat is remote, laptop, takeoff and "
        "estimating software licences, and home-office equipment are provided "
        "by Genesis.",
        "**Travel:** flights, accommodation, and per diem for the "
        "twice-yearly Kelowna visits and agreed industry events covered by "
        "Genesis.",
        "**Benefits:** group benefits package per Genesis policy, including "
        "the Genesis group RRSP plan. The RRSP plan is Genesis's long-term "
        "incentive plan (LTIP); it is active, and this role is eligible.",
        "**Professional development:** an individual development plan is built "
        "in conjunction with the Owner, based on individual, regional, and "
        "organizational needs. For this seat that typically covers estimating "
        "software certification, Gold Seal or equivalent credentialing, and "
        "controls-platform familiarity.",
        "**Review cadence:** annual review in October.",
    ]:
        bullet(doc, t)

    # -------------------------------------------------- performance review
    section(doc, "Performance Review & Role Confirmation")
    for t in [
        "**30-day check-in** " + EN + " Lead Estimator and Estimator review "
        "onboarding, the first priced bids, and orientation to Genesis "
        "standards.",
        "**90-day check-in** " + EN + " full transition arc reviewed against "
        "milestones; first-quarter performance against the Success Metrics "
        "scorecard, and what support is still missing.",
        "**Six-month role confirmation review** " + EN + " formal review at "
        "the end of Month 6 in seat. Outcome is one of: role confirmed "
        "(default expectation), role confirmed with development plan, or role "
        "not yet confirmed " + EN + " extended review. This is a fairness "
        "mechanism, not a probationary trap. Both parties walk in with "
        "prepared input.",
        "**Annual performance review** " + EN + " every October, against the "
        "full Success Metrics scorecard.",
    ]:
        bullet(doc, t)

    # -------------------------------------------------- qualifications
    section(doc, "Qualifications & Experience")
    subsection(doc, "Required")
    for t in [
        "Minimum 3 years of construction estimating experience.",
        "Estimating background in building controls, building management "
        "systems, mechanical, or electrical contracting. This is the real "
        "qualifier for the seat.",
        "Able to read and quantify from mechanical and electrical drawings and "
        "specifications without hand-holding.",
        "Working knowledge of subcontractor solicitation and bid levelling.",
        "Proficiency with estimating and takeoff software, and strong "
        "spreadsheet discipline.",
        "Clear written and verbal communication with general contractors, "
        "consulting engineers, and suppliers.",
        "Able to work independently and stay inside a shared standard.",
        "Legally authorized to work in Canada.",
        "Valid driver's licence and access to reliable transportation.",
    ]:
        bullet(doc, t)

    subsection(doc, "Preferred")
    for t in [
        "Familiarity with the consulting engineer and general contractor "
        "market in the seat's region.",
        "Exposure to the controller stacks Genesis works in " + EN + " "
        "Distech, Honeywell, Johnson Controls, Schneider Electric.",
        "Gold Seal Certified Estimator or equivalent credential.",
        "Prior experience estimating in a multi-region or remote-reporting "
        "structure.",
        "Experience standing up estimating coverage in a new market.",
    ]:
        bullet(doc, t)

    # -------------------------------------------------- competencies
    section(doc, "Behavioural Competencies")
    body(doc,
         "These are the behaviours expected in role and the spine of every "
         "coaching 1:1.")
    make_table(
        doc,
        ["Competency", "Looks like", "Does not look like"],
        [
            ["**Prices the work, not the hope**",
             "The number reflects what it costs to deliver. Assumptions and "
             "exclusions are written down. Contingency is a judgement, not a "
             "plug.",
             "Trims the number to win and expects change orders to recover it. "
             + LDQ + "We'll catch it later" + RDQ + " pricing."],
            ["**Brings the question early**",
             "An ambiguous drawing, a missing specification, or an unfamiliar "
             "integration is surfaced before the price is built. " + LDQ +
             "I'm not sure, let me check" + RDQ + " is a strength.",
             "Prices to the drawings as drawn and lets the gap land at "
             "kickoff. Sits on uncertainty until it becomes a margin "
             "problem."],
            ["**Works to the standard**",
             "Templates, takeoff conventions, and pricing libraries are used "
             "as written. Deviations get surfaced and explained, not "
             "improvised.",
             "Every bid gets a personal style. Libraries re-derived because "
             "they were not checked first."],
            ["**Builds the market deliberately**",
             "The regional subcontractor and consulting-engineer picture gets "
             "better every month, and it is written down where others can use "
             "it.",
             "Market knowledge stays in the incumbent's head. The list is "
             "still short at month nine."],
            ["**Owns the deadline**",
             "Bid dates, addenda, and reissues are tracked. Nothing is late "
             "and nothing is missed because a document landed quietly.",
             "Deadlines discovered late. Addenda priced after submission."],
            ["**Self-manages**",
             "Status is known without being asked for. Shows up to the "
             "stand-up prepared. Raises isolation or capacity problems before "
             "they show up in the work.",
             "Goes quiet between bids. Problems surface only when a deadline "
             "is already missed."],
            ["**Coachable**",
             "Invites review. Names what they do not know. Takes pricing "
             "feedback as development input, not as critique.",
             "Defensive about review. Treats feedback as performance "
             "management."],
        ],
        col_widths_in=[1.6, 2.6, 2.5],
    )

    # -------------------------------------------------- environment
    section(doc, "Work Environment & Travel")
    for t in [
        "Based in the seat's region. Where Genesis has no office in that "
        "region yet, the seat is remote.",
        "Site visits and site assessments across the region as pursuits "
        "require.",
        "Regular presence at regional general contractor and consulting "
        "engineer offices for bid invitations and relationship building.",
        "Remote seats: twice-yearly visits to Kelowna headquarters, minimum "
        "two full days each, for paired work and the estimating function's "
        "in-person cadence.",
        "Regional industry events and trade association functions as agreed "
        "with the Lead Estimator.",
        "Bid-deadline weeks carry peak load. Estimating is a deadline trade.",
    ]:
        bullet(doc, t)

    # -------------------------------------------------- growth
    section(doc, "Growth Pathway")
    body(doc,
         "The estimating function is where Genesis's commercial discipline "
         "gets set, and this seat is where it is practised daily. Strong "
         "performance leads to senior estimating scope as the regional bid "
         "book grows, and to candidacy for a regional estimating lead seat "
         "when volume supports one. Genesis builds its senior estimating bench "
         "from the inside. Where the seat is the first in a new region, the "
         "standards it holds on its first bids are the standards that region "
         "inherits.")

    force_field_update(doc)

    out = OUT
    if len(sys.argv) > 1:
        out = Path(sys.argv[1]) / OUT.name
    assert_no_legacy_segment(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out))
    print("wrote %s" % out)


if __name__ == "__main__":
    build()
