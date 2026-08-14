"""
Build the Hatch Interior Design profit-sharing side letter template.

Plain docx, no branding. Hatch will add letterhead on their end.
Generic template (no recipient names) with three stacked clause options
at decision points and inline internal notes for Shanna and Rachel.

Output:
  [Hatch]/07 - Deliverables/Drafts/Hatch Profit-Sharing Side Letter - Template (Draft).docx
"""

from pathlib import Path
import sys

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))
from _paths import assert_no_legacy_segment

ONEDRIVE = Path(r"C:\Users\joshu\OneDrive - jirahgrowth.consulting")
OUT_DIR = (
    ONEDRIVE
    / "JIRAH Growth Partners - Shared"
    / "01 - Clients"
    / "Active"
    / "Hatch Interior Design"
    / "07 - Deliverables"
    / "Drafts"
)
OUT_PATH = OUT_DIR / "Hatch Profit-Sharing Side Letter - Template (Draft).docx"
assert_no_legacy_segment(OUT_PATH)

BODY_FONT = "Calibri"
BODY_SIZE = Pt(11)
HEADING_SIZE = Pt(12)
NOTE_BG = "FFF2CC"   # light yellow for internal-note shading


def shade_paragraph(paragraph, hex_color):
    pPr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    pPr.append(shd)


def add_para(doc, text="", *, bold=False, italic=False, size=BODY_SIZE,
             align=None, space_after=Pt(6), space_before=Pt(0),
             color=None, indent=None, keep_with_next=False):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = space_after
    p.paragraph_format.space_before = space_before
    if indent is not None:
        p.paragraph_format.left_indent = indent
    if keep_with_next:
        p.paragraph_format.keep_with_next = True
    if text:
        r = p.add_run(text)
        r.font.name = BODY_FONT
        r.font.size = size
        r.bold = bold
        r.italic = italic
        if color is not None:
            r.font.color.rgb = color
    return p


def add_heading(doc, text):
    p = add_para(doc, text, bold=True, size=HEADING_SIZE,
                 space_before=Pt(14), space_after=Pt(4),
                 keep_with_next=True)
    return p


def add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(text)
    r.font.name = BODY_FONT
    r.font.size = BODY_SIZE
    return p


def add_internal_note(doc, text):
    """Yellow-shaded internal note block for Shanna and Rachel."""
    p = add_para(doc, text, italic=True, size=Pt(10),
                 space_before=Pt(6), space_after=Pt(6),
                 color=RGBColor(0x70, 0x50, 0x00))
    shade_paragraph(p, NOTE_BG)
    return p


def add_option_block(doc, label, body):
    """Italic option label + body, indented, visually grouped."""
    p_label = add_para(doc, label, italic=True, bold=True,
                       space_before=Pt(8), space_after=Pt(2),
                       indent=Inches(0.25), keep_with_next=True)
    p_body = add_para(doc, body, italic=False,
                      space_after=Pt(4), indent=Inches(0.25))
    return p_label, p_body


def add_signature_line(doc, caption):
    p = add_para(doc, "____________________________________________",
                 space_before=Pt(18), space_after=Pt(2))
    add_para(doc, caption, size=Pt(10), space_after=Pt(2))


