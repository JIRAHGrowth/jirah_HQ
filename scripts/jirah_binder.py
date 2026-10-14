"""
Shared scaffold for JIRAH single-topic binder sheets.

These are print-first PDFs: one topic per document, portrait letter, punched on
the left and filed in a ring binder. The pagination is deliberate and is the
reason this module exists:

    page 1  title page (logo only, no content)
    page 2  content - lands on the LEFT when the binder is opened
    page 3  content - lands on the RIGHT, facing page 2

Printed double-sided, sheet 1 carries pages 1 and 2, sheet 2 carries page 3. So
after the reader flips past the title, pages 2 and 3 face each other across the
gutter. A wide chart that will not fit one page is split across that spread -
the "butterfly" - with the column headers repeated on both halves so each side
still reads on its own.

Portrait, not landscape: a landscape sheet punched on its short edge hangs out
past the binder boards. The spread is what buys the width instead.

Mode A throughout (JIRAH-branded): Playfair Display + DM Sans, navy and gold,
lifted from 2026-08-19-Genesis-Org-Architecture-CLIENT-v1.html so the binder and
the architecture document read as one set.

The logo is embedded as a base64 data URI. Fonts cannot be (headless Chrome
drops @font-face data URIs, which is why html_to_pdf_jirah.py stages them as
local files) but images are fine, and it keeps each sheet a single portable file.
"""

from __future__ import annotations

import base64
import re
from pathlib import Path

from _paths import JIRAH_ROOT  # type: ignore

LOGO_PATH = (
    JIRAH_ROOT
    / "03 - Marketing & Content"
    / "Brand Assets"
    / "1_Logo"
    / "JIRAH Logo.png"
)


def logo_data_uri() -> str:
    """Full JIRAH lockup as a data URI. Full lockup only - never a partial mark."""
    raw = LOGO_PATH.read_bytes()
    return "data:image/png;base64," + base64.b64encode(raw).decode("ascii")


def esc(text: str) -> str:
    """Escape HTML, then honour **bold** markers the way jirah_docx does."""
    out = (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )
    # <small> is the one tag callers may pass through - it sets the role
    # sub-label under a person's name in the Seat column.
    out = out.replace("&lt;small&gt;", "<small>").replace("&lt;/small&gt;", "</small>")
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)


# --------------------------------------------------------------------------
# stylesheet
# --------------------------------------------------------------------------

