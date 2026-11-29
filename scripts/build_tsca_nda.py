"""
Build the JIRAH / TSCA Non-Disclosure Agreement with the per-person
Schedule A acknowledgement.

Why this document exists: the Statement of Work TSCA signed on 20 October
2026 says "every student signs JIRAH's confidentiality form." No such form
existed. This builds it.

Base precedent: the Smith + Andersen Mutual NDA (June 2026, signed), which is
JIRAH's best-drafted confidentiality paper - five-year survival, compelled
disclosure clause, return-and-certify, and the enterprise AI tools clause.
The older 05 - Corporate NDA template is too thin (two-year term, no AI
clause, no remedies) and is not used.

Structure:
  Part 1  NDA between JIRAH Growth Consulting Ltd. and TSCA. One-way toward
          JIRAH and its two named clients (Genesis Building Controls Ltd.
          and StixAnalytix), who are intended beneficiaries.
  Schedule A  One-page individual acknowledgement signed by every student,
          each TSCA executive, and the faculty advisor before any access.

Plain language where the law allows it. This is a draft for Joshua's review;
it is not legal advice and has not been reviewed by counsel.

Run:
    python scripts/build_tsca_nda.py
"""

import os
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

from _paths import CORPORATE, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    FONT, MUTED, new_genesis_doc, title, subtitle, body, bullet, make_table,
)

OUT_PATH = CORPORATE / "Legal & Agreements" / "TSCA" / "JIRAH-TSCA-Non-Disclosure-Agreement-v1.docx"
assert_no_legacy_segment(OUT_PATH)

NAVY = RGBColor(0x1F, 0x33, 0x52)
JIRAH = "JIRAH Growth Consulting Ltd."
JIRAH_ADDR = "3610 Weston Rd., Kelowna, BC V1X 6K2"
TSCA = "Trinity Student Consulting Association"
TWU = "Trinity Western University, Langley, BC"
SOW_DATE = "20 October 2026"
END_DATE = "9 April 2027"


def clause(doc, num, head, text=""):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(f"{num}.  {head}")
    r.bold = True
    r.font.name = FONT
    r.font.size = Pt(11)
    r.font.color.rgb = NAVY
    if text:
        body(doc, text)


