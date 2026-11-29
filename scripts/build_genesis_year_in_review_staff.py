"""
Build the plain-language 2026 year-in-review for all Genesis staff.

Trent's ask (17 November 2026): a one-pager, double sided, that tells the
whole team what changed in 2026 and what is coming, written for people who
are professionals but not keen on business language, acronyms or
consultant terms. Trent rewrites it in his own voice before it goes out, so
this is a draft in his first person, not a JIRAH document.

Two outputs from one content list:
  - .docx in the Genesis canonical Word format (Trent edits this one)
  - .pdf rendered from an HTML twin with the same page geometry and type
    size, so the two-page limit is verified before the file ships. The twin
    renders at a slightly larger type size than the Word file, so if the
    twin fits on two pages the Word file does too.

Deliberately left out of v1 (add when Trent is ready to announce):
  - James's move to Calgary (package not yet agreed on 17 November)
  - any dollar figures for the year
  - the new Surrey office address (unconfirmed)

Plain-language rules used here: no SOP, KPI, RM, JD, P&L, RACI, LTIP, OS,
TSCA, BMS; titles spelled out; one idea per sentence; "you" and "we".
"""

import os
import subprocess
import sys
from html import escape
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from docx.shared import Pt

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore
from jirah_docx import (  # type: ignore
    EN, MUTED, FONT,
    new_genesis_doc, genesis_footer, title, subtitle, section, body, bullet,
    force_field_update,
)

DRAFTS = ACTIVE_CLIENTS / "Genesis Systems" / "07 - Deliverables" / "Drafts"
OUT_DOCX = DRAFTS / "Genesis-2026-Year-in-Review-Staff-v1.docx"
OUT_PDF = OUT_DOCX.with_suffix(".pdf")
OUT_HTML = OUT_DOCX.with_suffix(".html")
for p in (OUT_DOCX, OUT_PDF, OUT_HTML):
    assert_no_legacy_segment(p)

CHROME = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")

D = " " + EN + " "

# ---------------------------------------------------------------- content
# Each block: ("h", heading) | ("p", paragraph) | ("b", [bullets]) | ("sig", text)

TITLE = "2026 AT GENESIS"
SUBTITLE = "What changed this year, what is coming, and how you will hear about it  |  From Trent  |  Draft for Trent's edit"

