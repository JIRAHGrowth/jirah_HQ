"""Shared table content for the Genesis JD pack.

Holds the blocks that must read identically across more than one job
description, so they cannot drift again:

  * the Regional Manager authority matrix (both seats, one table, with the
    thresholds Trent set in the August 2026 authority design)
  * the Regional Manager behavioural competencies (both seats, one table)
  * the IT Lead / Office Manager technology boundary, one row per domain

Threshold source of record: `07 - Deliverables/Drafts/Delegation-Register-v1`
and `2026-08-19-Genesis-Org-Architecture-v3.html` §06 (Table A - commitment
authority, Table B - approval & disbursement). Do not invent numbers here; if
a figure changes, it changes in the register first.
"""
from __future__ import annotations

EN = "–"          # en-dash
LDQ = "“"
RDQ = "”"


# ---------------------------------------------------------------- RM authority
# ACCEPTED CONTENT - do not "improve" this table.
#
# This is the Regional Manager - Metro Vancouver authority matrix exactly as it
# was presented to and accepted by Genesis (13 content rows), with only three
# corrections applied:
#   * $500,00 -> $500,000 (a missing zero in the issued version)
#   * Okanagan's three $[X] placeholders filled with the register figures
#   * em-dash -> en-dash and abbreviations spelled out, per pack convention
#
# Both seats carry this table identically. The single permitted difference is
# the additive oversight row appended per seat (RM_ROW_* below).
#
# Threshold source of record: 07 - Deliverables/Drafts/Delegation-Register-v1
# and 2026-08-19-Genesis-Org-Architecture-v3.html section 06.

RM_AUTHORITY_LEAD = (
    "The Regional Manager carries the following authority. Thresholds are the "
    "figures set in the August 2026 authority design and recorded in the "
    "Genesis Delegation Register; they are reviewed each October against "
    "actual regional spend."
)

RM_AUTHORITY_LEAD_2 = (
    "Both Regional Manager seats carry this matrix identically " + EN + " peer "
    "parity at the structural level. The one difference is the additive "
    "oversight row noted below."
)

RM_AUTHORITY_HEADERS = [
    "Decision Area", "Regional Manager Authority", "Escalation Trigger",
]

RM_AUTHORITY_ROWS = [
    ["Day-to-day scheduling, project assignment, field resource allocation",
     "Full",
     "None within region"],
    ["Operational purchases (parts, tools, materials, subcontractor services)",
     "Up to **$15,000** per single transaction",
     "> threshold " + EN + " Owner"],
    ["Hiring within approved headcount " + EN + " trade, technologist, service",
     "Full",
     "New roles outside plan " + EN + " Owner"],
    ["Termination & disciplinary decisions, regional staff",
     "Joint with Owner",
     "All cases consult Owner first"],
    ["Project commitments / contract authority",
     "Up to **$500,000** project value",
     "> threshold " + EN + " Owner"],
    ["Subcontractor engagement on regional projects",
     "Full, within Lead Estimator's pricing / scope",
     "Outside framework " + EN + " joint with Lead Estimator"],
    ["Client issue resolution, service recovery, customer concessions",
     "Up to **$5,000** per incident",
     "> threshold " + EN + " Owner"],
    ["Cross-region staff borrowing",
     "Joint with counterpart Regional Manager",
     "None"],
    ["Bid strategy, go / no-go",
     "Joint with Lead Estimator",
     "None"],
    ["Headcount changes beyond plan, executive hires, senior compensation",
     "Owner-owned",
     "All " + EN + " Regional Manager recommends"],
    ["Pricing changes, service packaging, commercial policy",
     "Owner-owned",
     "All"],
    ["Vehicle purchases, office leases, major capital",
     "Owner-owned",
     "All"],
    ["Material legal, financial, or reputational exposure",
     "Owner-owned",
     "Immediate notification"],
]

# The single additive row per seat, appended to the shared table above.
RM_ROW_METRO_VANCOUVER = [
    "Service and warranty revenue " + EN + " oversight of the Service & "
    "Warranty Lead",
    "Full, own region",
    "Service pricing and multi-year contract structure " + EN + " Owner",
]

RM_ROW_OKANAGAN = [
    "Cross-regional technical decisions (sequence-of-operations, programming "
    "standards, engineering integration) " + EN + " held as the Technical & "
    "Engineering Lead function until that seat is filled",
    "Full " + EN + " within the engineering function's technical scope",
    "Engineering hiring, engineering investment, and capital tooling " + EN +
    " Owner",
]

RM_ADDITIVE_NOTE = {
    "metro": (
        "**Additive to this seat:** oversight of the Service & Warranty Lead, "
        "who reports to the Regional Manager " + EN + " Metro Vancouver."
    ),
    "okanagan": (
        "**Additive to this seat:** the Technical & Engineering Lead function, "
        "held on an interim basis until that seat is filled. It is exercised "
        "on technical-quality decisions across both regions, not on management "
        "decisions."
    ),
}


