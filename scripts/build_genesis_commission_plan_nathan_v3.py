"""Genesis — Service Commission Plan for Nathan, October 2026 revision (v3).

Supersedes Service-Commission-Plan-Sep2026.docx (the 15 September hand-edited
draft). Three changes came out of the October conversation between Nathan,
Derrick and Trent:

  1. Renewals pay on EVERY renewal, not "for up to one renewal". Revenue to
     Genesis is rewarded with commission so renewals never rank behind new
     business.
  2. The twelve-agreements-per-year target stays for the first year and is
     reviewed in October 2027 with a year of evidence behind it.
  3. Average agreement value drops from $20,000 to the realistic book. Two
     versions are built from the same text:
        A  -  uniform book: 12 x $5,000  ($60,000 a year)
        B  -  mixed book:   2 x $20,000 + 4 x $5,000 + 6 x $2,000  ($72,000)

Corrections carried in the same pass (all flagged to Joshua in the cover note):
  * Renewal rate column now matches the stated rule. The September table
    showed 0.5% against a 2.5% base, which is 20%, while the text said 25%.
    RENEWAL_FACTOR below is the single switch if Genesis prefers 0.5%.
  * "Once the sixteenth agreement ... the standard rate applies" corrected to
    "seventeenth ... accelerator", matching the rate table.
  * The orphan "Across 4 Years" heading (which referred to a chart that was
    no longer in the document) is removed; the six-year view moves into the
    Worked Examples section where it belongs.

Modelling assumptions are the ones implied by the September six-year table:
three-year agreement terms, 75% retention at each renewal, $85,000 base,
$10,000 benefit value. They are now stated explicitly in the document.

Format: Genesis canonical (jirah_docx helpers), matching the September draft.

Run:
    python scripts/build_genesis_commission_plan_nathan_v3.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # noqa: E402
from jirah_docx import (  # noqa: E402
    EM, EN, new_genesis_doc, title, subtitle, section, subsection,
    body, bullet, make_table,
)

OUT_DIR = ACTIVE_CLIENTS / "Genesis Systems" / "07 - Deliverables" / "Drafts"

# ---------------- plan parameters ----------------
STD_RATE = 0.025          # agreements 1-16 in the trailing twelve months
ACC_RATE = 0.030          # agreement 17 and above
ACC_THRESHOLD = 17
RENEWAL_FACTOR = 0.25     # renewal pays this share of the original rate
TERM_YEARS = 3            # agreement term implied by the September six-year view
RETENTION = 0.75
BASE_PAY = 85_000
BENEFIT_VALUE = 10_000
YEARS_SHOWN = 6
TARGET_PER_YEAR = 12

SCENARIOS = {
    "A": {
        "label": "Uniform book",
        "slug": "A-Uniform-Book",
        "book": [(12, 5_000)],
        "book_phrase": "twelve new agreements a year at an average value of $5,000",
        "confirm_phrase": (
            "The September modelling assumed $20,000. The realistic average is "
            "closer to $5,000, and every worked example in this document has "
            "been re-run at that level."
        ),
    },
    "B": {
        "label": "Mixed book",
        "slug": "B-Mixed-Book",
        "book": [(2, 20_000), (4, 5_000), (6, 2_000)],
        "book_phrase": (
            "twelve new agreements a year in the realistic mix "
            + EM + " two at $20,000, four at $5,000 and six at $2,000"
        ),
        "confirm_phrase": (
            "The September modelling assumed a flat $20,000. The realistic book "
            "is a mix: a couple of larger agreements a year around $20,000, a "
            "middle band around $5,000, and a long tail of smaller agreements "
            "around $2,000. Every worked example in this document has been "
            "re-run on that mix."
        ),
    },
}


# ---------------- formatting ----------------
def money(x: float) -> str:
    """$1,500 when whole, $281.25 otherwise. Pay documents stay exact."""
    x = round(x + 1e-9, 2)
    if abs(x - round(x)) < 0.005:
        return f"${int(round(x)):,}"
    return f"${x:,.2f}"


def pct(r: float) -> str:
    s = f"{r * 100:.3f}".rstrip("0").rstrip(".")
    if "." not in s:
        s += ".0"
    return s + "%"


def words(n: int) -> str:
    return {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six",
            7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven",
            12: "twelve", 16: "sixteen", 17: "seventeen"}.get(n, str(n))


# ---------------- modelling ----------------
def annual_book_value(book) -> float:
    return sum(n * v for n, v in book)


def six_year_rows(book):
    """Each year a fresh cohort of TARGET_PER_YEAR agreements is signed on
    TERM_YEARS terms. New-agreement commission is paid on annual value in each
    year of the term. At the end of a term RETENTION of the cohort renews, on a
    fresh TERM_YEARS term, at RENEWAL_FACTOR x the original rate, and keeps
    renewing indefinitely (the October change). All agreements sit under the
    standard rate at twelve a year."""
    acv = annual_book_value(book)
    rows = []
    for year in range(1, YEARS_SHOWN + 1):
        new_c = 0.0
        ren_c = 0.0
        for cohort in range(1, year + 1):
            age = year - cohort               # 0 in the signing year
            term_index = age // TERM_YEARS    # 0 = original term, 1 = first renewal...
            if term_index == 0:
                new_c += acv * STD_RATE
            else:
                ren_c += acv * (RETENTION ** term_index) * STD_RATE * RENEWAL_FACTOR
        total = BASE_PAY + BENEFIT_VALUE + new_c + ren_c
        rows.append([str(year), money(BASE_PAY), money(BENEFIT_VALUE),
                     money(new_c), money(ren_c) if ren_c else "N/A", money(total)])
    return rows


# ---------------- document ----------------
def build(key: str) -> Path:
    sc = SCENARIOS[key]
    book = sc["book"]
    acv = annual_book_value(book)
    std_ren = STD_RATE * RENEWAL_FACTOR
    acc_ren = ACC_RATE * RENEWAL_FACTOR
    out = OUT_DIR / f"Service-Commission-Plan-Oct2026-{sc['slug']}.docx"
    assert_no_legacy_segment(out)

    doc = new_genesis_doc(footer=True)

    title(doc, "SERVICE COMMISSION PLAN")
    subtitle(doc, "Genesis Building Controls  " + EM + "  Service & Warranty Lead  "
             + EM + "  Revised draft  " + EM + "  October 2026")

    # ---- About this plan ----
    section(doc, "About this plan")
    body(doc, "This document sets out how commission works in the Service & Warranty "
              "Lead role. It is the plan referred to in the job description, which "
              "committed Genesis to designing variable pay collaboratively during the "
              "first ninety days rather than handing it over finished.")
    body(doc, "This is the revised draft. It follows the September version and the "
              "conversation that version was written to start. Three things changed as "
              "a result: renewals now pay on every renewal rather than the first one "
              "only; the twelve-agreements-per-year target stays in place for the first "
              "year and is reviewed with real evidence behind it; and the worked examples "
              "are modelled on the realistic size of agreement rather than the $20,000 "
              "assumed in September. The mechanics are otherwise unchanged.")
    body(doc, "This is also the first commission plan in Genesis's history. What gets "
              "agreed here becomes the template for the Alberta service function and for "
              "any variable-pay role the company adds after it, so it is worth getting "
              "right rather than getting done.")

    # ---- What the plan pays on ----
    section(doc, "What the plan pays on")
    body(doc, "Commission is paid on the **gross annual value** of every service "
              "agreement you originate. That covers all three of the revenue motions in "
              "the role:")
    bullet(doc, "**Warranty conversion** " + EM + " projects coming out of their warranty "
                "period that you convert into a paid service agreement.")
    bullet(doc, "**Existing client expansion** " + EM + " new agreements inside the current "
                "client base, including software maintenance agreements and additional "
                "properties within a multi-site owner.")
    bullet(doc, "**New accounts** " + EM + " buildings Genesis does not currently serve, won "
                "through the site assessment funnel or your own outbound work.")
    body(doc, "Commission is calculated on the **annual** contract value, not on margin. "
              "That is deliberate. It means the number you are paid on is the same number "
              "on the agreement " + EM + " nothing is calculated behind the scenes, and you "
              "can work out what you have earned without asking anyone.")

    # ---- Your commission rate ----
    section(doc, "Your commission rate")
    body(doc, "The rate is graduated. It opens at one level and steps up as volume is "
              "proven, on a rolling twelve-month count of agreements signed. The rate "
              "that applies is the rate in effect at the point each agreement is signed.")
    make_table(doc,
               ["Agreements signed in the trailing 12 months", "Rate on new agreements",
                "Rate on renewals"],
               [[f"1 {EN} {ACC_THRESHOLD - 1} (standard rate)", pct(STD_RATE), pct(std_ren)],
                [f"{ACC_THRESHOLD} and above (accelerator)", pct(ACC_RATE), pct(acc_ren)],
                ["Ceiling", pct(ACC_RATE), pct(acc_ren)]],
               col_widths_in=[3.3, 1.7, 1.7])
    body(doc, "The step-up is earned inside the year rather than waited for. Once the "
              f"{words(ACC_THRESHOLD)}th agreement in a rolling twelve months is signed, "
              "the accelerator rate applies from that agreement forward " + EM + " it does "
              "not wait for an annual review.")
    body(doc, "On a single agreement:")
    example_rows = []
    for n, v in book:
        example_rows.append([f"{money(v)} new (standard rate)", pct(STD_RATE),
                             money(v * STD_RATE)])
    acc_example_value = book[-1][1] if key == "A" else 5_000
    example_rows.append([f"{money(acc_example_value)} new (accelerator)", pct(ACC_RATE),
                         money(acc_example_value * ACC_RATE)])
    make_table(doc, ["Agreement", "Rate", "Commission"], example_rows,
               col_widths_in=[3.3, 1.7, 1.7])

    # ---- How and when you are paid ----
    section(doc, "How and when you are paid")
    bullet(doc, "Commission is paid against **cash collected**, not against signature. "
                "Genesis pays you when the client has paid Genesis.")
    bullet(doc, "Commissions are released at the end of each quarter. Collection of the "
                "first invoice on an agreement triggers the commission in that quarter, "
                "for payout at quarter end.")
    bullet(doc, "On a multi-year agreement, commission is calculated on the **annual** "
                "value in each year the client pays " + EM + " not on the full multi-year "
                "total up front.")
    bullet(doc, "Because payment follows collection, there is no clawback. If a client "
                "stops paying, the agreement simply stops generating commission. Nothing "
                "already paid to you is ever reclaimed.")

    # ---- Renewals ----
    section(doc, "Renewals")
    body(doc, "Renewals are commissionable at **25% of the rate that applied to the "
              "original agreement**, on every renewal, for as long as the agreement "
              "stays in force. There is no limit on the number of renewals that pay.")
    body(doc, "The reasoning is straightforward. You originated the relationship, and "
              "keeping an agreement alive is real work " + EM + " the quarterly check-ins, "
              "the reporting, the follow-up on flagged items. It is less work than winning "
              "the agreement in the first place, which is why the rate steps down rather "
              "than staying flat. It does not step down to nothing, because an agreement "
              "that lapses is revenue Genesis loses.")
    body(doc, "It does not stop after the first renewal either. If renewals stopped "
              "paying at some point, they would always rank behind new business when your "
              "time is short, and that is exactly backwards for Genesis. Every renewal "
              "brings revenue in, so every renewal pays. An agreement renewing for the "
              "third time earns renewal commission exactly as it did the first time.")

    # ---- Discounts ----
    section(doc, "Discounts")
    body(doc, "Your authority to discount is unchanged: the standard 10% "
              "preventative-maintenance discount is built into every agreement, and you "
              "carry an additional 5% of discretion on total contract value.")
    body(doc, "Because commission is a percentage of contract value, a discount reduces "
              "your commission by exactly the same proportion automatically. There is no "
              "separate penalty clause and no additional calculation " + EM + " the "
              "arithmetic simply follows the contract. Discounting below your authority "
              "still requires Owner approval.")

    # ---- What is not commissionable ----
    section(doc, "What is not commissionable")
    body(doc, "Commission is paid on the service agreement itself. **Work billed to that "
              "client afterwards is not commissionable** " + EM + " corrective repairs, "
              "retrofits, upgrades, additional controllers, and project work that follows "
              "from being in the building.")
    body(doc, "This is worth being direct about, because it is the largest single design "
              "decision in the plan. It keeps the plan simple to administer, it keeps "
              "every conversation with the service technician about what the client needs "
              "rather than about who gets credit, and it means you never have to track or "
              "argue about the source of a downstream invoice.")
    body(doc, "It also means the follow-on work does not pay you. That work still matters "
              "enormously " + EM + " it is a significant part of why the role exists, and "
              "the quarterly check-in cadence and action-item follow-through in the job "
              "description remain core accountabilities measured on their own terms. It is "
              "simply accounted for through the activity and performance measures rather "
              "than through commission.")

    # ---- Approval and credit ----
    section(doc, "Approval and credit")
    body(doc, "Agreements above the thresholds in your job description require the "
              "Regional Manager's countersignature. **That is an approval control, not "
              "shared credit.** You receive full commission on any agreement you originate "
              "and close, regardless of who signs alongside you.")

    # ---- First two quarters ----
    section(doc, "Your first two quarters")
    body(doc, "The first ninety days of the role are activity-based by design, and because "
              "commission follows collection, the first payment naturally arrives some "
              "months after the first agreement is signed. That is a structural lag, not a "
              "reflection of performance.")
    body(doc, "To cover it, a **guaranteed minimum variable payment** applies for the first "
              "two quarters, set at approximately what the plan would pay at half of "
              "target. Any commission earned in those quarters is credited against the "
              "minimum rather than paid on top of it " + EM + " the minimum is a floor, not "
              "a bonus.")
    body(doc, "Commission is **retroactive to 15 August 2026**, your start date in the "
              "role, as committed in the job description. Any qualifying agreement signed "
              "since then is counted.")

    # ---- Worked examples ----
    section(doc, "Worked examples")
    body(doc, "All examples assume the agreement is collected normally and that the "
              "twelve agreements in the year all fall under the standard rate.")

    subsection(doc, "Across a full year")
    body(doc, f"Assuming {sc['book_phrase']}, a book worth {money(acv)} a year.")
    year_rows = []
    for n, v in book:
        year_rows.append([money(v), str(n), pct(STD_RATE), money(v * STD_RATE),
                          money(n * v * STD_RATE)])
    year_rows.append([f"**Year total", f"**{TARGET_PER_YEAR}", "", "",
                      f"**{money(acv * STD_RATE)}"])
    make_table(doc, ["Agreement value", "Agreements", "Rate", "Commission each",
                     "Commission"], year_rows,
               col_widths_in=[1.5, 1.1, 1.0, 1.5, 1.6])
    acc_bits = [f"{money(v * ACC_RATE)} on a {money(v)} agreement" for _, v in book]
    body(doc, f"Agreement {words(ACC_THRESHOLD)} and beyond in any rolling twelve months "
              f"earns {pct(ACC_RATE)} instead: " + ", ".join(acc_bits) + ".")

    subsection(doc, "On renewal")
    body(doc, "A renewal pays a quarter of the rate the original agreement was written at. "
              "Renewal commission is additional to the figures above, begins when the "
              "first agreements come up for renewal, and continues for as long as each "
              "agreement stays in force.")
    ren_rows = []
    for _, v in book:
        ren_rows.append([f"{money(v)} agreement, originally at the standard rate",
                         pct(std_ren), money(v * std_ren)])
    ren_rows.append([f"{money(acc_example_value)} agreement, originally at the accelerator",
                     pct(acc_ren), money(acc_example_value * acc_ren)])
    make_table(doc, ["Renewing agreement", "Rate", "Commission per renewal year"],
               ren_rows, col_widths_in=[3.6, 1.2, 1.9])

    subsection(doc, "Across six years")
    body(doc, "Here is what total compensation could look like under the plan. It assumes "
              f"{sc['book_phrase']}, signed on {words(TERM_YEARS)}-year terms, with "
              f"{int(RETENTION * 100)}% of each cohort renewing at the end of its term. "
              "Renewal commission continues on every subsequent renewal; the first "
              "cohort's second renewal falls in year seven, just beyond this table. "
              "Figures are exact, not rounded.")
    make_table(doc, ["Year", "Base pay", "Genesis benefit value", "New agreement "
                     "commission", "Renewal commission", "Total"],
               six_year_rows(book),
               col_widths_in=[0.6, 1.1, 1.3, 1.4, 1.3, 1.0])

    # ---- Review and changes ----
    section(doc, "Review and changes")
    bullet(doc, "Commission performance is reviewed in the monthly service-revenue review "
                "with the Regional Manager, alongside pipeline and activity.")
    bullet(doc, "The plan itself is reviewed annually in October, in line with every other "
                "review at Genesis.")
    bullet(doc, "Any change to rates or structure is agreed in writing before it takes "
                "effect and is never applied retroactively to agreements already signed.")

    # ---- Calibration ----
    section(doc, "What was confirmed")
    body(doc, "Two things were deliberately left open in the September draft, and both "
              "have now been talked through.")
    bullet(doc, "**The twelve-agreements-per-year target** stays in place for the first "
                "year. Whether it is the right number is best judged against a full year of "
                "warranty conversions and lapsed-contract recoveries rather than against a "
                "forecast, so it is reviewed at the October 2027 plan review with that "
                "evidence in hand.")
    bullet(doc, "**Average agreement value.** " + sc["confirm_phrase"] + " The rate bands "
                "have not moved with it for this first year; whether they should is part "
                "of the same October 2027 review.")
    body(doc, "The mechanics " + EM + " percentage of contract value, collection-based "
              "payment, graduated rate, renewals at a quarter of the original rate on "
              "every renewal " + EM + " are settled.")

    doc.save(out)
    return out


if __name__ == "__main__":
    for k in SCENARIOS:
        p = build(k)
        print(f"OK  {p}  ({p.stat().st_size:,} bytes)")