BLOCKS = [
    ("p",
     "A lot changed at Genesis this year. Some of it you saw. Some of it happened in "
     "the office and you only felt the ripples. I want to put the whole picture in one "
     "place, say thank you, and make a promise about how we communicate from here on."),

    ("h", "What we built in 2026"),

    ("p", "**Two regions, two leaders.** In June, Derrick became Regional Manager for "
          "Metro Vancouver. In July, Lance became Regional Manager for the Okanagan. "
          "They now make the day-to-day calls for their region: crews, schedules, "
          "purchasing, and how a project gets delivered. You do not have to wait on me "
          "for an answer any more. I am still here, but I am no longer the bottleneck."),

    ("p", "**Every seat has a written job description.** Sixteen roles, from apprentice "
          "to Regional Manager, are now written down and sitting in Rascal. Each one "
          "says what the job is, who you work with, what good looks like, and where the "
          "job can lead next. A journeyperson can read what a lead foreperson does and "
          "what a project manager does, and decide whether that path is for them. Pay "
          "is not in those documents because pay is individual, and that conversation "
          "stays between you and your leader."),

    ("p", "**One person leading service and warranty.** In August, Nathan took on "
          "service and warranty for the company. Service calls, warranty work and "
          "service agreements now have one person responsible for them instead of "
          "landing on whoever picked up the phone."),

    ("p", "**Written guides for how we do things.** Nineteen so far: bidding a job, "
          "starting a project, closing it out and billing it, field checklists, service "
          "calls, purchasing, and working on energized equipment. They are being tested "
          "right now, and some of you will be asked what works and what does not. The "
          "point is simple. The same answer no matter who you ask, and fewer of the "
          "mistakes that cost us money and weekends."),

    ("p", "**Your money and your time off.** The group RRSP started in July. The "
          "referral bonus is now $2,500 for anyone you bring in who stays. The vacation "
          "policy is in writing and took effect November 15: book early, and booked "
          "time is honoured."),

    ("p", "**The leadership team spent two days together in October.** First time we "
          "have ever done that. We agreed who owns what, where the handoffs are, and "
          "what each of us committed to finish by the end of the year. If you have "
          "noticed your leader making more decisions and asking me fewer questions, "
          "that is why."),

    ("p", "**New software, built for how we actually work.** For most of this year a "
          "small team has been building estimating and project-tracking software for "
          "Genesis. Trevor and Lance sat in on the design, so it follows how a bid "
          "really gets priced and how a job really moves from award to close-out. It "
          "replaces the link between Sitemax and QuickBooks that never worked properly "
          "and caused double entry and late billing. It runs on our own server. The "
          "first pieces go live early in the new year, in stages, and you will get a "
          "heads-up before anything changes for you."),

    ("p", "**Microsoft and Outlook.** The move to Microsoft was part of the same "
          "clean-up: one place for email, calendars and files. Some of you found out "
          "after it had started rather than before. That is on me, and it is the main "
          "reason for the promise at the end of this note."),

    ("p", "**Help from students.** From October to April, a team of business students "
          "from Trinity Western University is working on the paperwork side of things: "
          "the safety manual, the written guides, and the numbers we should be watching "
          "every month. It means our own people stay on the tools and on the projects "
          "while that work gets done."),

    ("p", "**Calgary.** We did the homework this year. We decided how to set up (Genesis "
          "stays a BC company and registers to work in Alberta), looked hard at the "
          "market, and started building relationships there. The Honeywell market in "
          "Calgary is open to us, and we are getting ready to go. You will hear who and "
          "when directly from me, before it happens, not after."),

    ("p", "**Safety.** I will be straight about this one: it is behind where I wanted "
          "it. Over the next few months we are pulling safety into one proper program, "
          "with a manual, the forms, training records, and a named person responsible "
          "for it. Monthly safety meetings for the crews and the office are part of "
          "that."),

    ("h", "What is coming in 2027"),

    ("b", [
        "**An annual conversation in October, led by you.** You will get seven "
        "questions ahead of time: what went well, what did not, what you want to "
        "change, what we are not using you for, what you want to learn, where you "
        "want to be in one, three and five years, and what you need from Genesis. "
        "Your direct leader runs it, not just me. At 35 people I cannot do every one "
        "of them well, and you deserve a proper one. What you agree on gets written "
        "down, signed by both of you, and picked up again the next year.",
        "**Calgary opens.** Details to come, from me.",
        "**The new software goes live**, one piece at a time, with notice.",
        "**A safety program with an owner**, and monthly safety meetings.",
        "**Five-year recognition that is actually personal.** You will still get the "
        "basket. The rest will be a conversation with me about something you will "
        "use, rather than a gift card picked for you. The same idea will carry to "
        "ten, fifteen and twenty years.",
        "**Numbers every month** for the leadership team, so decisions get made on "
        "facts instead of gut feel.",
    ]),

    ("h", "How you will hear about things from now on"),

    ("p", "When something is in the works, you will hear about it early: \u201cwe are "
          "working on this, details to follow.\u201d When it is final, you will get the "
          "full announcement with everything you need to know. If you are hearing "
          "things second-hand, tell your Regional Manager or tell me, and we will fix "
          "it."),

    ("p", "Thank you for the work you put in this year. The structure we built in 2026 "
          "only matters because of the people inside it. I am looking forward to 2027."),

    ("sig", "Trent"),
]


# ---------------------------------------------------------------- docx

