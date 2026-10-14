"""Genesis — Service Commission Plan for Nathan (Service & Warranty Coordinator/Lead).

v2 supersedes the August "Commission Model Options" document. That version put
three options on the table; the 25 August session with Trent closed most of the
open decisions, so this version is a single recommended plan priced at three
rates rather than a menu.

Decisions taken 2026-08-25 (Trent + Joshua), all reflected here:
  * Percentage of gross contract value — NOT flat dollar bands. Trent's
    reasoning: flat bands let a seller discount to close without losing pay.
  * Gross contract value, NOT margin. Margin can be worked.
  * Pull-through work (corrective, retrofit, upgrade) is OUT of scope.
  * Renewals paid, at a reduced rate.
  * Rate well under 5%; Trent floated 2.5-3%.
  * Graduated — open at a lower rate, step up on proven volume, then cap.
  * Regional Manager countersignature is approval only, never shared credit.
  * No further reduction to base pay. Future hires may start lower.

Style follows the August document: JIRAH advisory format (not the Genesis
canonical JD/letter template) — Calibri, navy #1F3352 headings, slate #4A5568
supporting text, letter page with 1" margins.

Run:
    python scripts/build_genesis_commission_model.py
"""
from __future__ import annotations

import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # noqa: E402

# INTERNAL. Contains Nathan's base salary, Genesis's loaded cost per head, the
# net-position modelling and guidance on running the negotiation. Deliberately
# named so it can never be confused with the staff-facing plan that goes to
# Nathan (Service-Commission-Plan-Nathan-v1.docx, Genesis canonical format).
OUT = (
    ACTIVE_CLIENTS / "Genesis Systems" / "07 - Deliverables" / "Drafts"
    / "Genesis-Commission-INTERNAL-Brief-Trent-v2.docx"
)

NAVY = RGBColor(0x1F, 0x33, 0x52)
SLATE = RGBColor(0x4A, 0x55, 0x68)
INK = RGBColor(0x00, 0x00, 0x00)
RULE = "D9D2C4"
HDR_BG = "1F3352"
ALT_BG = "F4F1EA"


# ---------- helpers ----------
def run(p, text, *, size=10.5, bold=False, italic=False, color=INK):
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    r.font.color.rgb = color
    return r


def para(doc, text="", *, size=10.5, bold=False, italic=False, color=INK,
         after=8, before=0, align=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(before)
    if align is not None:
        p.alignment = align
    if text:
        run(p, text, size=size, bold=bold, italic=italic, color=color)
    return p


def rich(doc, segments, *, after=8, size=10.5):
    """segments = [(text, bold), ...]"""
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(after)
    for text, bold in segments:
        run(p, text, size=size, bold=bold)
    return p


def h1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.keep_with_next = True
    run(p, text, size=15, bold=True, color=NAVY)
    return p


def h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run(p, text, size=11.5, bold=True, color=NAVY)
    return p


def bullet(doc, segments, *, size=10.5):
    if isinstance(segments, str):
        segments = [(segments, False)]
    try:
        p = doc.add_paragraph(style="List Bullet")
    except KeyError:
        p = doc.add_paragraph()
        run(p, "•  ", size=size)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Inches(0.28)
    for text, bold in segments:
        run(p, text, size=size, bold=bold)
    return p


def shade(cell, hexfill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hexfill)
    tcPr.append(shd)


def table(doc, headers, rows, *, widths=None, size=9.5):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, htxt in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ""
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.space_before = Pt(2)
        run(p, htxt, size=size, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))
        shade(c, HDR_BG)
    for ri, rowvals in enumerate(rows):
        cells = t.add_row().cells
        for i, val in enumerate(rowvals):
            c = cells[i]
            c.text = ""
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.space_before = Pt(2)
            bold = val.startswith("**")
            run(p, val.replace("**", ""), size=size, bold=bold)
            if ri % 2 == 1:
                shade(c, ALT_BG)
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths):
                row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return t