# ------------------------------------------------------- RM competencies
# ACCEPTED CONTENT - the Metro Vancouver issued competency set, used verbatim
# in both seats. Only "tech" -> "technologist" and "Technical PM" ->
# "Technical & Engineering Lead" applied, per pack convention.

RM_COMPETENCY_LEAD = (
    "These behaviours are expected in role and form the spine of every "
    "coaching 1:1. They are identical across both Regional Manager seats."
)

RM_COMPETENCY_HEADERS = ["Competency", "Looks Like", "Does Not Look Like"]

RM_COMPETENCY_ROWS = [
    ["Coaches in the moment",
     "Walks a technologist through a sequence-of-operations question instead "
     "of solving it himself. Names the teaching moment out loud.",
     LDQ + "It's faster if I just do it." + RDQ + " Default to fixing "
     "problems personally."],
    ["Builds operating cadence",
     "Standing meetings actually run on the calendar. Decisions tracked. "
     "Tomorrow's plan visible Friday.",
     "Reactive scheduling. Fires drive the day. Stand-ups skipped when " + LDQ
     + "things are busy." + RDQ],
    ["Names the hard conversation early",
     "Performance issues surfaced in the first 1:1 with Owner, with a "
     "recommended path. WCB claim risk raised proactively.",
     "Sits on tough calls. Lets a perception or conflict run for weeks before "
     "naming it."],
    ["Escalates up, not sideways",
     "Resource conflict goes to the Owner directly. Technical question goes "
     "to the Technical & Engineering Lead. The two paths are distinct and "
     "named.",
     "Escalates management problems sideways to a peer in another office."],
    ["Owner-mindset",
     "Asks " + LDQ + "what's the regional contribution to the $10M target "
     "this quarter?" + RDQ + " before being asked. Brings recommendations, "
     "not questions.",
     "Walks into Owner meetings with open issues to be solved by someone "
     "else."],
    ["Protects team capacity",
     "Says no to overflow when the math doesn't work. Pushes back on "
     "commitment dates that would force overtime.",
     "Absorbs every additional ask. " + LDQ + "We'll figure it out." + RDQ],
    ["Calm under operational pressure",
     "Service emergency lands; the team sees the same demeanor as on a normal "
     "Tuesday.",
     "Visible reactivity. Pulls senior people into firefighting by tone."],
]


# --------------------------------------------------- IT Lead boundary table

IT_BOUNDARY_LEAD = (
    "Genesis's technology responsibilities split between two seats. The line "
    "is drawn by domain below, so neither duplication nor a gap can hide in a "
    "general statement. The simplest test: if it is about the business rule, "
    "it is the Office Manager. If it is about making the technology do the "
    "thing, it is the IT Lead."
)

IT_BOUNDARY_HEADERS = [
    "Domain",
    "Office Manager owns " + EN + " the business rule",
    "IT Lead owns " + EN + " the technical delivery",
]

IT_BOUNDARY_ROWS = [
    ["**Accounting and job-cost systems**",
     "QuickBooks, and reconciliation of the SiteMax integration. Decides what "
     "the numbers have to do.",
     "Application access, the integration plumbing between platforms, and "
     "resolution of data-sync failures."],
    ["**HR, payroll and people records**",
     "HRIS and payroll platform administration. Owns the employment record "
     "and who may see it.",
     "Account provisioning and de-provisioning against that record, on the "
     "day someone joins or leaves."],
    ["**Identity and access**",
     "Decides who should have access to what, and signs off on changes.",
     "Microsoft 365 and identity administration " + EN + " accounts, groups, "
     "multi-factor, conditional access. Implements and enforces it."],
    ["**Files and records retention**",
     "File-system governance " + EN + " naming conventions, records "
     "retention, what is kept and for how long.",
     "Permissions, folder structure, and technical enforcement of that "
     "governance."],
    ["**Devices and the field fleet**",
     "Approves the standard build and the replacement cycle as a spend "
     "decision.",
     "Endpoints and the device fleet " + EN + " laptops, tablets, phones, and "
     "field hardware, in the conditions they actually live in."],
    ["**Network and connectivity**",
     "Approves carrier and service contracts.",
     "Network and connectivity across offices, including remote and jobsite "
     "access."],
    ["**Security posture**",
     "Sets the risk appetite and signs off on policy.",
     "Endpoint protection, patching, phishing defence, and incident "
     "response."],
    ["**Backup and recovery**",
     "Sets what must be recoverable and how far back.",
     "Backup execution and restore testing " + EN + " a backup is not proven "
     "until a restore is."],
    ["**Vendors, licensing and spend**",
     "Vendor contracts, licensing spend, and renewal decisions.",
     "Technical evaluation, the requirement specification, and whether "
     "Genesis can run and support it."],
    ["**Platform selection**",
     "The operator voice " + EN + " does it fit how Genesis actually works.",
     "The technical voice " + EN + " can it be run, secured, integrated, and "
     "supported."],
]
