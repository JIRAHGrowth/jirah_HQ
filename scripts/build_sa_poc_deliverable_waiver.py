"""
Build the JIRAH -> Smith + Andersen POC Deliverable Acceptance and Liability Waiver.

This mirrors the Ron Bierman -> JIRAH waiver (drafted by Ron), rewritten so that
JIRAH is the Consultant conveying the POC to Smith + Andersen as the Client.

Key edits vs the Ron template:
  - Parties swapped: Consultant = JIRAH Growth Consulting Ltd., Client = Smith + Andersen
  - Background reflects the pilot handover (project discontinuation on S+A's side)
  - Section 2 adds a methodology / know-how / reusable-components carve-out and
    a sub-consultant flow-through statement (Ron's contributions assigned to JIRAH)
  - Section 5 fifth bullet rewritten (S+A is no longer the "third party" — it is
    now the Client; the third-party reference now names S+A's sub-consultants,
    engineering clients, and successor entities)
  - Signature block: Joshua Marshall, Principal & Founder pre-filled on JIRAH side

Output:
  [Falcon Engineering]/03 - Admin/Contract & DocuSign/JIRAH POC Deliverable Waiver - S+A (Draft).docx
"""

from pathlib import Path
import sys

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))
from _paths import assert_no_legacy_segment

ONEDRIVE = Path(r"C:\Users\joshu\OneDrive - jirahgrowth.consulting")
OUT_DIR = (
    ONEDRIVE
    / "JIRAH Growth Partners - Shared"
    / "01 - Clients"
    / "Active"
    / "Falcon Engineering"
    / "03 - Admin"
    / "Contract & DocuSign"
)
OUT_PATH = OUT_DIR / "JIRAH POC Deliverable Waiver - S+A (Draft).docx"
assert_no_legacy_segment(OUT_PATH)

BODY_FONT = "Calibri"
BODY_SIZE = Pt(11)
H1_SIZE = Pt(20)
H2_SIZE = Pt(13)


def add_para(doc, text="", *, bold=False, italic=False, size=BODY_SIZE,
             align=None, space_after=Pt(6), space_before=Pt(0),
             keep_with_next=False, all_caps=False):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = space_after
    p.paragraph_format.space_before = space_before
    if keep_with_next:
        p.paragraph_format.keep_with_next = True
    if text:
        r = p.add_run(text.upper() if all_caps else text)
        r.font.name = BODY_FONT
        r.font.size = size
        r.bold = bold
        r.italic = italic
    return p


def add_h1(doc, text):
    return add_para(doc, text, bold=True, size=H1_SIZE,
                    space_before=Pt(0), space_after=Pt(12),
                    keep_with_next=True)


def add_h2(doc, text):
    return add_para(doc, text, bold=True, size=H2_SIZE,
                    space_before=Pt(14), space_after=Pt(6),
                    keep_with_next=True)


def add_bullet(doc, text, *, bold_lead=None):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    if bold_lead:
        r1 = p.add_run(bold_lead)
        r1.font.name = BODY_FONT
        r1.font.size = BODY_SIZE
        r1.bold = True
        r2 = p.add_run(text)
        r2.font.name = BODY_FONT
        r2.font.size = BODY_SIZE
    else:
        r = p.add_run(text)
        r.font.name = BODY_FONT
        r.font.size = BODY_SIZE
    return p


def add_signature_block(doc, label, lines):
    add_para(doc, label, bold=True, space_before=Pt(18), space_after=Pt(6),
             keep_with_next=True)
    for line in lines:
        add_para(doc, line, space_after=Pt(6))