def sub(doc, letter, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Pt(22)
    p.paragraph_format.first_line_indent = Pt(-16)
    p.paragraph_format.space_after = Pt(2)
    from jirah_docx import add_runs  # type: ignore
    add_runs(p, f"({letter})  {text}")


def sig_block(doc, left_party, left_name, left_title, right_party, right_name, right_title):
    make_table(
        doc,
        [left_party, right_party],
        [
            ["\n\n____________________________________", "\n\n____________________________________"],
            [f"Per: {left_name}", f"Per: {right_name}"],
            [left_title, right_title],
            ["Date: ____________________", "Date: ____________________"],
        ],
        col_widths_in=[3.35, 3.35],
    )


def build():
    doc = new_genesis_doc()
    normal = doc.styles["Normal"]
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.line_spacing = 1.0

    title(doc, "NON-DISCLOSURE AGREEMENT")
    subtitle(doc, f"{JIRAH}  and  {TSCA}")
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Draft v1 for JIRAH review  |  21 October 2026  |  Not yet reviewed by counsel")
    r.font.name = FONT; r.font.size = Pt(9.5); r.font.color.rgb = MUTED

    body(doc,
         f"This Non-Disclosure Agreement (the \"Agreement\") is made as of the ____ day of October 2026 "
         f"between {JIRAH}, a British Columbia company with its principal office at {JIRAH_ADDR} "
         f"(\"JIRAH\"), and the {TSCA}, a student association at {TWU} (\"TSCA\"). JIRAH and TSCA are "
         f"together the \"Parties\".")

    clause(doc, 1, "Purpose",
           f"JIRAH and TSCA signed a Statement of Work dated {SOW_DATE} (the \"SOW\") under which TSCA "
           f"student teams carry out consulting work directed by JIRAH for two JIRAH clients: Genesis "
           f"Building Controls Ltd. (\"Genesis\") and StixAnalytix (together, the \"Clients\"). To do that "
           f"work, JIRAH will share information that belongs to JIRAH and to the Clients. This Agreement "
           f"sets out how TSCA and the people working under it must protect that information. The work "
           f"described in the SOW is the \"Purpose\".")

    clause(doc, 2, "What is confidential",
           "\"Confidential Information\" means all non-public information that JIRAH or a Client makes "
           "available to TSCA or to any Covered Person, in any form, whether or not it is marked "
           "confidential. It includes, without limitation:")
    sub(doc, "a", "strategic plans, reports, assessments and expansion plans prepared by JIRAH for a Client;")
    sub(doc, "b", "financial statements, budgets, forecasts, receivables, pricing, margins, bid data and bid results;")
    sub(doc, "c", "standard operating procedures, checklists, authority matrices, organizational charts, job descriptions and internal policies;")
    sub(doc, "d", "the identities of a Client's customers, prospects, suppliers, contractors and employees, and anything about a named employee;")
    sub(doc, "e", "survey results, interview notes, meeting notes and recordings;")
    sub(doc, "f", "product, software, data and go-to-market information belonging to StixAnalytix;")
    sub(doc, "g", "JIRAH's own methods, templates, frameworks and client lists; and")
    sub(doc, "h", "any notes, analyses, drafts or other material that a Covered Person creates from the above.")

    clause(doc, 3, "What is not confidential",
           "Confidential Information does not include information that TSCA can show:")
    sub(doc, "a", "is or becomes public through no fault of TSCA or a Covered Person;")
    sub(doc, "b", "TSCA or the Covered Person lawfully knew before it was disclosed under this Agreement;")
    sub(doc, "c", "was lawfully received from a third party who was free to disclose it; or")
    sub(doc, "d", "was developed independently without use of any Confidential Information.")

    clause(doc, 4, "Covered Persons",
           "A \"Covered Person\" is any TSCA student, executive, project coordinator, or faculty advisor who "
           "works on, coordinates, reviews or has access to any part of the Purpose. TSCA will:")
    sub(doc, "a", "make sure every Covered Person signs the acknowledgement in Schedule A before receiving any Confidential Information;")
    sub(doc, "b", "give JIRAH a list of Covered Persons at kickoff and keep it current;")
    sub(doc, "c", "limit access to the Confidential Information each Covered Person needs for their assigned project; and")
    sub(doc, "d", "be responsible to JIRAH for any breach of this Agreement by a Covered Person as if TSCA had committed it.")

    clause(doc, 5, "TSCA's obligations",
           "TSCA will, and will ensure each Covered Person will:")
    sub(doc, "a", "use Confidential Information only for the Purpose;")
    sub(doc, "b", "not disclose Confidential Information to anyone other than a Covered Person who has signed Schedule A, JIRAH, or the Client it belongs to, without JIRAH's prior written consent;")
    sub(doc, "c", "keep all Confidential Information in the shared workspace JIRAH provides, and not copy it to personal email, personal cloud storage, removable media or any other location;")
    sub(doc, "d", "keep each Client's material separate from the other Client's material;")
    sub(doc, "e", "not contact any customer, prospect, supplier, contractor or employee of a Client about the Purpose except through JIRAH, or as JIRAH has expressly arranged in writing for a named task;")
    sub(doc, "f", "when using AI tools or other third-party software on Confidential Information, use only tools and accounts approved by JIRAH, with training and data-sharing settings turned off, and never paste Confidential Information into a consumer or personal AI account;")
    sub(doc, "g", "protect Confidential Information with at least the care a reasonable person would use for their own sensitive information; and")
    sub(doc, "h", "tell JIRAH promptly, and in any case within two business days, of any loss, unauthorized use or disclosure of Confidential Information.")

    clause(doc, 6, "Ownership of the work",
           "All reports, trackers, procedures, models, lists, specifications and other work product created "
           "under the SOW belong to the Client for which they were created on delivery, as the SOW states. "
           "Nothing in this Agreement gives TSCA or any Covered Person any licence or right in Confidential "
           "Information or in the work product, except the limited right to use Confidential Information for "
           "the Purpose.")

    clause(doc, 7, "Resumes, portfolios and references",
           "A Covered Person may describe their work under the SOW in a resume, portfolio or application "
           "only in general terms that do not name a Client, disclose any figure, or reveal any Confidential "
           "Information, and only with JIRAH's prior written approval of the wording. A Covered Person may "
           "name JIRAH Growth Partners as the supervising firm. JIRAH will provide references as the SOW "
           "describes.")

    clause(doc, 8, "Return and destruction",
           f"On completion of the SOW, on termination of the SOW or this Agreement, or at any time on JIRAH's "
           f"written request, TSCA will return or permanently delete all Confidential Information in its "
           f"possession or in the possession of any Covered Person, and within ten business days confirm in "
           f"writing to JIRAH that this has been done. The SOW is scheduled to end on {END_DATE}.")

    clause(doc, 9, "Term and survival",
           "This Agreement starts on the date above and continues for as long as the SOW is in effect. The "
           "obligations in sections 5 through 8 survive for five years after the SOW ends, or for as long as "
           "the information remains confidential, whichever is longer. Obligations relating to personal "
           "information about identifiable individuals survive indefinitely.")

    clause(doc, 10, "Required disclosure",
           "If TSCA or a Covered Person is required by law or legal process to disclose Confidential "
           "Information, they will give JIRAH prompt written notice so that JIRAH or the Client can seek a "
           "protective order, and will disclose only what is legally required.")

    clause(doc, 11, "Remedies",
           "TSCA agrees that a breach of this Agreement could cause harm to JIRAH or a Client that money "
           "alone cannot repair, and that JIRAH and each Client may seek an injunction or other equitable "
           "relief in addition to any other remedy. The Clients are intended beneficiaries of this Agreement "
           "and may enforce it directly.")

    clause(doc, 12, "General")
    sub(doc, "a", "This Agreement is governed by the laws of British Columbia and the laws of Canada that apply there.")
    sub(doc, "b", "This Agreement and the SOW together are the whole agreement between the Parties on confidentiality. If they conflict on confidentiality, this Agreement governs.")
    sub(doc, "c", "Changes must be in writing and signed by both Parties.")
    sub(doc, "d", "This Agreement may be signed in counterparts and electronically.")
    sub(doc, "e", "This Agreement does not create a partnership, employment or agency relationship between JIRAH and TSCA or any Covered Person.")

    body(doc, "Signed by the Parties as of the date first written above.", justify=False)
    sig_block(doc,
              JIRAH, "Joshua Marshall", "Principal and Founder. I have authority to bind the company.",
              TSCA, "Callum Barkowsky", "TSCA Executive. I have authority to bind the association.")
    body(doc, "", justify=False)
    make_table(
        doc,
        ["Acknowledged by the Faculty Advisor"],
        [["\n____________________________________\nIan Angell, Faculty Advisor, Trinity Student Consulting Association, "
          "Trinity Western University          Date: ____________________"]],
        col_widths_in=[6.7],
    )

    # ------------------------------------------------------------------ Schedule A
    doc.add_page_break()
    title(doc, "SCHEDULE A")
    subtitle(doc, "Individual Confidentiality Acknowledgement")
    body(doc,
         f"I am working on, coordinating or reviewing consulting work for JIRAH Growth Partners under the "
         f"Statement of Work between JIRAH Growth Consulting Ltd. and the Trinity Student Consulting "
         f"Association dated {SOW_DATE}. I have read the Non-Disclosure Agreement between JIRAH and TSCA "
         f"(the \"NDA\"). I agree to be bound by it personally, and I confirm the following in plain terms:")
    bullet(doc, "**I will use what I learn only for this project.** Everything JIRAH, Genesis Building Controls or StixAnalytix gives me, and everything I make from it, is confidential.")
    bullet(doc, "**I will not share it.** Not with friends, classmates outside the project, family, employers, or on social media. Not during the project and not after it ends.")
    bullet(doc, "**It stays in the shared workspace.** I will not copy material to my personal email, personal cloud, a USB drive or my own device outside the workspace JIRAH sets up.")
    bullet(doc, "**I will use only approved AI tools,** with training and data sharing turned off, and I will never paste confidential material into a personal or consumer AI account.")
    bullet(doc, "**I will not contact a client's customers, suppliers or staff** about this work except through JIRAH, or where JIRAH has arranged it in writing for my task.")
    bullet(doc, "**The work belongs to the client.** I may describe the project in general terms in a resume only with JIRAH's written approval, without naming the client or any figure.")
    bullet(doc, "**I will return or delete everything** when the project ends or when JIRAH asks, and confirm that I have.")
    bullet(doc, "**I will tell JIRAH within two business days** if confidential material is lost, misused or disclosed, even by accident.")
    body(doc,
         "I understand these obligations continue for five years after the project ends, and indefinitely "
         "for information about identifiable people. I understand that JIRAH and its clients may take legal "
         "action if I break this agreement.")
    body(doc, "", justify=False)
    make_table(
        doc,
        ["Field", "Entry"],
        [
            ["Full name", ""],
            ["Role (student / executive / project coordinator / faculty advisor)", ""],
            ["Project(s) assigned", ""],
            ["TWU email", ""],
            ["Signature", "\n\n"],
            ["Date", ""],
        ],
        col_widths_in=[2.6, 4.1],
    )
    body(doc, "Return the signed acknowledgement to JIRAH before receiving any project material. One form per person.",
         justify=False)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_PATH))
    print(f"Saved: {OUT_PATH}")
    try:
        os.startfile(str(OUT_PATH))
    except Exception:
        pass


if __name__ == "__main__":
    build()
