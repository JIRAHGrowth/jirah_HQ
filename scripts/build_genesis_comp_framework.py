"""Add the canonical COMPENSATION FRAMEWORK section to Genesis JDs that lack it.

Raised by a Regional Manager reviewing the Project Manager JD: every other
Genesis role document carries a Compensation Framework section, and the PM JD
did not. An audit found seven documents missing it.

Two paths, because two source formats exist:

  1. HTML-sourced JDs (the field-staff set built 2026-08-19) — insert the
     section into the .html before QUALIFICATIONS & EXPERIENCE, then re-run
     html_to_word_genesis.py to regenerate the .docx.

  2. docx-only JDs (Project Manager v5, PM Position Agreement v3) — no HTML
     source exists, so edit the .docx directly with python-docx, matching the
     converter's own formatting (12pt bold ALL CAPS heading, 10.5pt Calibri
     body, List Bullet).

Also applies the PM wording change requested in the same review: the Project
Manager is primarily an office-based role, and carries paid mileage rather
than a company vehicle.

Run:
    python scripts/build_genesis_comp_framework.py
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # noqa: E402

DRAFTS = ACTIVE_CLIENTS / "Genesis Systems" / "07 - Deliverables" / "Drafts"
CONVERTER = Path(__file__).resolve().parent / "html_to_word_genesis.py"

INK = RGBColor(0x1F, 0x29, 0x37)

# Locked convention — see 04 - Deliverable Templates/Genesis/BUILD-NOTES.md
REVIEW_LINE = (
    "<strong>Review cadence:</strong> annual review in October; informal "
    "mid-year touch in April."
)
LOCK_LINE = (
    "<strong>Final compensation structure locked:</strong> within 14 days of "
    "role acceptance. The structure is in this document; the numbers are "
    "confirmed in a dedicated compensation conversation."
)
LTIP_LINE = (
    "<strong>Long-term incentive plan:</strong> this role is eligible."
)

# --------------------------------------------------------------------------
# Per-role compensation content. Each entry is (intro_paragraph, [bullets]).
# Bullets use inline <strong> for the label, matching the SWC exemplar.
# --------------------------------------------------------------------------
COMP: dict[str, tuple[str, list[str]]] = {
    "Project-Manager": (
        "The Project Manager is a salaried operational seat. The structure is "
        "set out here; the numbers are confirmed in a dedicated compensation "
        "conversation.",
        [
            "<strong>Structure:</strong> base salary plus performance variable.",
            "<strong>Variable tied to:</strong> hours efficiency against estimate, "
            "submittal-package completeness, post-IFC pricing turnaround, and "
            "schedule performance across the pod. Specific weighting confirmed at "
            "structure finalization.",
            "<strong>Vehicle: paid mileage.</strong> This role does not carry a "
            "company vehicle. Site visits are regular but not daily, and mileage is "
            "reimbursed at the Genesis rate.",
            "<strong>Phone:</strong> $60 / month.",
            "<strong>Professional development:</strong> project-management training, "
            "estimating and change-order pricing, and construction-safety "
            "credentials. Where the incumbent takes on the optional PM + Safety "
            "Officer scope, the associated certification (OFA, CSO) is covered by "
            "Genesis.",
            REVIEW_LINE,
            LTIP_LINE,
            LOCK_LINE,
        ],
    ),
    "Lead-Foreperson": (
        "The Lead Foreperson is a field leadership seat paid on the trades wage "
        "structure with a foreperson premium.",
        [
            "<strong>Structure:</strong> hourly wage at the foreperson rate, plus "
            "overtime in accordance with Genesis policy and BC employment standards.",
            "<strong>Vehicle:</strong> company vehicle or paid mileage; confirmed at "
            "structure finalization based on the crew and material-handling demands "
            "of the assigned region.",
            "<strong>Phone:</strong> $60 / month.",
            "<strong>Tools:</strong> tool allowance per Genesis policy. Specialty and "
            "site-specific tooling is provided by Genesis.",
            "<strong>Professional development:</strong> safety credentials (OFA, Fall "
            "Protection, Confined Space), leadership and crew-supervision training, "
            "and controls-trade or manufacturer training relevant to the work.",
            REVIEW_LINE,
            "<strong>Long-term incentive eligibility:</strong> as Genesis formalizes a "
            "multi-year incentive plan, this role is eligible.",
            LOCK_LINE,
        ],
    ),
    "Controls-Electrician-Journeyperson": (
        "The Controls Electrician is paid on Genesis's trades wage structure.",
        [
            "<strong>Structure:</strong> hourly wage at the journeyperson rate per "
            "Genesis's wage schedule, plus overtime in accordance with Genesis policy "
            "and BC employment standards.",
            "<strong>Vehicle:</strong> paid mileage where a personal vehicle is used "
            "for travel between sites during the working day.",
            "<strong>Phone:</strong> $60 / month.",
            "<strong>Tools:</strong> tool allowance per Genesis policy. Specialty test "
            "equipment and site-specific tooling is provided by Genesis.",
            "<strong>Professional development:</strong> controls-trade and manufacturer "
            "training (BACnet, controller families, Niagara fundamentals), and safety "
            "credentials (OFA, Fall Protection, Confined Space).",
            REVIEW_LINE,
            "<strong>Long-term incentive eligibility:</strong> as Genesis formalizes a "
            "multi-year incentive plan, this role is eligible.",
            LOCK_LINE,
        ],
    ),
    "Controls-Electrician-Apprentice": (
        "Apprentice compensation advances with the apprenticeship itself. Wage "
        "progression is tied to completed levels and signed trade hours, so "
        "progression is in the apprentice's own hands and is not discretionary.",
        [
            "<strong>Structure:</strong> hourly wage per the apprenticeship wage "
            "schedule, advancing on completion of each apprenticeship level and the "
            "associated signed trade hours. Overtime in accordance with Genesis "
            "policy and BC employment standards.",
            "<strong>Technical training:</strong> school terms supported per Genesis "
            "policy — tuition, scheduling around work, and continuity of employment "
            "across the term. Discussed and planned in advance rather than arranged "
            "term by term.",
            "<strong>Vehicle:</strong> paid mileage where a personal vehicle is used "
            "for travel between sites during the working day.",
            "<strong>Phone:</strong> $60 / month.",
            "<strong>Tools:</strong> tool allowance per Genesis policy, structured to "
            "help build a working tool kit across the apprenticeship. Specialty and "
            "site-specific tooling is provided by Genesis.",
            "<strong>Professional development:</strong> safety credentials (WHMIS, "
            "Fall Protection, First Aid) and manufacturer training as the "
            "apprenticeship progresses.",
            REVIEW_LINE,
            LOCK_LINE,
        ],
    ),
    "Service-Technician": (
        "The Service Technician is a field-based seat with a company service "
        "vehicle and an after-hours component.",
        [
            "<strong>Structure:</strong> base salary plus performance variable.",
            "<strong>Variable tied to:</strong> first-visit resolution rate, response "
            "time against contracted commitments, preventative-maintenance completion, "
            "and service opportunities routed to the Service &amp; Warranty "
            "Coordinator. Specific weighting confirmed at structure finalization.",
            "<strong>Vehicle: company service vehicle provided</strong>, including "
            "fuel, maintenance, and insurance. The role is field-based across the "
            "region and carries parts stock and test equipment.",
            "<strong>Phone:</strong> $60 / month.",
            "<strong>After-hours and call-out:</strong> on-call rotation and "
            "emergency call-out compensated per Genesis policy, separate from base "
            "salary. Confirmed at structure finalization.",
            "<strong>Professional development:</strong> manufacturer and platform "
            "certifications (Tridium / Niagara, BACnet, controller families) and "
            "safety credentials (OFA, Fall Protection, Confined Space).",
            REVIEW_LINE,
            "<strong>Long-term incentive eligibility:</strong> as Genesis formalizes a "
            "multi-year incentive plan, this role is eligible.",
            LOCK_LINE,
        ],
    ),
    "IT-Lead": (
        "Compensation depends on whether the scope is held as a Role Scope "
        "Addendum on an existing seat or as a standalone role. Both cases are "
        "set out below so the arrangement is explicit rather than assumed.",
        [
            "<strong>Held as an addendum:</strong> a named compensation adjustment is "
            "set out in the Role Scope Addendum, alongside the protected time "
            "allocation. Base compensation for the substantive seat is unchanged. "
            "Added scope without a named adjustment is not a Genesis practice.",
            "<strong>Held as a standalone seat:</strong> base salary plus performance "
            "variable, tied to system availability, restore-test success, patch "
            "compliance, and access-revocation timeliness.",
            "<strong>Vehicle:</strong> paid mileage for travel between Genesis offices "
            "and sites.",
            "<strong>Phone:</strong> $60 / month.",
            "<strong>Professional development:</strong> Microsoft, CompTIA, or "
            "equivalent certification, and security-specific training. Genesis covers "
            "certification and renewal for credentials the firm relies on.",
            "<strong>Review cadence:</strong> annual review in October; informal "
            "mid-year touch in April. Where the scope is held as an addendum, IT "
            "performance forms a named section of the incumbent's review rather than "
            "an informal mention.",
            "<strong>Long-term incentive eligibility:</strong> as Genesis formalizes a "
            "multi-year incentive plan, this role is eligible.",
            LOCK_LINE,
        ],
    ),
}

# Position Agreement reuses the PM content, minus the posting-facing framing.
COMP["Project-Manager-Position-Agreement"] = COMP["Project-Manager"]


def build_html_section(key: str) -> str:
    intro, bullets = COMP[key]
    items = "\n".join(f"  <li>{b}</li>" for b in bullets)
    return (
        "<h2>Compensation Framework</h2>\n"
        f"<p>{intro}</p>\n"
        "<ul>\n" + items + "\n</ul>\n\n"
    )


# --------------------------------------------------------------------------
# Path 1 — HTML-sourced JDs
# --------------------------------------------------------------------------
HTML_TARGETS = {
    "Lead-Foreperson-v1": "Lead-Foreperson",
    "Controls-Electrician-Journeyperson-v1": "Controls-Electrician-Journeyperson",
    "Controls-Electrician-Apprentice-v1": "Controls-Electrician-Apprentice",
    "Service-Technician-v1": "Service-Technician",
    "IT-Lead-v1": "IT-Lead",
}

ANCHOR = "<h2>Qualifications &amp; Experience</h2>"


def patch_html(stem: str, key: str) -> bool:
    src = DRAFTS / f"{stem}.html"
    assert_no_legacy_segment(src)
    html = src.read_text(encoding="utf-8")

    if "Compensation Framework" in html:
        print(f"  SKIP  {stem} — already has the section")
        return False
    if ANCHOR not in html:
        print(f"  FAIL  {stem} — anchor not found")
        return False

    html = html.replace(ANCHOR, build_html_section(key) + ANCHOR, 1)
    src.write_text(html, encoding="utf-8")

    out = DRAFTS / f"{stem}.docx"
    assert_no_legacy_segment(out)
    subprocess.run(
        [sys.executable, str(CONVERTER), str(src), str(out)],
        check=True, capture_output=True,
    )
    print(f"  OK    {stem} — section added, docx regenerated")
    return True


# --------------------------------------------------------------------------
# Path 2 — docx-only JDs (no HTML source)
# --------------------------------------------------------------------------
def _run(p, text: str, *, bold=False, size=10.5):
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(size)
    r.font.name = "Calibri"
    r.font.color.rgb = INK
    return r


def _rich(p, markup: str) -> None:
    """Render a bullet's inline <strong> spans, mirroring the converter."""
    for i, chunk in enumerate(markup.replace("</strong>", "<strong>").split("<strong>")):
        if chunk:
            _run(p, chunk.replace("&amp;", "&"), bold=(i % 2 == 1))