def build():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    doc = Document()

    style = doc.styles["Normal"]
    style.font.name = BODY_FONT
    style.font.size = BODY_SIZE

    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # ---- Title ----
    add_h1(doc, "POC Deliverable Acceptance and Liability Waiver")

    # ---- Preamble ----
    add_para(doc,
        "This POC Deliverable Acceptance and Liability Waiver (the \"Waiver\") is "
        "entered into as of July 8th, 2026 by and between:",
        space_after=Pt(12)
    )

    # ---- Consultant ----
    add_para(doc, "Consultant:", bold=True, space_after=Pt(2))
    add_para(doc, "JIRAH Growth Consulting Ltd.", space_after=Pt(2))
    add_para(doc, "3610 Weston Rd, Kelowna, BC V1X 6K2", space_after=Pt(12))

    # ---- Client ----
    add_para(doc, "Client:", bold=True, space_after=Pt(2))
    add_para(doc, "Smith + Andersen", space_after=Pt(2))
    add_para(doc, "Suite 202, 2903 Pandosy Street, Kelowna, BC V1Y 1W1",
             space_after=Pt(12))

    add_para(doc, "(Collectively referred to as the \"Parties\").",
             space_after=Pt(12))

    # ---- 1. Background ----
    add_h2(doc, "1. Background")
    add_para(doc,
        "The Consultant has provided consulting and software development "
        "services to the Client in connection with the development of an "
        "automated shop drawing ingestor Proof of Concept (the \"POC\" or "
        "\"Deliverable\"). The Client is now taking delivery of the source "
        "code and associated assets developed to date under this engagement."
    )

    # ---- 2. IP ----
    add_h2(doc, "2. Intellectual Property and Ownership")
    add_para(doc,
        "In accordance with the overarching consulting agreement between the "
        "Parties (or in the absence thereof, upon full payment for the "
        "consulting services rendered), the Consultant hereby assigns, "
        "transfers, and conveys to the Client all right, title, and interest "
        "(including intellectual property rights) in and to the custom code "
        "written specifically for the POC. This assignment includes "
        "contributions made by any sub-consultants engaged by the Consultant "
        "in the development of the POC, whose rights in such contributions "
        "have been assigned to the Consultant under separate agreement."
    )
    add_para(doc,
        "Reservation of background IP. The Consultant retains all right, "
        "title, and interest in its pre-existing methodologies, know-how, "
        "tools, general skills, and any reusable components, frameworks, or "
        "generalized approaches that are not specific to the Client's use "
        "case, whether developed before, during, or after this engagement. "
        "Nothing in this Waiver restricts the Consultant's ability to use "
        "such retained materials in future engagements.",
        italic=False
    )
    add_para(doc,
        "Note: This assignment does not apply to any underlying third-party "
        "open-source libraries or frameworks used within the POC, which "
        "remain subject to their respective open-source licenses.",
        italic=True
    )

    # ---- 3. Nature of the Deliverable ----
    add_h2(doc, "3. Nature of the Deliverable (Proof of Concept)")
    add_para(doc,
        "The Client acknowledges and agrees that the Deliverable is a Proof "
        "of Concept. It is an experimental prototype designed solely to "
        "demonstrate technical feasibility. The Client expressly acknowledges "
        "that the POC:"
    )
    add_bullet(doc, " a finished, production-ready product.", bold_lead="Is NOT")
    add_bullet(doc, " undergone comprehensive security, scalability, or quality assurance testing.",
               bold_lead="Has NOT")
    add_bullet(doc,
        "Contains hardcoded limitations, technical debt, and architectural "
        "shortcuts (as outlined in the accompanying Tech Debt Report)."
    )

    # ---- 4. Disclaimer of Warranties ----
    add_h2(doc, "4. Disclaimer of Warranties")
    add_para(doc,
        "THE DELIVERABLE IS PROVIDED \"AS-IS\" AND WITH ALL FAULTS.",
        bold=True
    )
    add_para(doc,
        "The Consultant expressly disclaims all warranties of any kind, "
        "whether express, implied, or statutory, including but not limited to "
        "the implied warranties of merchantability, fitness for a particular "
        "purpose, and non-infringement."
    )
    add_para(doc,
        "The Consultant makes no guarantees regarding the performance, "
        "reliability, security, accuracy, or stability of the POC. The "
        "Consultant does not warrant that any output generated by the "
        "artificial intelligence models integrated into the POC will be "
        "accurate, reliable, or complete. The Client is solely responsible "
        "for verifying the accuracy of any engineering or structural outputs "
        "produced or informed by the POC, and for ensuring that any such "
        "outputs are independently reviewed by a qualified professional "
        "before being relied upon."
    )

    # ---- 5. Waiver and Limitation of Liability ----
    add_h2(doc, "5. Waiver and Limitation of Liability")
    add_para(doc,
        "TO THE MAXIMUM EXTENT PERMITTED BY APPLICABLE LAW, THE CLIENT AGREES "
        "THAT THE CONSULTANT SHALL NOT BE LIABLE FOR ANY DIRECT, INDIRECT, "
        "INCIDENTAL, SPECIAL, CONSEQUENTIAL, OR PUNITIVE DAMAGES ARISING OUT "
        "OF THE CLIENT'S USE, DEPLOYMENT, OR MODIFICATION OF THE POC.",
        bold=True
    )
    add_para(doc, "This includes, without limitation, damages for:")
    add_bullet(doc, "Loss of profits, revenue, or business opportunities.")
    add_bullet(doc, "Business interruption.")
    add_bullet(doc, "Loss of data, privacy, or confidentiality.")
    add_bullet(doc,
        "Any damages resulting from deploying the POC into a live or "
        "commercial production environment."
    )
    add_bullet(doc,
        "Any damages resulting from the transfer, sublicensing, or provision "
        "of the POC (or any derivative work based on it) to any third party, "
        "including without limitation the Client's sub-consultants, "
        "engineering clients, or successor entities."
    )
    add_para(doc,
        "The Client assumes all risk and liability associated with executing "
        "the code, modifying the code, deploying the code, or transferring "
        "the code to any third party. If the Client transfers the Deliverable "
        "to any third party, the Client assumes full responsibility for "
        "ensuring the third party is aware of these limitations and agrees "
        "to hold the Consultant harmless."
    )

    # ---- 6. Future Work ----
    add_h2(doc, "6. Future Work")
    add_para(doc,
        "Acceptance of this Deliverable concludes the Consultant's "
        "obligations regarding the development of this POC. Any future "
        "work—including but not limited to refactoring the POC for "
        "production use, fixing bugs, migrating AI models, or providing "
        "ongoing maintenance—shall require a separate, mutually "
        "agreed-upon Statement of Work (SOW) or consulting agreement."
    )

    # ---- Witness clause + signatures ----
    add_para(doc,
        "IN WITNESS WHEREOF, the Parties acknowledge that they have read and "
        "understood this Waiver and agree to its terms.",
        bold=True, space_before=Pt(14), space_after=Pt(12)
    )

    add_signature_block(doc, "CONSULTANT:", [
        "Signature: ___________________________",
        "Name: Joshua Marshall",
        "Title: Principal & Founder, JIRAH Growth Consulting Ltd.",
        "Date: _______________________________",
    ])

    add_signature_block(doc, "CLIENT:", [
        "Signature: ___________________________",
        "Name: ______________________________",
        "Title: _______________________________",
        "For and on behalf of Smith + Andersen",
        "Date: _______________________________",
    ])

    doc.save(OUT_PATH)
    print(f"Wrote: {OUT_PATH}")


if __name__ == "__main__":
    build()
