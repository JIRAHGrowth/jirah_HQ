"""
Build the Genesis Leadership Summit day-60 commitments check-in as a Word
table with full borders, so Joshua can paste the grid into the Outlook draft
(the Graph draft API strips table border attributes from HTML bodies).

Source rows: Genesis-Leadership-Summit-Recap-v1.docx commitments table,
with a "where it stands" column added from the 30 Oct / 3 Nov / 17 Nov
session notes and the 2026-11-16 weekly tracker, and a blank "your update"
column for each leader to fill.

Canonical Genesis Word format via scripts/jirah_docx.py.
"""

import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    new_genesis_doc, title, subtitle, section, body, bullet, make_table,
    force_field_update,
)

OUT_PATH = (
    ACTIVE_CLIENTS
    / "Genesis Systems"
    / "07 - Deliverables"
    / "Drafts"
    / "Genesis-Summit-Commitments-Day-60-Check-In.docx"
)
assert_no_legacy_segment(OUT_PATH)

YOUR = "Your update."
ROWS = [
    ("Trent", "Recruit estimator capacity for Calgary and Vancouver both.",
     "Calgary has moved. Vancouver: your update."),
    ("", "Settle the third senior controls technologist.", YOUR),
    ("", "One-on-ones with staff who have expressed Calgary interest.", YOUR),
    ("", "Drive the operations software to launch.",
     "Go-live is set for the end of January at the latest, so this one closes "
     "in the new year rather than by 31 December. The walkthrough with Jason "
     "is the next step."),
    ("", "Communicate the new leadership structure to all staff.",
     "Year-end summary to all staff is in draft for December."),
    ("Tanya", "Location-level profit and loss in the monthly routine.",
     "Classes are in QuickBooks; cost allocation by location is the December "
     "step. Your update on when the first monthly view lands."),
    ("", "Time-and-material billing on a deadline right after progress billing.", YOUR),
    ("", "Own apprentice hours, schooling and pay progression.", YOUR),
    ("", "One monthly financial update to Trent (draft figures are fine).",
     "Your update. Has the first one gone out?"),
    ("Trevor", "Finalize the assemblies list so pricing updates at component level.", YOUR),
    ("", "Monthly or quarterly portfolio review with the regional managers and Tanya.",
     "Your update. Has the first one been held or booked?"),
    ("", "Qualify contractor relationships before moving them to no-response.", YOUR),
    ("Derrick", "Recurring one-on-ones in the calendar, starting with Charles.", YOUR),
    ("", "The deliberate conversation with the Vancouver team about the regional "
         "manager role.", YOUR),
    ("", "Fix personal task capture. Get hands-on in the operations software. "
         "Delegate rather than absorb the day's fires.", YOUR),
    ("Lance", "(30 days) Review the new project manager job descriptions with Jake "
              "and James, inside the annual review process.",
     "The annual review guide and form reached Trent on 16 November, later than "
     "this item needed. That delay is mine. Let's restate this one in our "
     "one-on-one on the 8th."),
    ("", "Train the controls designer and delegate engineering work.", YOUR),
    ("", "Improve office-wide communication, not only one-to-one.", YOUR),
    ("", "Begin a monthly review of project workload and dollars.", YOUR),
    ("", "Re-engage existing clients directly.", YOUR),
    ("Joshua", "(30 days) Deliver the vacation request process ahead of the "
               "November to December window.",
     "Done. Policy effective 15 November; the booking window is open now."),
    ("", "Rebuild the cadence chart role by role.",
     "Done. Operating Cadence v3 issued 19 October and built into the job "
     "descriptions. Tell me where it is not actually running yet."),
    ("", "Build the decision-making tree.",
     "In progress. Scope is set; a draft comes to you before 31 December."),
    ("", "Circulate these commitments and resurface them every thirty days.",
     "This check-in. The next one is the 31 December close-out."),
]

OPEN_ITEMS = [
    "Technical and Engineering Lead: Lance holds the seat on an interim basis.",
    "Safety accountability: a named owner is in discussion. The program gets "
    "mapped by early February.",
    "Project win-rate method: the bid log from the student team is the first "
    "version of this.",
    "Foreman A and B classifications, project-manager vehicle eligibility, "
    "regional wage structures: to be settled before the annual review cycle. "
    "The Calgary wage anchor is now set.",
]


def build():
    doc = new_genesis_doc()
    title(doc, "LEADERSHIP SUMMIT COMMITMENTS")
    subtitle(doc, "Day-60 check-in  |  2 October to 31 December 2026  |  "
                  "Reply by Friday 5 December")
    body(doc, "The commitments each leader stated on 2 October, with where "
              "each one stands as of 25 November and a column for your own "
              "one-line update. The next quarterly leadership meeting in "
              "January opens against this page.")
    make_table(
        doc,
        ["Who", "Commitment", "Where it stands", "Your update"],
        [list(r) + [""] for r in ROWS],
        col_widths_in=[0.8, 2.35, 2.45, 0.9],
    )
    section(doc, "STILL NEEDING AN OWNER")
    for item in OPEN_ITEMS:
        bullet(doc, item)
    force_field_update(doc)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_PATH)
    print("Wrote:", OUT_PATH)


if __name__ == "__main__":
    build()