def _heading(doc, text: str):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    _run(p, text.upper(), bold=True, size=12)
    return p


def _body(doc, text: str):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(8)
    _run(p, text)
    return p


def _bullet(doc, markup: str):
    try:
        p = doc.add_paragraph(style="List Bullet")
    except KeyError:
        p = doc.add_paragraph()
        _run(p, "•  ")
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.left_indent = Cm(0.7)
    _rich(p, markup)
    return p


DOCX_TARGETS = {
    "Project-Manager-Job-Description-v5": "Project-Manager",
    "Project-Manager-Position-Agreement-v3": "Project-Manager-Position-Agreement",
}

# Anchors tried in order; section is inserted immediately before the first hit.
DOCX_ANCHORS = [
    "QUALIFICATIONS & EXPERIENCE",
    "QUALIFICATIONS AND EXPERIENCE",
    "BEHAVIOURAL COMPETENCIES",
    "BEHAVIORAL COMPETENCIES",
    "WORK ENVIRONMENT & TRAVEL",
    "GROWTH PATHWAY",
]

# PM wording change requested in the same review — primarily an office role.
PM_REWRITES = [
    (
        "Split between office and jobsite. Not a desk-only role; not a "
        "full-time on-site role.",
        "Primarily an office-based role, working from the regional office. "
        "Regular jobsite presence is expected but not daily — this is not a "
        "desk-only role, and not a full-time on-site role.",
    ),
]