CSS = """
  :root{
    --gold:#C5A55A; --gold-deep:#A8873C;
    --navy:#111827; --ink:#1D2430; --muted:#5E6675;
    --rule:#DED8CA; --rule-soft:#EDE9DF; --zebra:#FCFBF8;
    --warn:#8A5A12; --warn-bg:#FBF3E3;
    --ok:#2F5D3A; --ok-bg:#EDF3EE;
    --blue:#2A4A73; --blue-bg:#EEF2F7;
  }

  @page{ size:letter portrait; margin:14mm 13mm }

  *{ box-sizing:border-box }
  html,body{ margin:0;padding:0 }
  body{
    background:#FFF;color:var(--ink);
    font-family:"DM Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
    font-size:9.6pt;line-height:1.42;-webkit-font-smoothing:antialiased;
  }

  /* Type scale. A sheet with six rows and one with twenty-five both have to
     fill a page, so the scale is set per page rather than once per file.
     s1 roomy - up to ~8 rows | s2 middle - 10 to 16 | s3 dense - 17 and up. */
  body,.s2{ --td:8.7pt;  --tdpad:7.5px; --seat:9.5pt;  --seatsm:7.3pt; --th:7.4pt;
            --lede:9.7pt;  --note:8.5pt; --notep:9.5px }
  .s1{      --td:8.9pt;  --tdpad:8.5px; --seat:9.9pt;  --seatsm:7.7pt; --th:7.8pt;
            --lede:10.1pt; --note:8.9pt; --notep:10px }
  .s3{      --td:7.6pt;  --tdpad:4.6px; --seat:8.2pt;  --seatsm:6.7pt; --th:6.9pt;
            --lede:8.9pt;  --note:7.7pt; --notep:7px }
  /* Between s2 and s3. The 25-row RACI grid is one line per cell, so it takes
     more room per row than a 17-row table whose cells wrap. */
  .s2b{     --td:8.3pt;  --tdpad:6.4px; --seat:9pt;    --seatsm:7.1pt; --th:7.2pt;
            --lede:9.4pt;  --note:8.2pt; --notep:8.5px }

  /* ---------------- title page ---------------- */
  .title-page{
    height:247mm;                       /* letter less the @page margins */
    display:flex;flex-direction:column;justify-content:center;align-items:center;
    text-align:center;page-break-after:always;
  }
  .title-page img.logo{ width:196px;height:auto;margin-bottom:30px }
  .title-page .rule{ width:54px;height:2.5px;background:var(--gold);margin-bottom:26px }
  .title-page h1{
    font-family:"Playfair Display",Georgia,serif;font-weight:600;
    font-size:27pt;line-height:1.1;margin:0 0 12px;color:var(--navy);
    letter-spacing:-.012em;max-width:150mm;
  }
  .title-page .deck{
    font-size:10.6pt;color:var(--muted);max-width:132mm;margin:0 0 34px;line-height:1.5;
  }
  .title-page .meta{
    font-size:7.6pt;letter-spacing:.2em;text-transform:uppercase;
    color:var(--gold-deep);font-weight:600;line-height:2;
  }
  .title-page .meta span{
    display:block;letter-spacing:.02em;text-transform:none;
    color:var(--muted);font-weight:400;font-size:8.6pt;
  }

  /* ---------------- content pages ---------------- */
  .page{ page-break-after:always }
  .page:last-child{ page-break-after:auto }

  .mast{
    display:flex;align-items:flex-end;justify-content:space-between;gap:14px;
    border-bottom:2px solid var(--navy);padding-bottom:5px;margin-bottom:11px;
  }
  .mast h2{
    font-family:"Playfair Display",Georgia,serif;font-weight:600;
    font-size:14pt;line-height:1.05;margin:0;color:var(--navy);
  }
  .mast .sub{ font-size:8pt;color:var(--muted);margin-top:2px }
  .mast .side{
    text-align:right;font-size:6.9pt;letter-spacing:.15em;text-transform:uppercase;
    color:var(--gold-deep);font-weight:700;white-space:nowrap;line-height:1.6;
  }
  .mast .side span{
    display:block;letter-spacing:.02em;text-transform:none;
    color:var(--muted);font-weight:400;font-size:7.6pt;
  }

  .lede{ font-size:var(--lede);color:var(--muted);margin:0 0 11px;line-height:1.45 }

  /* ---------------- tables ---------------- */
  table{ width:100%;border-collapse:collapse;margin:0 0 10px }
  thead th{
    background:var(--navy);color:#FFF;font-weight:700;
    font-size:var(--th);letter-spacing:.11em;text-transform:uppercase;
    text-align:left;padding:6px 7px;vertical-align:bottom;
  }
  tbody td{
    border-bottom:1px solid var(--rule-soft);padding:var(--tdpad) 7px;
    vertical-align:top;font-size:var(--td);line-height:1.34;
  }
  tbody tr:nth-child(even) td{ background:var(--zebra) }
  tbody tr:last-child td{ border-bottom:1px solid var(--rule) }
  tbody td strong{ color:var(--navy) }
  td.seat{ font-weight:700;color:var(--navy);font-size:var(--seat);line-height:1.2 }
  td.seat small{
    display:block;font-weight:400;color:var(--muted);font-size:var(--seatsm);
    margin-top:2px;letter-spacing:.04em;text-transform:uppercase;
  }
  td.c{ text-align:center;font-weight:700;font-size:calc(var(--td) + .6pt);color:var(--navy) }
  td.c.blank{ color:var(--rule) }
  td.time{ font-weight:700;color:var(--navy);white-space:nowrap;font-size:calc(var(--td) - .2pt) }
  td.lead{ color:var(--muted);font-size:calc(var(--td) - .4pt) }
  tr.rest td{ background:#F7F5F0 !important;color:var(--muted);font-style:italic }

  /* RACI letter columns share one narrow width */
  table.raci th.l,table.raci td.l{ width:5.6% }

  /* ---------------- notes ---------------- */
  .note{
    border-left:2.5px solid var(--gold);background:#FAF7EF;
    padding:var(--notep) 11px;margin:0 0 10px;font-size:var(--note);line-height:1.4;
  }
  .note.w{ background:var(--warn-bg);border-left-color:var(--warn) }
  .note.b{ background:var(--blue-bg);border-left-color:var(--blue) }
  .note.ok{ background:var(--ok-bg);border-left-color:var(--ok) }
  .note .nt{
    font-size:calc(var(--note) - .9pt);letter-spacing:.14em;text-transform:uppercase;
    font-weight:700;margin-bottom:4px;color:var(--gold-deep);
  }
  .note.w .nt{ color:var(--warn) }
  .note.b .nt{ color:var(--blue) }
  .note.ok .nt{ color:var(--ok) }
  .note p{ margin:0 0 6px }
  .note p:last-child{ margin-bottom:0 }
  .note strong{ color:var(--navy) }

  .notes2{ display:grid;grid-template-columns:1fr 1fr;gap:9px }
  .notes2 .note{ margin:0 }

  /* ---------------- spread cues ---------------- */
  .foot{
    display:flex;justify-content:space-between;align-items:baseline;
    font-size:6.6pt;color:var(--muted);
    border-top:1px solid var(--rule-soft);padding-top:4px;margin-top:9px;
  }
  .foot .spread{
    letter-spacing:.14em;text-transform:uppercase;font-weight:700;
    color:var(--gold-deep);
  }

  tr,.note{ page-break-inside:avoid;break-inside:avoid }
"""


HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,700;1,9..40,400&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>
"""


def title_page(heading: str, deck: str, meta_lines: list[str]) -> str:
    spans = "".join(f"<span>{esc(m)}</span>" for m in meta_lines[1:])
    return f"""
<div class="title-page">
  <img class="logo" src="{logo_data_uri()}" alt="JIRAH Growth Partners">
  <div class="rule"></div>
  <h1>{esc(heading)}</h1>
  <div class="deck">{esc(deck)}</div>
  <div class="meta">{esc(meta_lines[0])}{spans}</div>
</div>
"""


def masthead(heading: str, sub: str, side_top: str, side_lines: list[str]) -> str:
    spans = "".join(f"<span>{esc(s)}</span>" for s in side_lines)
    return f"""  <div class="mast">
    <div>
      <h2>{esc(heading)}</h2>
      <div class="sub">{esc(sub)}</div>
    </div>
    <div class="side">{esc(side_top)}{spans}</div>
  </div>
"""


def foot(left: str, spread: str = "") -> str:
    right = f'<div class="spread">{esc(spread)}</div>' if spread else "<div></div>"
    return f"""  <div class="foot">
    <div>{esc(left)}</div>
    {right}
  </div>
"""


def table(headers: list[str], rows: list[list[str]], *,
          classes: list[str] | None = None,
          widths: list[str] | None = None,
          table_class: str = "",
          row_classes: list[str] | None = None) -> str:
    """Render a table. `classes` applies a td class per column; `widths` a colgroup."""
    cls = f' class="{table_class}"' if table_class else ""
    parts = [f"  <table{cls}>"]

    if widths:
        parts.append("    <colgroup>")
        for w in widths:
            parts.append(f'      <col style="width:{w}">')
        parts.append("    </colgroup>")

    parts.append("    <thead><tr>")
    for i, h in enumerate(headers):
        hc = ""
        if classes and i < len(classes) and "c" in classes[i].split():
            hc = ' style="text-align:center"'
        if table_class == "raci" and i > 0:
            hc = ' class="l" style="text-align:center"'
        parts.append(f"      <th{hc}>{esc(h)}</th>")
    parts.append("    </tr></thead>")

    parts.append("    <tbody>")
    for ri, row in enumerate(rows):
        rc = ""
        if row_classes and ri < len(row_classes) and row_classes[ri]:
            rc = f' class="{row_classes[ri]}"'
        parts.append(f"    <tr{rc}>")
        for ci, val in enumerate(row):
            c = classes[ci] if classes and ci < len(classes) else ""
            if table_class == "raci" and ci > 0:
                c = (c + " l").strip()
                if not val.strip():
                    c += " blank"
                    val = "·"
            attr = f' class="{c}"' if c else ""
            parts.append(f"      <td{attr}>{esc(val)}</td>")
        parts.append("    </tr>")
    parts.append("    </tbody>")
    parts.append("  </table>")
    return "\n".join(parts) + "\n"


def note(kind: str, heading: str, paragraphs: list[str]) -> str:
    k = f" {kind}" if kind else ""
    ps = "".join(f"<p>{esc(p)}</p>" for p in paragraphs)
    return f'  <div class="note{k}"><div class="nt">{esc(heading)}</div>{ps}</div>\n'


def document(title: str, title_html: str, pages):
    """Assemble a full sheet.

    `pages` is a list of (html, scale_class) for the content pages that follow
    the title page - "s1" roomy, "s2" middle, "s3" dense. Pick the one that
    fills the page for the number of rows on it.
    """
    nl = chr(10)
    out = [HEAD.format(title=esc(title), css=CSS), title_html]
    for i, (html, scale) in enumerate(pages):
        last = ' style="page-break-after:auto"' if i == len(pages) - 1 else ""
        out.append('<div class="page %s"%s>%s%s</div>%s' % (scale, last, nl, html, nl))
    out.append("</body>" + nl + "</html>" + nl)
    return "".join(out)