def note(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.left_indent = Inches(0.12)
    run(p, text, size=9, italic=True, color=SLATE)
    return p


# ---------- build ----------
def build() -> Path:
    assert_no_legacy_segment(OUT)
    doc = Document()

    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(10.5)
    for s in doc.sections:
        s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Inches(1)

    # ---- masthead ----
    para(doc, "JIRAH GROWTH PARTNERS", size=8.5, bold=True, color=SLATE, after=2)
    para(doc, "Service Commission Plan", size=22, bold=True, color=NAVY, after=2)
    para(doc, "Service & Warranty Coordinator/Lead, Genesis Building Controls Ltd.",
         size=12, color=SLATE, after=2)
    para(doc, "Prepared for Trent Novakowski  ·  Recommended plan, v2  ·  September 2026",
         size=9.5, color=SLATE, after=14)

    # ---- 1 ----
    h1(doc, "What changed since August")
    para(doc, "The August document put three options on the table. The 25 August "
              "conversation closed most of the open questions, so this version is no "
              "longer a menu — it is one recommended plan, priced at three rates so "
              "you can choose where to land.")
    para(doc, "Six decisions came out of that session:")
    bullet(doc, [("Percentage, not flat dollar bands. ", True),
                 ("Your reasoning was the deciding one: with fixed bands a seller can "
                  "knock $2,000 off to close and be paid identically. A percentage makes "
                  "discounting cost him something, so contracts get sold at their real value.", False)])
    bullet(doc, [("Percentage of gross contract value, not margin. ", True),
                 ("Margin can be worked, and Genesis does not yet have job-level costing "
                  "reliable enough to defend a margin figure every month.", False)])
    bullet(doc, [("Pull-through work is out. ", True),
                 ("Corrective work, retrofits and upgrades billed after the agreement is "
                  "signed are not commissionable. This removes the tracking burden and "
                  "protects the working relationship with the service technician — it also "
                  "has a consequence, covered in section five.", False)])
    bullet(doc, [("Renewals are paid, at a reduced rate. ", True),
                 ("He initiated the relationship, and keeping a contract alive is real work "
                  "— less work than winning it, which is why the rate steps down rather than "
                  "disappearing.", False)])
    bullet(doc, [("The rate sits well under 5%. ", True),
                 ("You floated two and a half to three. The modelling below runs 2.0%, 2.5% "
                  "and 3.0% so the choice is made against real numbers.", False)])
    bullet(doc, [("Graduated, with a cap. ", True),
                 ("Open at a lower rate, step up on proven volume, stop at a ceiling. "
                  "Your words: show us you can do it first.", False)])
    para(doc, "Two things were also settled that are not commission design but bear on it. "
              "Base pay is not being reduced again — the advice on that was unambiguous, and "
              "a second reduction would carry real exposure. And the Regional Manager's "
              "countersignature above the authority threshold is an approval control only; "
              "Nathan keeps full credit on anything he originates.", after=10)

    # ---- 2 ----
    h1(doc, "The arithmetic, corrected")
    para(doc, "The August document modelled a $70,000 base because that was the working "
              "estimate. The real figure is $85,000, which moves every number in the plan "
              "and is worth seeing before the rate is chosen.")
    para(doc, "At 10% to 15% employer burden — CPP, EI, WCB and vacation accrual — the "
              "loaded cost of the seat is roughly $93,500 to $97,750. The modelling below "
              "uses $95,000, before mileage, phone, or a dollar of commission.")

    table(doc,
          ["Year", "Active agreements", "Revenue", "Gross margin at 25%", "Loaded cost of role"],
          [["Year 1", "12 new", "$240,000", "$60,000", "$95,000"],
           ["Year 2", "12 renew + 12 new", "$480,000", "$120,000", "$95,000"],
           ["Year 3", "24 renew + 12 new", "$720,000", "$180,000", "$95,000"],
           ["**Three-year total", "**36 sold", "**$1,440,000", "**$360,000", "**$285,000"]],
          widths=[1.0, 1.5, 1.15, 1.45, 1.4])
    note(doc, "Assumes a $20,000 average annual contract value and full retention. "
              "The 25% service gross margin is your figure, confirmed on 25 August.")

    para(doc, "Two things follow. The role does not pay for itself in year one — the gap is "
              "about $35,000 before commission, wider than the August draft showed because "
              "the base is higher. And it does earn out: year two turns positive, and across "
              "three years the agreements produce $360,000 of margin against $285,000 of cost.", after=10)

    # ---- 3 ----
    h1(doc, "The plan")
    para(doc, "A percentage of the gross annual contract value on every service agreement "
              "Nathan originates, paid against cash collected rather than signature, with "
              "renewals paid at a quarter of the original rate.")

    h2(doc, "How it is calculated")
    bullet(doc, [("Commission = rate × annual contract value.", True)])
    bullet(doc, "Half is released when the first invoice is collected. The other half is "
                "released when the third consecutive monthly payment is collected.")
    bullet(doc, [("Renewals pay 25% of the rate that applied to the original agreement", True),
                 (", for a maximum of three renewals.", False)])
    bullet(doc, "Multi-year agreements are commissioned on the annual value, in each year "
                "the client pays — not on the total contract value up front.")
    bullet(doc, "Because payment follows collection, there is no clawback machinery. A client "
                "who stops paying simply stops generating commission.")

    h2(doc, "The graduated rate")
    para(doc, "Volume is counted on a rolling twelve months, so the step-up is earned rather "
              "than waited for. The rate applies to each agreement as it is signed.", after=6)
    table(doc,
          ["Agreements in the trailing 12 months", "Rate on new agreements", "Rate on renewals"],
          [["1 – 8 — opening rate", "2.0%", "0.50%"],
           ["9 – 16 — standard rate", "2.5%", "0.625%"],
           ["17 and above — accelerator", "3.0%", "0.75%"],
           ["**Ceiling", "**3.0%", "**0.75%"]],
          widths=[2.9, 1.8, 1.8])
    note(doc, "An alternative is a simple annual step-up reviewed each October. The rolling "
              "version is recommended because it pays inside the year the performance happens, "
              "which matters for a man watching whether the structure works.")

    h2(doc, "Why discounting no longer needs a separate rule")
    para(doc, "The August draft cut the placement fee to 60% if Nathan used his additional 5% "
              "discount authority. Under a percentage that clause can be retired — if he "
              "discounts, his commission falls by exactly the same proportion, automatically. "
              "One less rule to administer and to argue about.", after=10)

    # ---- 4 ----
    h1(doc, "What it costs, at each rate")
    para(doc, "At the twelve-a-year target, a $20,000 average contract, and full retention.")
    table(doc,
          ["Rate", "Year 1", "Year 2", "Year 3", "Three-year", "Share of 3-yr margin"],
          [["2.0%", "$4,800", "$6,000", "$7,200", "$18,000", "5.0%"],
           ["2.5%", "$6,000", "$7,500", "$9,000", "$22,500", "6.25%"],
           ["3.0%", "$7,200", "$9,000", "$10,800", "$27,000", "7.5%"]],
          widths=[0.75, 1.0, 1.0, 1.0, 1.15, 1.6])

    h2(doc, "Sensitivity to volume, at the 2.5% standard rate")
    table(doc,
          ["Agreements per year", "Year 1", "Year 2", "Year 3", "Three-year"],
          [["6", "$3,000", "$3,750", "$4,500", "$11,250"],
           ["12 — target", "$6,000", "$7,500", "$9,000", "$22,500"],
           ["18", "$9,000", "$11,250", "$13,500", "$33,750"]],
          widths=[1.7, 1.15, 1.15, 1.15, 1.3])

    h2(doc, "What the graduated structure actually costs")
    para(doc, "The brackets above price a flat rate, which is the right way to bound the "
              "decision. The recommended graduated structure lands lower, because the opening "
              "rate applies to the first eight agreements every rolling year.")
    table(doc,
          ["New agreements per year", "How the rate applies", "New-agreement commission"],
          [["6", "All at 2.0%", "$2,400"],
           ["12 — target", "8 at 2.0%, then 4 at 2.5%", "$5,200"],
           ["18", "8 at 2.0%, 8 at 2.5%, 2 at 3.0%", "$8,400"],
           ["24", "8 at 2.0%, 8 at 2.5%, 8 at 3.0%", "$12,000"]],
          widths=[1.85, 2.5, 1.85])

    h2(doc, "Genesis's net position")
    para(doc, "Gross margin from agreements, less the loaded cost of the seat, less commission "
              "under the recommended graduated structure at the twelve-a-year target.")
    table(doc,
          ["Year", "Gross margin", "Loaded cost", "Commission", "Net"],
          [["Year 1 — 12 new", "$60,000", "$95,000", "$5,200", "−$40,200"],
           ["Year 2 — +12 renew", "$120,000", "$95,000", "$6,500", "+$18,500"],
           ["Year 3 — +24 renew", "$180,000", "$95,000", "$7,800", "+$77,200"],
           ["**Cumulative", "**$360,000", "**$285,000", "**$19,500", "**+$55,500"]],
          widths=[1.35, 1.25, 1.2, 1.2, 1.15])
    note(doc, "Renewal commission is 25% of the rate that applied to the original agreement, so "
              "the year-two and year-three figures blend renewals written at both 2.0% and 2.5%. "
              "Every dollar of pull-through work these agreements generate sits on top of this "
              "and is kept entirely by Genesis — none of it is modelled here.")

    # ---- 5 ----
    h1(doc, "The thing to walk in knowing")
    para(doc, "Nathan will do this arithmetic before the meeting, so it is worth doing first.")
    rich(doc, [("At the target of twelve agreements a year, the graduated structure pays him about ", False),
               ("$5,200 in year one", True),
               (" — total compensation around $90,000. At eighteen a year, with renewal income "
                "layered on by year three, he reaches roughly ", False),
               ("$99,000", True),
               (". His previous salary was approximately $115,000.", False)])
    para(doc, "So the plan does not restore him, and no defensible rate would. Paying him back "
              "to $115,000 on twelve agreements would take a rate above 12%, which is half the "
              "gross margin on the work. The gap is structural, not a matter of tuning the "
              "percentage.")
    para(doc, "That is not an argument against the plan. It is an argument for being explicit "
              "about what the plan is: ", after=4)
    bullet(doc, [("It is upside on a reset base, not a path back to the old number.", True)])
    bullet(doc, "If restoration is genuinely the goal, the only lever large enough is "
                "pull-through revenue — which you have decided against, for reasons that hold.")
    para(doc, "Both positions are defensible. What matters is that you pick one deliberately, "
              "because Nathan will ask, and the answer should not be improvised in the room.",
         before=4, after=10)

    h2(doc, "One consequence of excluding pull-through")
    para(doc, "Excluding it keeps the plan simple, keeps every dollar of follow-on work with "
              "Genesis, and protects the relationship with the service technician — all real "
              "gains. The cost is that nothing in his pay asks him to chase the work that "
              "being on site is supposed to surface.")
    para(doc, "His job description already carries it — quarterly check-ins, converting flagged "
              "action items into scoped work, cross-property expansion. So the accountability "
              "exists without the incentive behind it. That is workable, but it means the "
              "activity targets in the job description have to do the job the commission is not "
              "doing, and they need to be tracked as seriously as the contract count.", after=10)

    # ---- 6 ----
    h1(doc, "Protecting the first two quarters")
    para(doc, "The first ninety days are activity-only by design, and collection-based payment "
              "means his first commission lands months after his first sale. On a base that has "
              "already come down, that is a slow start that is structural rather than "
              "performance-related.")
    para(doc, "A guaranteed minimum variable payment for the first two quarters — set at roughly "
              "what the plan would pay at half of target, so about $1,500 a quarter — costs "
              "little, removes any argument for touching base pay, and gives him something "
              "concrete while the pipeline fills.", after=10)

    # ---- 7 ----
    h1(doc, "Still to confirm")
    para(doc, "Three of these are quick; the third changes the modelling if it moves.")
    bullet(doc, [("Loaded cost. ", True),
                 ("Tanya has the exact figure. The $95,000 used here is the midpoint of a "
                  "10–15% burden assumption.", False)])
    bullet(doc, [("Average contract value. ", True),
                 ("Every table assumes $20,000. If the real book skews smaller or larger, "
                  "the rate choice should move with it.", False)])
    bullet(doc, [("The twelve-a-year target. ", True),
                 ("Nathan and Derrick should both sanity-check it against the actual warranty "
                  "pipeline and the lapsed-contract list before it becomes the number "
                  "everything is measured against.", False)])
    bullet(doc, [("Written plan requirements. ", True),
                 ("Confirm with employment counsel what BC requires a commission plan to "
                  "contain, particularly on termination and on what happens to unpaid "
                  "commission at the point of departure.", False)])

    # ---- 8 ----
    h1(doc, "Running the conversation")
    para(doc, "You said you want Nathan in the conversation rather than handed a plan — and "
              "also that you want any changes to be minor. Those two things are compatible if "
              "the room is framed properly.")
    bullet(doc, [("Bring the rate as a range, not a number. ", True),
                 ("Walking in with 2.0–3.0% and the volume logic behind it invites him into "
                  "the mechanism rather than into a negotiation over a single figure.", False)])
    bullet(doc, [("Show him the graduated table. ", True),
                 ("It answers \"why not more\" before it is asked — the higher rate exists, "
                  "it is just earned on volume.", False)])
    bullet(doc, [("Name the restoration question yourself. ", True),
                 ("If you raise it before he does, it is a candid conversation about what the "
                  "role can carry. If he raises it first, it becomes a grievance.", False)])
    bullet(doc, [("Confirm retroactivity to 15 August. ", True),
                 ("It was committed in the job description and it is the cheapest goodwill "
                  "available in this conversation.", False)])
    para(doc, "Sequence: you and Derrick align first, then the two of you take it to Nathan. "
              "Derrick is his Regional Manager and should not be hearing the structure for the "
              "first time in the same room he is meant to support it in.", before=4)

    doc.save(OUT)
    return OUT


if __name__ == "__main__":
    p = build()
    print(f"OK  {p}  ({p.stat().st_size:,} bytes)")