def patch_docx(stem: str, key: str) -> bool:
    path = DRAFTS / f"{stem}.docx"
    assert_no_legacy_segment(path)
    if not path.exists():
        print(f"  FAIL  {stem} — file not found")
        return False

    doc = Document(path)
    existing = "\n".join(p.text for p in doc.paragraphs).upper()

    changed = False

    # -- wording rewrites (PM only) --
    for old, new in PM_REWRITES:
        for p in doc.paragraphs:
            if p.text.strip() == old:
                for r in list(p.runs)[1:]:
                    r._element.getparent().remove(r._element)
                p.runs[0].text = new
                print(f"  EDIT  {stem} — office-role wording applied")
                changed = True
                break

    # -- compensation framework --
    if "COMPENSATION FRAMEWORK" in existing:
        print(f"  SKIP  {stem} — already has the section")
    else:
        target = None
        for anchor in DOCX_ANCHORS:
            for p in doc.paragraphs:
                if p.text.strip().upper().rstrip(":") == anchor:
                    target = p
                    break
            if target is not None:
                print(f"  ...   {stem} — inserting before '{anchor}'")
                break

        intro, bullets = COMP[key]
        built = [_heading(doc, "Compensation Framework"), _body(doc, intro)]
        built += [_bullet(doc, b) for b in bullets]

        if target is not None:
            for p in built:
                target._p.addprevious(p._p)
        else:
            print(f"  WARN  {stem} — no anchor matched; appended at end")
        changed = True

    if changed:
        doc.save(path)
        print(f"  OK    {stem} — saved")
    return changed


def main() -> None:
    print("HTML-sourced JDs")
    for stem, key in HTML_TARGETS.items():
        patch_html(stem, key)

    print("\ndocx-only JDs")
    for stem, key in DOCX_TARGETS.items():
        patch_docx(stem, key)

    print("\nDone.")


if __name__ == "__main__":
    main()
