"""Genesis - Service Commission Plan for Nathan, November 2026 revision (v4).

Supersedes the two October 2026 drafts (Service-Commission-Plan-Oct2026-A/B).
Two changes came out of the 30 October 2026 session between Trent and Joshua
(Fireflies: Genesis-Oct-30-26-Trent-Joshua-Weekly-Session-e4ae1dfb-a55d):

  1. The target is ANNUAL, not a monthly pace. "Twelve agreements a year" is
     replaced by an annual new-agreement value for year one (the book value of
     the scenario), reviewed in October 2027 against actuals, with the
     intention to raise it as larger agreements close. The number discussed
     for later years was around $150,000.
  2. A leadership-path principle: if the Service & Warranty Lead moves into a
     management seat, base wage is reset for that seat and a team-performance
     component replaces new-business commission. Renewal commission on his
     own agreements does not continue into management, because the team doing
     the renewal work earns it. Agreed as a principle on 30 October; Trent
     confirmed on 3 November that the detail is written when the role develops.

Everything else carries from v3: renewals pay on every renewal at 25% of the
original rate; realistic agreement values; collection-based payment;
graduated rate; two scenarios from the same text (A uniform / B mixed).
Open for Trent and Derrick: which scenario goes to Nathan.

Still flagged to Joshua: RENEWAL_FACTOR is 0.25 (0.625% on a 2.5% base).
The September table showed 0.5%; switch the constant if Genesis prefers it.

Format: Genesis canonical (jirah_docx helpers).

Run:
    python scripts/build_genesis_commission_plan_nathan_v4.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # noqa: E402
from jirah_docx import (  # noqa: E402
    EN, new_genesis_doc, genesis_footer, title, subtitle, section, subsection,
    body, bullet, make_table, force_field_update,
)

OUT_DIR = ACTIVE_CLIENTS / "Genesis Systems" / "07 - Deliverables" / "Drafts"

D = " " + EN + " "   # spaced en-dash (Genesis convention: never an em-dash)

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
LATER_YEAR_REFERENCE = 150_000   # the figure discussed on 30 October for later years

SCENARIOS = {
    "A": {
        "label": "Uniform book",
        "slug": "A-Uniform-Book",
        "book": [(12, 5_000)],
        "book_phrase": "twelve new agreements a year at an average value of $5,000",
        "mix_phrase": (
            "The pace to picture is one agreement a month. The dollar figure is "
            "the target; the count is the habit."
        ),
    },
    "B": {
        "label": "Mixed book",
        "slug": "B-Mixed-Book",
        "book": [(2, 20_000), (4, 5_000), (6, 2_000)],
        "book_phrase": (
            "twelve new agreements a year in the realistic mix"
            + D + "two at $20,000, four at $5,000 and six at $2,000"
        ),
        "mix_phrase": (
            "The pace to picture is one agreement a month, in a mix of six "
            "small, four mid-sized and two large. Quick wins keep the month "
            "moving; the larger agreements take longer to close and are what "
            "make the target worth having. A year of small agreements alone "
            "does not meet it."
        ),
    },
}


# ---------------- formatting ----------------
def money(x: float) -> str:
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


def book_count(book) -> int:
    return sum(n for n, _ in book)


def six_year_rows(book):
    acv = annual_book_value(book)
    rows = []
    for year in range(1, YEARS_SHOWN + 1):
        new_c = 0.0
        ren_c = 0.0
        for cohort in range(1, year + 1):
            age = year - cohort
            term_index = age // TERM_YEARS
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
    count = book_count(book)
    std_ren = STD_RATE * RENEWAL_FACTOR
    acc_ren = ACC_RATE * RENEWAL_FACTOR
    out = OUT_DIR / f"Service-Commission-Plan-Nov2026-{sc['slug']}.docx"
    assert_no_legacy_segment(out)

    doc = new_genesis_doc(footer=False)
    genesis_footer(doc.sections[0])

    title(doc, "SERVICE COMMISSION PLAN")
    subtitle(doc, "Genesis Building Controls  |  Service & Warranty Lead  "
             "|  Revised draft  |  November 2026")

    # ---- About this plan ----
    section(doc, "About this plan")
    body(doc, "This document sets out how commission works in the Service & Warranty "
              "Lead role. It is the plan referred to in the job description, which "
              "committed Genesis to designing variable pay collaboratively during the "
              "first ninety days rather than handing it over finished.")
    body(doc, "This is the November revision. It follows the September draft and the "
              "October conversation that draft was written to start. Since September, "
              "four things have changed: renewals pay on every renewal rather than the "
              "first one only; the worked examples are modelled on the realistic size "
              "of agreement rather than the $20,000 assumed in September; the target is "
              "now expressed as an annual figure rather than a monthly pace; and the "
              "plan states the principle that applies if the role grows into a "
              "leadership seat. The mechanics are otherwise unchanged.")
    body(doc, "This is also the first commission plan in Genesis's history. What gets "
              "agreed here becomes the template for the Alberta service function and for "
              "any variable-pay role the company adds after it, so it is worth getting "
              "right rather than getting done.")

    # ---- What the plan pays on ----
    section(doc, "What the plan pays on")
    body(doc, "Commission is paid on the **gross annual value** of every service "
              "agreement you originate. That covers all three of the revenue motions in "
              "the role:")
    bullet(doc, "**Warranty conversion**" + D + "projects coming out of their warranty "
                "period that you convert into a paid service agreement.")
    bullet(doc, "**Existing client expansion**" + D + "new agreements inside the current "
                "client base, including software maintenance agreements and additional "
                "properties within a multi-site owner.")
    bullet(doc, "**New accounts**" + D + "buildings Genesis does not currently serve, won "
                "through the site assessment funnel or your own outbound work.")
    body(doc, "Commission is calculated on the **annual** contract value, not on margin. "
              "That is deliberate. It means the number you are paid on is the same number "
              "on the agreement" + D + "nothing is calculated behind the scenes, and you "
              "can work out what you have earned without asking anyone.")

    # ---- Your target ----
    section(doc, "Your target")
    body(doc, f"The year-one target is **{money(acv)} of new service agreement value**, "
              "measured on the annual value of agreements signed in the twelve months "
              "from 15 August 2026. It is an annual figure on purpose. Service "
              "agreements do not arrive evenly, larger ones take longer to close, and a "
              "monthly quota would push the work toward whatever closes fastest.")
    body(doc, sc["mix_phrase"])
    body(doc, "Year one is the calibration year. The year-two target is set at the "
              "October 2027 review against a full year of warranty conversions, "
              "lapsed-contract recoveries and new accounts, not against a forecast. The "
              "intention is that it rises as the larger agreements start to land; the "
              f"figure talked about for later years is in the region of "
              f"{money(LATER_YEAR_REFERENCE)}, and whether that is a year-two or a "
              "year-three number is decided with the evidence in hand.")
    body(doc, "The target is a direction, not a gate on commission. Commission is paid "
              "on every agreement from the first one, whether or not the target is "
              "reached.")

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
              "the accelerator rate applies from that agreement forward" + D + "it does "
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
                "value in each year the client pays" + D + "not on the full multi-year "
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
              "keeping an agreement alive is real work" + D + "the quarterly check-ins, "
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
              "separate penalty clause and no additional calculation" + D + "the "
              "arithmetic simply follows the contract. Discounting below your authority "
              "still requires Owner approval.")

    # ---- What is not commissionable ----
    section(doc, "What is not commissionable")
    body(doc, "Commission is paid on the service agreement itself. **Work billed to that "
              "client afterwards is not commissionable**" + D + "corrective repairs, "
              "retrofits, upgrades, additional controllers, and project work that follows "
              "from being in the building.")
    body(doc, "This is worth being direct about, because it is the largest single design "
              "decision in the plan. It keeps the plan simple to administer, it keeps "
              "every conversation with the service technician about what the client needs "
              "rather than about who gets credit, and it means you never have to track or "
              "argue about the source of a downstream invoice.")
    body(doc, "It also means the follow-on work does not pay you. That work still matters "
              "enormously" + D + "it is a significant part of why the role exists, and "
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
              "minimum rather than paid on top of it" + D + "the minimum is a floor, not "
              "a bonus.")
    body(doc, "Commission is **retroactive to 15 August 2026**, your start date in the "
              "role, as committed in the job description. Any qualifying agreement signed "
              "since then is counted.")

    # ---- If the role grows into leadership ----
    section(doc, "If the role grows into leadership")
    body(doc, "This plan is written for the Service & Warranty Lead seat as it exists "
              "today: one person originating, closing and keeping the agreements. If the "
              "service function grows to the point where you lead a team, the seat "
              "changes and so does the pay structure. The principle is agreed now so "
              "there are no surprises later; the detail is written when the role develops.")
    bullet(doc, "**Base wage is reset for the leadership seat.** A management role carries "
                "a management base.")
    bullet(doc, "**A team-performance component replaces new-business commission.** You "
                "would earn on what the service team closes, not only on what you close "
                "yourself. Agreements you personally originate and close in the "
                "leadership seat are treated under the terms set at that time.")
    bullet(doc, "**Renewal commission goes with the renewal work.** The people keeping "
                "the agreements alive are the ones the renewal rate is for. When that "
                "work moves to your team, the renewal commission on those agreements "
                "moves with it, and your share of the outcome comes through the "
                "team-performance component instead. Renewal commission does not carry "
                "into a management seat as a standing entitlement.")
    body(doc, "Nothing in this section changes anything about the plan while you hold "
              "the current seat.")

    # ---- Worked examples ----
    section(doc, "Worked examples")
    body(doc, "All examples assume the agreement is collected normally and that the "
              f"{words(count)} agreements in the year all fall under the standard rate.")

    subsection(doc, "Across a full year")
    body(doc, f"Assuming {sc['book_phrase']}, a book worth {money(acv)} a year, which "
              "is the year-one target.")
    year_rows = []
    for n, v in book:
        year_rows.append([money(v), str(n), pct(STD_RATE), money(v * STD_RATE),
                          money(n * v * STD_RATE)])
    year_rows.append([f"**Year total", f"**{count}", "", "",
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
    body(doc, "Here is what total compensation could look like under the plan if the "
              f"year-one pace simply held. It assumes {sc['book_phrase']}, signed on "
              f"{words(TERM_YEARS)}-year terms, with {int(RETENTION * 100)}% of each "
              "cohort renewing at the end of its term. Renewal commission continues on "
              "every subsequent renewal; the first cohort's second renewal falls in year "
              "seven, just beyond this table. Figures are exact, not rounded. A rising "
              "target from year two would lift every row below it.")
    make_table(doc, ["Year", "Base pay", "Genesis benefit value", "New agreement "
                     "commission", "Renewal commission", "Total"],
               six_year_rows(book),
               col_widths_in=[0.6, 1.1, 1.3, 1.4, 1.3, 1.0])

    # ---- Review and changes ----
    section(doc, "Review and changes")
    bullet(doc, "Commission performance is reviewed in the monthly service-revenue review "
                "with the Regional Manager, alongside pipeline and activity.")
    bullet(doc, "The plan itself is reviewed annually in October, in line with every other "
                "review at Genesis. The October 2027 review sets the year-two target.")
    bullet(doc, "Any change to rates or structure is agreed in writing before it takes "
                "effect and is never applied retroactively to agreements already signed.")

    # ---- What was confirmed ----
    section(doc, "What was confirmed")
    body(doc, "The open items from the September draft have been talked through across "
              "October and the start of November.")
    bullet(doc, "**The target is annual.** Year one is " + money(acv) + " of new "
                "agreement value; the count of agreements describes the pace, not the "
                "quota. Year two is set at the October 2027 review with a year of "
                "evidence, with the intention that it rises.")
    bullet(doc, "**Average agreement value.** The September modelling assumed $20,000. "
                "The worked examples now use the realistic book, and the rate bands have "
                "not moved with it for this first year; whether they should is part of "
                "the October 2027 review.")
    bullet(doc, "**Leadership path.** Higher base plus team performance replaces "
                "personal commission if the seat becomes a management seat; renewal "
                "commission follows the renewal work.")
    bullet(doc, "**Base wage is unchanged.** Everything in this plan is additional to the "
                "base you already earn.")
    body(doc, "The mechanics" + D + "percentage of contract value, collection-based "
              "payment, graduated rate, renewals at a quarter of the original rate on "
              "every renewal" + D + "are settled.")

    force_field_update(doc)
    doc.save(out)
    return out


if __name__ == "__main__":
    for k in SCENARIOS:
        p = build(k)
        print(f"OK  {p}  ({p.stat().st_size:,} bytes)")