def build_docx():
    doc = new_genesis_doc(footer=False)
    genesis_footer(doc.sections[0])
    normal = doc.styles["Normal"]
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.line_spacing = 1.0

    title(doc, TITLE)
    subtitle(doc, SUBTITLE)
    for kind, val in BLOCKS:
        if kind == "h":
            section(doc, val)
            doc.paragraphs[-1].paragraph_format.keep_with_next = True
        elif kind == "p":
            body(doc, val, justify=False)
        elif kind == "b":
            for it in val:
                bullet(doc, it)
        elif kind == "sig":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            r = p.add_run(val)
            r.font.name = FONT
            r.font.size = Pt(10.5)
            r.bold = True
    force_field_update(doc)
    OUT_DOCX.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUT_DOCX)
    print("Wrote:", OUT_DOCX)


# ---------------------------------------------------------------- html twin -> pdf

def md_inline(s):
    s = escape(s, quote=False)
    parts = s.split("**")
    out = []
    for i, chunk in enumerate(parts):
        out.append(f"<strong>{chunk}</strong>" if i % 2 else chunk)
    return "".join(out)


def build_pdf():
    # Same letter geometry as new_genesis_doc + genesis_footer: margins
    # T1.1 / L0.9 / R0.9, footer distance 1.0 so the usable bottom is ~1.35.
    # Type is set at 11pt against Word's 10.5pt on purpose (see module doc).
    html_blocks = []
    for kind, val in BLOCKS:
        if kind == "h":
            html_blocks.append(f"<h2>{escape(val)}</h2>")
        elif kind == "p":
            html_blocks.append(f"<p>{md_inline(val)}</p>")
        elif kind == "b":
            html_blocks.append("<ul>" + "".join(f"<li>{md_inline(x)}</li>" for x in val) + "</ul>")
        elif kind == "sig":
            html_blocks.append(f"<p class='sig'>{escape(val)}</p>")
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">
<title>{escape(TITLE.title())}</title>
<style>
  @page {{ size: Letter; margin: 1.1in 0.9in 1.35in 0.9in; }}
  body {{ font-family: Calibri, Carlito, 'Segoe UI', sans-serif; font-size: 11pt; line-height: 1.2; color: #000; margin: 0; }}
  h1 {{ font-size: 18pt; text-align: center; margin: 0 0 4pt 0; }}
  .sub {{ font-size: 11pt; font-style: italic; color: #595959; text-align: center; margin: 0 0 10pt 0; }}
  h2 {{ font-size: 12pt; text-transform: uppercase; margin: 14pt 0 4pt 0; page-break-after: avoid; }}
  p {{ margin: 0 0 4pt 0; }}
  ul {{ margin: 0 0 4pt 0; padding-left: 22pt; }}
  li {{ margin: 0 0 3pt 0; }}
  .sig {{ font-weight: bold; margin-top: 6pt; }}
</style></head><body>
<h1>{escape(TITLE)}</h1><p class="sub">{escape(SUBTITLE)}</p>
{''.join(html_blocks)}
</body></html>"""
    OUT_HTML.write_text(html, encoding="utf-8")
    if not CHROME.exists():
        print("Chrome not found; PDF not rendered.")
        return None
    subprocess.run(
        [str(CHROME), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
         f"--print-to-pdf={OUT_PDF}", OUT_HTML.as_uri()],
        capture_output=True, text=True, timeout=120,
    )
    from pypdf import PdfReader
    n = len(PdfReader(str(OUT_PDF)).pages)
    print(f"Wrote: {OUT_PDF}  ({n} page{'s' if n != 1 else ''})")
    OUT_HTML.unlink(missing_ok=True)
    return n


def main():
    build_docx()
    n = build_pdf()
    if n is not None and n != 2:
        print(f"WARNING: two-sided one-pager rendered at {n} pages; trim or expand.")
    if "--no-open" not in sys.argv:
        os.startfile(OUT_DOCX)
        if OUT_PDF.exists():
            os.startfile(OUT_PDF)


if __name__ == "__main__":
    main()