def build():
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    doc = Document()

    # Set default font
    style = doc.styles["Normal"]
    style.font.name = BODY_FONT
    style.font.size = BODY_SIZE

    # Standard 1" margins
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # ---- Top internal usage note ----
    add_internal_note(doc,
        "INTERNAL NOTE FOR SHANNA AND RACHEL (DELETE BEFORE SENDING): "
        "Use this template for any senior staff member entering the profit-sharing "
        "program. Insert the recipient's first name where [Name] appears, and the "
        "letter date at the top. At each marked decision point below, keep one "
        "option and delete the others. Then delete every yellow internal note "
        "(including this one) before printing on Hatch letterhead."
    )

    # ---- Date + subject ----
    add_para(doc, "[Date]", space_before=Pt(12), space_after=Pt(12))
    add_para(doc, "Re: Profit-Sharing Arrangement", bold=True, space_after=Pt(12))

    # ---- Greeting + intro ----
    add_para(doc, "Dear [Name],", space_after=Pt(10))

    add_para(doc,
        "This letter sets out the terms of a profit-sharing arrangement we are "
        "extending to you as a senior member of the Hatch Interior Design team. "
        "It is a side letter to your existing employment agreement and does not "
        "amend, replace, or vary any other term of your employment, except as "
        "expressly stated here."
    )

    add_para(doc,
        "We are introducing this arrangement because we want you to understand "
        "more directly how the financial health of Hatch translates into what is, "
        "or is not, available to share with the team. Over time, this experience "
        "is also intended to help build a foundation for broader conversations "
        "about ownership and the responsibilities that come with it."
    )

    # ---- How the arrangement works ----
    add_heading(doc, "How the arrangement works")

    add_para(doc,
        "Hatch operates on a financial model under which we allocate a portion of "
        "incoming revenue into a dedicated profit account on a regular cycle. "
        "That account, however, is not a guaranteed pool. The cost of running the "
        "business (payroll, vendor obligations, operating expenses, debt) comes "
        "first. Where the business needs cash to meet those obligations, the "
        "profit account is drawn down to cover them. What remains in the account, "
        "if anything, is what may be available for distribution."
    )

    add_para(doc,
        "As owners, Shanna and Rachel themselves do not always take a distribution "
        "from this account in a given quarter. When the business needs the cash to "
        "operate, ownership steps back. This arrangement places you in the same "
        "relationship to that account: distributions reflect how the business "
        "actually performs in a given quarter, and are not a fixed expectation or "
        "predictable amount."
    )

    add_para(doc,
        "Some quarters may produce a distribution, others may produce a smaller "
        "one, and others may produce none at all. This variability is built into "
        "how the program works. The business must be funded first."
    )

    # ---- The amount of any distribution ----
    add_heading(doc, "The amount of any distribution")

    add_internal_note(doc,
        "INTERNAL NOTE (DELETE BEFORE SENDING): Three options below. Keep one and "
        "delete the other two. Option 1 is the most discretionary and the safest "
        "legally (no anchor, no formula). Option 2 sits in the middle: it anchors "
        "to a percentage but reserves to Hatch the right to determine what figure "
        "that percentage is applied to. Option 3 is the most ownership-flavoured "
        "but still preserves discretion through how the declared amount is defined."
    )

    add_option_block(doc, "Option 1. Discretionary amount.",
        "From time to time, the Company may declare, in its sole and absolute "
        "discretion, an amount from the profit account as available for "
        "distribution to participants in this program. The amount declared, the "
        "participants entitled to share in it, and the share allocated to each "
        "participant are all determined by the Company."
    )

    add_option_block(doc, "Option 2. Percentage of distributable profit, as determined by the Company.",
        "The Company may, in its sole and absolute discretion, declare on a "
        "quarterly basis an amount available for distribution from the profit "
        "account (the \"distributable profit\"). Where distributable profit is "
        "declared, you will receive a share of that amount as determined by the "
        "Company. The Company alone determines what constitutes distributable "
        "profit and the amount of it for any quarter, and may set that amount at "
        "zero."
    )

    add_option_block(doc, "Option 3. Stated share of declared profit.",
        "On a quarterly basis, the Company may declare an amount from the profit "
        "account as distributable to participants in this program. Where an "
        "amount is declared, your share will be calculated as a percentage of "
        "that amount, and the Company will communicate the percentage to you at "
        "the time of declaration. The Company determines whether to declare an "
        "amount in any given quarter, the size of that amount, and the percentage "
        "assigned to each participant. Any of these may be set at zero."
    )

    # ---- Cadence ----
    add_heading(doc, "Cadence")
    add_para(doc,
        "Distributions, if declared, will be considered on a quarterly basis. "
        "The Company is under no obligation to declare a distribution in any "
        "quarter."
    )

    # ---- Payment ----
    add_heading(doc, "Payment")

    add_internal_note(doc,
        "INTERNAL NOTE (DELETE BEFORE SENDING): Two options below. Option A is "
        "simpler and lower-risk: paid like any other employment income with source "
        "deductions taken at payroll. Option B treats the payment as separately "
        "reportable income, which offers a different characterization but "
        "transfers the tax remittance obligation to the recipient and can produce "
        "surprises at year-end. Recommendation: Option A unless there is a "
        "specific reason to choose B. Keep one and delete the other."
    )

    add_option_block(doc, "Option A. Through payroll.",
        "Any distribution under this arrangement will be paid through the "
        "Company's regular payroll, subject to standard source deductions "
        "(income tax, CPP, EI), and will appear on your T4 as employment income."
    )

    add_option_block(doc, "Option B. As separate income.",
        "Any distribution under this arrangement will be paid separately from "
        "regular payroll and reported to you on a T4A. You will be responsible "
        "for the corresponding tax remittance on the amount received."
    )

    # ---- Eligibility ----
    add_heading(doc, "Eligibility")
    add_para(doc,
        "To receive a distribution in any given quarter, you must, on the date "
        "the Company declares the distribution:"
    )
    add_bullet(doc, "be actively employed by the Company;")
    add_bullet(doc,
        "be in good standing, meaning you are meeting the documented "
        "responsibilities of your role and are not subject to a formal "
        "performance review process; and"
    )
    add_bullet(doc,
        "not have given notice of resignation, and not be under notice of "
        "termination."
    )
    add_para(doc,
        "If any of these conditions is not met on the date a distribution is "
        "declared, you will not receive a distribution for that quarter.",
        space_before=Pt(6)
    )

    # ---- If employment ends ----
    add_heading(doc, "If employment ends")
    add_para(doc,
        "If your employment with the Company ends for any reason before a "
        "distribution is declared, no distribution will be paid to you in "
        "respect of the quarter in which your employment ends, or any quarter "
        "thereafter, except as expressly required by the British Columbia "
        "Employment Standards Act. Nothing in this letter is intended to "
        "expand, limit, or vary any entitlement you may have on termination "
        "under your employment agreement or applicable law."
    )

    # ---- Confidentiality ----
    add_heading(doc, "Confidentiality")
    add_para(doc,
        "The existence of this arrangement, its terms, and the amount of any "
        "distribution made to you are confidential. You agree not to disclose "
        "any of these to any other employee of the Company, to any prospective "
        "employer, or to any third party, except to your immediate family, your "
        "professional advisors, or as required by law."
    )

    # ---- Discretionary clause (the critical protective one) ----
    add_heading(doc, "This is a discretionary arrangement")
    add_para(doc,
        "This arrangement is gratuitous and discretionary. Nothing in this "
        "letter creates an entitlement to any distribution, in any quarter, in "
        "any amount. The Company may, at any time and in its sole and absolute "
        "discretion, amend, suspend, or terminate this arrangement, in whole or "
        "in part, by written notice to you. Any distribution made under this "
        "arrangement does not create an expectation of, or entitlement to, any "
        "future distribution."
    )

    # ---- Looking forward (removable) ----
    add_internal_note(doc,
        "INTERNAL NOTE (DELETE BEFORE SENDING): The section below signals the "
        "ownership-track framing. Keep it if you want that signal in writing; "
        "delete the entire \"Looking forward\" section if on reflection you would "
        "rather keep that conversation verbal only. The rest of the letter stands "
        "either way."
    )

    add_heading(doc, "Looking forward")
    add_para(doc,
        "We see this arrangement as one part of a broader process of helping "
        "senior team members experience what ownership of a business actually "
        "looks like, including the variability in financial outcomes and the "
        "responsibility involved in financial decision-making. We will continue "
        "to have regular conversations with you about how the business is "
        "performing and how that performance affects what is available to share."
    )
    add_para(doc,
        "In time, those conversations may extend to broader questions of "
        "participation in the Company, including the possibility of shareholder "
        "consideration. Nothing in this letter constitutes a commitment to any "
        "such future arrangement, which would, if offered, be addressed in a "
        "separate written agreement."
    )

    # ---- Acknowledgement ----
    add_heading(doc, "Acknowledgement")
    add_para(doc,
        "Please sign below to acknowledge that you have read, understood, and "
        "accepted the terms of this arrangement."
    )

    add_para(doc, "Sincerely,", space_before=Pt(12))
    add_signature_line(doc, "On behalf of Hatch Interior Design")

    add_para(doc, "Acknowledged and agreed:", space_before=Pt(18))
    add_signature_line(doc, "[Name]                                Date")

    doc.save(OUT_PATH)
    print(f"Wrote: {OUT_PATH}")


if __name__ == "__main__":
    build()
