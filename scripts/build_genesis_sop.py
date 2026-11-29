"""
Genesis SOP builder: the JIRAH-owned pipeline for the Genesis Operations
Library (GC-SOP-* / GC-DOC-* documents).

Why this exists (25 Nov 2026): the 20 documents issued on 2026-08-10 were
produced with a skill JIRAH does not hold. Only six of the twenty carry a
complete structured block; the rendered HTML is the only full source for the
other fourteen. This script makes the HTML itself the recoverable source:

  extract   Final SOPs/*.html  ->  SOP Source/<docId>.json   (structured model)
  render    SOP Source/*.json  ->  HTML (+ PDF) in Genesis "template v2" format
  verify    round-trip every issued document and diff the visible text
  reissue   bump a document to a new version with a change-log entry
  index     rebuild 00-INDEX-Genesis-SOP-Library from the sources
  new       scaffold a source file for a new SOP in the canonical skeleton

The rendered output reproduces the issued look exactly: same CSS, same
section order, same checklist behaviour (per-checklist state in
localStorage), same footer and print rules. Content edits happen in the JSON
source, never in rendered HTML. Inline HTML inside text fields is preserved
verbatim, so the amber "Open" flags, measurement marks and cross-references
survive the round trip untouched.

Model (one JSON per document)
  docId, kind, title, standfirst, domain, mode, version, issued, review,
  fileSlug, indexOwner, strip, facts[{label,value,mono}],
  sections[{id,title,blocks[...]}], changeLog[{version,date,summary}], opdoc{}
Block types
  lead p h3 ul ol scope table steps esc danger group checklist questions
  links signoff raw

Run:
    python scripts/build_genesis_sop.py extract --all
    python scripts/build_genesis_sop.py verify
    python scripts/build_genesis_sop.py render GC-SOP-PM-003 --pdf
    python scripts/build_genesis_sop.py reissue GC-SOP-PM-003 --version 1.1 \
        --date 2026-12-04 --note "Closed 6 open questions from the TSCA pass."
    python scripts/build_genesis_sop.py index
    python scripts/build_genesis_sop.py new GC-SOP-SERVICE-003 "Contract Preventative Maintenance" SERVICE
"""
from __future__ import annotations

import argparse
import datetime as dt
import difflib
import html as htmlmod
import json
import re
import subprocess
import sys
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))
from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore  # noqa: E402

GENESIS = ACTIVE_CLIENTS / "Genesis Systems"
SOP_ROOT = GENESIS / "08 - Monthly Retainer" / "SOP and Job Desc"
FINAL_DIR = SOP_ROOT / "Final SOPs"
DRAFT_DIR = SOP_ROOT / "Draft SOPs"
SRC_DIR = SOP_ROOT / "SOP Source"
PDF_HELPER = WS / "scripts" / "html_to_pdf_jirah.py"

COMPANY = "Genesis Building Controls"
COMPANY_LTD = "Genesis Building Controls Ltd."
LICENCE = "LEL0211900"
KELOWNA = "Kelowna &mdash; 3&ndash;3312 Appaloosa Rd &nbsp;&middot;&nbsp; 250.448.5001"
SURREY = "Surrey &mdash; 101&ndash;19110 24th Ave &nbsp;&middot;&nbsp; 604.385.6272"
SITE = "genesiscontrols.ca"

GROUPS = [
    ("OFFICE", "Office"), ("PM", "Project management"), ("FIELD", "Field"),
    ("SERVICE", "Service"), ("ESTIMATING", "Estimating"), ("SAFETY", "Safety"),
    ("GOVERNANCE", "Governance"),
]

SKELETON = [  # canonical SOP section order (ids are fixed; titles may be refined per doc)
    ("purpose", "Purpose"), ("scope", "Scope"), ("roles", "Roles"), ("kit", "Kit"),
    ("safety", "Safety"), ("proc", "Procedure"), ("check", "Checklist"),
    ("targets", "Targets"), ("open", "Open questions"), ("links", "Related"),
    ("sign", "Sign-off"),
]

# --------------------------------------------------------------------------
# Template v2 CSS, verbatim from the 2026-08-10 issue. Do not restyle here;
# a visual change is a template version change and gets its own review.
# --------------------------------------------------------------------------
CSS = r"""
  /* ============================================================
     GENESIS OPS DOCUMENT — template v2
     Colour carries meaning only: red = danger, amber = unanswered,
     green = confirmed. Everything else is ink, paper, and hairlines.
     ============================================================ */
  :root {
    --paper:      #F5F3EF;
    --surface:    #FFFFFF;
    --ink:        #23241F;
    --ink-mid:    #5C5E57;
    --ink-soft:   #8E9089;
    --rule:       #DDD9D1;
    --rule-soft:  #EBE8E2;
    --band:       #22231F;
    --brand:      #FF001B;   /* hairline only — the one brand mark */
    --danger:     #C1201C;
    --danger-bg:  #FBEDEC;
    --flag:       #8A6A1F;
    --flag-bg:    #F9F2DF;
    --done:       #3D6B4A;
    --f-head: 'Rubik', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    --f-body: 'Lato', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    --f-mono: 'JetBrains Mono', 'Cascadia Mono', Consolas, monospace;
  }
  * { box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  @media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }
  body {
    margin: 0; background: var(--paper); color: var(--ink);
    font-family: var(--f-body); font-size: 15px; line-height: 1.6;
    -webkit-font-smoothing: antialiased;
  }
  .lbl { font-family: var(--f-mono); font-size: 10px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--ink-soft); }

  /* ---------- Masthead ---------- */
  .mast { background: var(--band); color: #EDEBE5; border-bottom: 2px solid var(--brand); }
  .mast-in { max-width: 1080px; margin: 0 auto; padding: 26px 40px 24px; }
  .mast .top { display: flex; justify-content: space-between; align-items: baseline; gap: 20px; flex-wrap: wrap; margin-bottom: 22px; }
  .mast .co { font-family: var(--f-head); font-weight: 500; font-size: 13px; letter-spacing: 0.2em; text-transform: uppercase; color: #EDEBE5; }
  .mast .did { font-family: var(--f-mono); font-size: 12px; color: #A9A79F; }
  .mast h1 { font-family: var(--f-head); font-weight: 400; font-size: 38px; line-height: 1.1; margin: 0 0 10px; color: #FCFBF8; letter-spacing: -0.015em; text-wrap: balance; }
  .mast .standfirst { font-size: 16px; color: #B9B7AE; margin: 0 0 26px; max-width: 60ch; font-weight: 300; }
  .facts { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 18px 30px; border-top: 1px solid #3A3B36; padding-top: 18px; }
  .facts dt { font-family: var(--f-mono); font-size: 9.5px; letter-spacing: 0.14em; text-transform: uppercase; color: #85847C; margin-bottom: 5px; }
  .facts dd { margin: 0; font-size: 13.5px; color: #EDEBE5; line-height: 1.4; }
  .facts dd .mono { font-family: var(--f-mono); font-size: 12.5px; }

  /* ---------- Status strip ---------- */
  .strip { max-width: 1080px; margin: 0 auto; padding: 14px 40px; display: flex; justify-content: space-between; align-items: center; gap: 20px; flex-wrap: wrap; border-bottom: 1px solid var(--rule); }
  .strip .txt { font-size: 13.5px; color: var(--ink-mid); }
  .strip .txt b { color: var(--ink); font-weight: 700; }
  .btn { font-family: var(--f-body); font-weight: 700; font-size: 12px; letter-spacing: 0.06em; text-transform: uppercase; padding: 9px 16px; border-radius: 2px; cursor: pointer; border: 1px solid var(--ink); background: transparent; color: var(--ink); }
  .btn:hover { background: var(--ink); color: var(--paper); }
  .btn:focus-visible { outline: 2px solid var(--brand); outline-offset: 2px; }

  /* ---------- Layout ---------- */
  .wrap { max-width: 1080px; margin: 0 auto; padding: 0 40px 80px; display: grid; grid-template-columns: 168px minmax(0,1fr); gap: 48px; align-items: start; }
  nav.toc { position: sticky; top: 26px; padding-top: 40px; }
  nav.toc a { display: block; padding: 5px 0 5px 14px; font-size: 12.5px; color: var(--ink-mid); text-decoration: none; border-left: 1px solid var(--rule); }
  nav.toc a b { font-family: var(--f-mono); font-size: 10px; color: var(--ink-soft); margin-right: 7px; font-weight: 400; }
  nav.toc a:hover, nav.toc a:focus-visible { color: var(--ink); border-left-color: var(--ink); }
  main { padding-top: 40px; min-width: 0; }

  /* ---------- Sections ---------- */
  section { margin-bottom: 46px; }
  section > h2 { font-family: var(--f-mono); font-weight: 500; font-size: 11px; letter-spacing: 0.16em; text-transform: uppercase; color: var(--ink-soft); margin: 0 0 16px; padding-bottom: 9px; border-bottom: 1px solid var(--rule); display: flex; gap: 12px; }
  section > h2 .n { color: var(--ink); }
  h3 { font-family: var(--f-head); font-weight: 500; font-size: 15px; margin: 26px 0 8px; }
  p { margin: 0 0 13px; max-width: 68ch; }
  .lead { font-size: 17px; line-height: 1.55; color: var(--ink); max-width: 62ch; font-weight: 300; }
  ul, ol { margin: 0 0 14px; padding-left: 18px; max-width: 68ch; }
  li { margin-bottom: 6px; }
  .two { display: grid; grid-template-columns: 1fr 1fr; gap: 26px; }
  @media (max-width: 900px) {
    .wrap { grid-template-columns: 1fr; gap: 0; padding: 0 22px 60px; }
    nav.toc { position: static; display: flex; flex-wrap: wrap; gap: 4px 10px; padding: 18px 0 0; border-bottom: 1px solid var(--rule); }
    nav.toc a { border-left: none; padding: 3px 0; font-size: 12px; }
    main { padding-top: 26px; }
    .mast-in, .strip { padding-left: 22px; padding-right: 22px; }
    .two { grid-template-columns: 1fr; gap: 14px; }
    .mast h1 { font-size: 30px; }
  }

  /* ---------- Scope ---------- */
  .scope-out { border-left: 2px solid var(--rule); padding: 2px 0 2px 16px; }
  .scope-out .lbl { display: block; margin-bottom: 6px; }
  .scope-out ul { margin: 0; padding-left: 16px; font-size: 14px; color: var(--ink-mid); }

  /* ---------- Tables ---------- */
  .tw { overflow-x: auto; }
  table { width: 100%; border-collapse: collapse; font-size: 14px; }
  th { text-align: left; font-family: var(--f-mono); font-weight: 500; font-size: 9.5px; letter-spacing: 0.13em; text-transform: uppercase; color: var(--ink-soft); padding: 0 12px 8px 0; border-bottom: 1px solid var(--ink); white-space: nowrap; }
  td { padding: 11px 12px 11px 0; vertical-align: top; border-bottom: 1px solid var(--rule-soft); }
  td:last-child, th:last-child { padding-right: 0; }
  tbody tr:last-child td { border-bottom: none; }
  .num-col { font-family: var(--f-mono); font-variant-numeric: tabular-nums; white-space: nowrap; }
  .defs td:first-child { font-weight: 700; width: 190px; }

  /* ---------- Procedure ---------- */
  .steps { border-top: 1px solid var(--rule); }
  .step { display: grid; grid-template-columns: 42px 1fr; gap: 0 18px; padding: 18px 0; border-bottom: 1px solid var(--rule-soft); }
  .step .n { font-family: var(--f-mono); font-size: 13px; color: var(--ink-soft); padding-top: 2px; font-variant-numeric: tabular-nums; }
  .step .act { font-size: 16px; line-height: 1.45; margin: 0; max-width: 60ch; }
  .step .sub { font-size: 13.5px; color: var(--ink-mid); margin: 6px 0 0; max-width: 62ch; }
  .m { font-family: var(--f-mono); font-size: 13px; font-weight: 500; color: var(--ink); border-bottom: 1px solid var(--rule); padding-bottom: 1px; white-space: nowrap; }
  .photo { display: inline-block; font-family: var(--f-mono); font-size: 10.5px; letter-spacing: 0.06em; text-transform: uppercase; color: var(--ink-soft); border: 1px dashed var(--rule); padding: 4px 9px; margin-top: 9px; }
  details.br { margin-top: 9px; }
  details.br summary { cursor: pointer; font-size: 13px; color: var(--ink); font-weight: 700; }
  details.br summary::marker { color: var(--ink-soft); }
  details.br p { font-size: 13.5px; color: var(--ink-mid); margin: 7px 0 0; padding-left: 14px; border-left: 1px solid var(--rule); }
  .flag { font-family: var(--f-mono); font-size: 10px; letter-spacing: 0.08em; text-transform: uppercase; color: var(--flag); background: var(--flag-bg); padding: 2px 7px; white-space: nowrap; }

  /* ---------- Danger ---------- */
  .danger { border: 1px solid var(--danger); background: var(--danger-bg); padding: 16px 20px; display: grid; grid-template-columns: 26px 1fr; gap: 14px; align-items: start; }
  .danger .ic { width: 22px; height: 22px; background: var(--danger); color: #fff; font-family: var(--f-head); font-weight: 500; font-size: 14px; display: flex; align-items: center; justify-content: center; clip-path: polygon(30% 0%, 70% 0%, 100% 30%, 100% 70%, 70% 100%, 30% 100%, 0% 70%, 0% 30%); margin-top: 1px; }
  .danger .h { font-family: var(--f-mono); font-size: 10px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--danger); margin-bottom: 6px; }
  .danger p { margin: 0; font-size: 14px; max-width: 64ch; }
  .cls > .danger { margin: 14px 0; }

  /* ---------- Escalation ---------- */
  .esc { display: grid; gap: 0; max-width: 62ch; border-top: 1px solid var(--rule); }
  .esc div { display: grid; grid-template-columns: 34px 1fr; gap: 14px; padding: 11px 0; border-bottom: 1px solid var(--rule-soft); font-size: 14px; }
  .esc .s { font-family: var(--f-mono); font-size: 11px; color: var(--ink-soft); padding-top: 2px; }

  /* ---------- Checklist ---------- */
  .cl { border: 1px solid var(--ink); background: var(--surface); }
  .cl + .cl, .cls > .cl + .cl { margin-top: 18px; }
  .cl .hd { padding: 16px 22px 14px; border-bottom: 1px solid var(--rule); display: flex; justify-content: space-between; align-items: baseline; gap: 16px; flex-wrap: wrap; }
  .cl .hd .t { font-family: var(--f-head); font-weight: 500; font-size: 17px; }
  .cl .hd .sup { display: block; margin-top: 4px; }
  .cl .hd .c { font-family: var(--f-mono); font-size: 12px; color: var(--ink-soft); font-variant-numeric: tabular-nums; }
  .cl ul { list-style: none; margin: 0; padding: 6px 22px 8px; max-width: none; }
  .cl li { display: grid; grid-template-columns: 30px 1fr; gap: 12px; align-items: start; padding: 11px 0; border-bottom: 1px solid var(--rule-soft); margin: 0; }
  .cl li:last-child { border-bottom: none; }
  .cl input { width: 22px; height: 22px; accent-color: var(--done); cursor: pointer; margin: 0; }
  .cl label { font-size: 15.5px; cursor: pointer; line-height: 1.45; }
  .cl input:checked + label { color: var(--ink-soft); text-decoration: line-through; text-decoration-thickness: 1px; }
  .cl .ft { padding: 12px 22px 16px; border-top: 1px solid var(--rule); display: flex; gap: 10px; }

  /* ---------- Open questions ---------- */
  .oq { border-top: 1px solid var(--rule); }
  .oq .q { display: grid; grid-template-columns: 118px 1fr 92px; gap: 18px; padding: 12px 0; border-bottom: 1px solid var(--rule-soft); align-items: start; font-size: 14px; }
  .oq .k { font-family: var(--f-mono); font-size: 9.5px; letter-spacing: 0.1em; text-transform: uppercase; color: var(--flag); padding-top: 3px; }
  .oq .who { font-family: var(--f-mono); font-size: 11.5px; color: var(--ink-soft); text-align: right; padding-top: 2px; }
  @media (max-width: 640px) { .oq .q { grid-template-columns: 1fr; gap: 3px; } .oq .who { text-align: left; } }

  /* ---------- Change log ---------- */
  .chg { border-top: 1px solid var(--rule); max-width: 68ch; }
  .chg div { display: grid; grid-template-columns: 60px 100px 1fr; gap: 14px; padding: 10px 0; border-bottom: 1px solid var(--rule-soft); font-size: 13.5px; }
  .chg .v, .chg .d { font-family: var(--f-mono); font-size: 12px; color: var(--ink-mid); padding-top: 1px; }

  /* ---------- Links / signoff / footer ---------- */
  .xl { display: grid; gap: 0; border-top: 1px solid var(--rule); max-width: 68ch; }
  .xl div { display: grid; grid-template-columns: 200px 1fr; gap: 18px; padding: 10px 0; border-bottom: 1px solid var(--rule-soft); font-size: 13.5px; }
  .xl .id { font-family: var(--f-mono); font-size: 12px; color: var(--ink); }
  .xl .r { color: var(--ink-mid); }
  .sign { border: 1px solid var(--rule); background: var(--surface); padding: 22px 24px; }
  .sign p { font-size: 14px; margin-bottom: 22px; }
  .sigs { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px,1fr)); gap: 26px; }
  .sigs .f .lbl { display: block; margin-bottom: 22px; }
  .sigs .f .ln { border-bottom: 1px solid var(--ink); }
  footer.doc { border-top: 1px solid var(--rule); background: var(--band); color: #93928B; }
  footer.doc .in { max-width: 1080px; margin: 0 auto; padding: 24px 40px; font-size: 11.5px; line-height: 1.8; display: flex; justify-content: space-between; gap: 24px; flex-wrap: wrap; }
  footer.doc b { color: #EDEBE5; font-weight: 500; font-family: var(--f-head); letter-spacing: 0.06em; }
  footer.doc .mono { font-family: var(--f-mono); font-size: 11px; }

  /* ---------- Print ---------- */
  @media print {
    @page { size: Letter; margin: 0.7in; }
    body { background: #fff; font-size: 11.5px; }
    .strip, nav.toc, .cl .ft, .btn { display: none !important; }
    .wrap { display: block; max-width: none; padding: 0; }
    main { padding-top: 20px; }
    .mast { border-bottom: 2px solid var(--brand); }
    .mast-in { padding: 0 0 18px; }
    .mast h1 { font-size: 24px; }
    .step, .danger, .cl, .oq .q, tr { page-break-inside: avoid; }
    section { page-break-inside: auto; }
    .pfoot { display: block !important; position: fixed; bottom: 0; width: 100%; text-align: center; font-family: var(--f-mono); font-size: 8.5px; color: var(--ink-soft); }
  }
  .pfoot { display: none; }
"""

FONTS_LINK = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500'
    '&family=Lato:wght@300;400;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">'
)

# One checklist script for any number of checklists. State is per checklist,
# keyed by document, version and the checklist's own key, in localStorage.
CHECKLIST_JS = r"""
(function () {
  var base = '__KEY__';
  var blocks = [].slice.call(document.querySelectorAll('.cl'));
  blocks.forEach(function (block, i) {
    var key = base + '-' + (block.getAttribute('data-cl') || String(i + 1));
    var boxes = [].slice.call(block.querySelectorAll('input[type=checkbox]'));
    var cnt = block.querySelector('.cn') || block.querySelector('.c');
    var state = {};
    try { state = JSON.parse(localStorage.getItem(key) || '{}'); } catch (e) {}
    function paint() {
      var d = boxes.filter(function (b) { return b.checked; }).length;
      if (cnt) { cnt.textContent = d + ' / ' + boxes.length; cnt.style.color = d === boxes.length ? 'var(--done)' : 'var(--ink-soft)'; }
    }
    boxes.forEach(function (b) {
      if (state[b.id]) b.checked = true;
      b.addEventListener('change', function () {
        state[b.id] = b.checked;
        try { localStorage.setItem(key, JSON.stringify(state)); } catch (e) {}
        paint();
      });
    });
    var rst = block.querySelector('.cl-reset');
    if (rst) rst.addEventListener('click', function () {
      boxes.forEach(function (b) { b.checked = false; });
      state = {};
      try { localStorage.removeItem(key); } catch (e) {}
      paint();
    });
    paint();
  });
})();
"""


# ==========================================================================
# Parsing: issued HTML -> model
# ==========================================================================
def inner(el: Tag) -> str:
    """Inner HTML of a tag, whitespace-collapsed, entities kept as characters."""
    s = "".join(str(c) for c in el.contents)
    return re.sub(r"\s+", " ", s).strip()


def classes(el: Tag) -> list[str]:
    return list(el.get("class", []) or [])


def parse_table(tw: Tag) -> dict:
    t = tw.find("table")
    out = {"t": "table", "cls": classes(t), "head": [], "rows": []}
    thead = t.find("thead")
    if thead:
        out["head"] = [inner(th) for th in thead.find_all("th")]
    body = t.find("tbody") or t
    for tr in body.find_all("tr", recursive=False):
        cells = []
        for td in tr.find_all(["td", "th"], recursive=False):
            cell = {"html": inner(td)}
            if classes(td):
                cell["cls"] = classes(td)
            if td.get("colspan"):
                cell["colspan"] = td["colspan"]
            cells.append(cell)
        out["rows"].append(cells)
    return out


def parse_steps(steps: Tag) -> dict:
    out = {"t": "steps", "steps": []}
    for st in steps.find_all("div", class_="step", recursive=False):
        kids = st.find_all("div", recursive=False)
        n = inner(kids[0])
        body = kids[1]
        step: dict = {"n": n, "act": ""}
        extras: list[dict] = []  # photo slots, branches, anything else, in document order
        for ch in body.find_all(recursive=False):
            cl = classes(ch)
            if ch.name == "p" and "act" in cl:
                step["act"] = inner(ch)
            elif ch.name == "p" and "sub" in cl:
                step["sub"] = inner(ch)
            elif ch.name == "span" and "photo" in cl:
                extras.append({"t": "photo", "html": inner(ch)})
            elif ch.name == "details" and "br" in cl:
                summ = ch.find("summary")
                paras = [inner(p) for p in ch.find_all("p", recursive=False)]
                extras.append({"t": "branch", "summary": inner(summ), "html": paras})
            else:
                extras.append({"t": "raw", "html": str(ch)})
        if extras:
            step["extras"] = extras
        out["steps"].append(step)
    return out


def parse_checklist(cl: Tag) -> dict:
    hd = cl.find("div", class_="hd")
    t = hd.find(class_="t")
    sup = hd.find(class_="sup")
    out: dict = {"t": "checklist", "title": inner(t) if t else ""}
    if sup:
        out["sup"] = inner(sup)
    key = cl.get("data-phase") or cl.get("data-cl") or cl.get("data-key")
    if key:
        out["key"] = key
    c = hd.find(class_="c")
    if c is not None and c.find(class_="cn") is not None:
        # counter carries a checklist reference in front of the tally: "GC-CL-OFFICE-002 · 0 / 7"
        c.find(class_="cn").extract()
        cref = re.sub(r"[\s\xa0·]+$", "", inner(c)).strip()
        if cref:
            out["cref"] = cref
    out["items"] = []
    for li in cl.find("ul").find_all("li", recursive=False):
        inp = li.find("input")
        lab = li.find("label")
        out["items"].append({"id": inp.get("id"), "html": inner(lab)})
    ft = cl.find("div", class_="ft")
    if ft:
        for b in ft.find_all("button"):
            if "print" in (b.get("onclick") or ""):
                continue
            out["reset"] = inner(b)
    return out


def is_spacer(el: Tag) -> bool:
    """Empty divs used for vertical space in a few issued files; CSS handles it now."""
    return (el.name == "div" and not classes(el) and not el.get_text(strip=True)
            and not el.find_all(recursive=False) and "height" in (el.get("style") or ""))


def parse_blocks(parent: Tag) -> list[dict]:
    return [parse_block(c) for c in parent.find_all(recursive=False)
            if c.name != "h2" and not is_spacer(c)]


def parse_block(el: Tag) -> dict:
    cl = classes(el)
    name = el.name
    if name == "p" and "lead" in cl:
        return {"t": "lead", "html": inner(el)}
    if name == "p":
        return {"t": "p", "html": inner(el)}
    if name == "h3":
        return {"t": "h3", "html": inner(el)}
    if name in ("ul", "ol") and not cl:
        return {"t": name, "items": [inner(li) for li in el.find_all("li", recursive=False)]}
    if name == "div" and "two" in cl:
        kids = el.find_all("div", recursive=False)
        left = parse_blocks(kids[0])
        so = kids[1]
        lbl = so.find(class_="lbl")
        return {
            "t": "scope", "in": left,
            "out_label": inner(lbl) if lbl else "Not this SOP",
            "out": [inner(li) for li in so.find("ul").find_all("li", recursive=False)] if so.find("ul") else [],
        }
    if name == "div" and "tw" in cl:
        return parse_table(el)
    if name == "div" and "steps" in cl:
        return parse_steps(el)
    if name == "div" and "esc" in cl:
        rows = []
        for d in el.find_all("div", recursive=False):
            sp = d.find_all("span", recursive=False)
            rows.append({"s": inner(sp[0]), "html": inner(sp[1])})
        return {"t": "esc", "rows": rows}
    if name == "div" and "danger" in cl:
        h = el.find(class_="h")
        p = el.find("p")
        return {"t": "danger", "h": inner(h) if h else "", "html": inner(p) if p else ""}
    if name == "div" and "cls" in cl:
        return {"t": "group", "blocks": parse_blocks(el)}
    if name == "div" and "cl" in cl:
        return parse_checklist(el)
    if name == "div" and "oq" in cl:
        items = []
        for q in el.find_all("div", class_="q", recursive=False):
            sp = q.find_all("span", recursive=False)
            items.append({"k": inner(sp[0]), "html": inner(sp[1]), "who": inner(sp[2])})
        return {"t": "questions", "items": items}
    if name == "div" and "xl" in cl:
        items = []
        for d in el.find_all("div", recursive=False):
            sp = d.find_all("span", recursive=False)
            items.append({"id": inner(sp[0]), "html": inner(sp[1])})
        return {"t": "links", "items": items}
    if name == "div" and "chg" in cl:
        return {"t": "changelog"}
    if name == "div" and "sign" in cl:
        return {"t": "signoff"}
    return {"t": "raw", "html": str(el)}


def parse_doc(html_text: str, file_stem: str | None = None) -> dict:
    s = BeautifulSoup(html_text, "lxml")
    did = s.select_one(".mast .did").get_text(" ", strip=True)
    doc_id, _, ver = [x.strip() for x in did.partition("·")]
    ver = ver.lstrip("v").strip()
    d: dict = {
        "docId": doc_id,
        "kind": "DOC" if "-DOC-" in doc_id else "SOP",
        "title": inner(s.select_one(".mast h1")),
        "standfirst": inner(s.select_one(".mast .standfirst")) if s.select_one(".mast .standfirst") else "",
        "domain": doc_id.split("-")[2] if doc_id.count("-") >= 3 else "",
        "version": ver,
        "facts": [],
        "strip": inner(s.select_one(".strip .txt")) if s.select_one(".strip .txt") else "",
        "sections": [],
        "changeLog": [],
    }
    if d["kind"] == "DOC":
        d["domain"] = "GOVERNANCE"
    for div in s.select("dl.facts > div"):
        dt_, dd = div.find("dt"), div.find("dd")
        fact = {"label": inner(dt_), "value": inner(dd)}
        if "mono" in classes(dd):
            fact["mono"] = True
        d["facts"].append(fact)
        dates = re.findall(r"\d{4}-\d{2}-\d{2}", dd.get_text(" ", strip=True))
        if fact["label"] == "Issued" and dates:
            d["issued"] = dates[0]
            if len(dates) > 1:  # one issued file wrote "issued · review ..." in a single cell
                d["review"] = dates[1]
        if fact["label"] == "Next review" and dates:
            d["review"] = dates[0]
    for sec in s.select("main > section"):
        h2 = sec.find("h2")
        n = h2.find("span", class_="n")
        if n:
            n.extract()
        title = inner(h2)
        d["sections"].append({"id": sec.get("id"), "title": title, "blocks": parse_blocks(sec)})
        if sec.get("id") == "changes":  # reissued docs: recover the log rows
            for row in sec.select(".chg > div"):
                sp = row.find_all("span", recursive=False)
                d["changeLog"].append({"version": inner(sp[0]).lstrip("v"), "date": inner(sp[1]),
                                       "summary": inner(sp[2])})
    op = s.find("script", id="opdoc")
    if op:
        try:
            d["opdoc"] = json.loads(op.string)
        except Exception:
            d["opdoc"] = {"_unparsed": True}
    if file_stem:
        m = re.match(rf"{re.escape(doc_id)}-(.+)-v[\d.]+$", file_stem)
        d["fileSlug"] = m.group(1) if m else file_stem
    # the facts carry Issued/Next review as plain text; keep the mono flag on render
    d["facts"] = [f for f in d["facts"] if f["label"] not in ("Issued", "Next review")]
    # every checklist gets a stable key so its tick state survives re-renders
    n = 0
    for b in walk_blocks(d):
        if b["t"] == "checklist":
            n += 1
            b.setdefault("key", str(n))
    return d


def walk_blocks(d: dict):
    def rec(blocks):
        for b in blocks:
            yield b
            if b["t"] == "group":
                yield from rec(b["blocks"])
            if b["t"] == "scope":
                yield from rec(b["in"])
    for s in d["sections"]:
        yield from rec(s["blocks"])


# ==========================================================================
# Rendering: model -> HTML
# ==========================================================================
def esc(s: str) -> str:
    return htmlmod.escape(s, quote=True)


def r_table(b: dict) -> str:
    cls = f' class="{" ".join(b["cls"])}"' if b.get("cls") else ""
    out = [f'<div class="tw"><table{cls}>']
    if b.get("head"):
        out.append("<thead><tr>" + "".join(f"<th>{h}</th>" for h in b["head"]) + "</tr></thead>")
    out.append("<tbody>")
    for row in b["rows"]:
        cells = []
        for c in row:
            a = f' class="{" ".join(c["cls"])}"' if c.get("cls") else ""
            a += f' colspan="{c["colspan"]}"' if c.get("colspan") else ""
            cells.append(f"<td{a}>{c['html']}</td>")
        out.append("<tr>" + "".join(cells) + "</tr>")
    out.append("</tbody></table></div>")
    return "\n".join(out)


def r_steps(b: dict) -> str:
    out = ['<div class="steps">']
    for st in b["steps"]:
        out.append(f'<div class="step"><div class="n">{st["n"]}</div><div>')
        out.append(f'<p class="act">{st["act"]}</p>')
        if st.get("sub"):
            out.append(f'<p class="sub">{st["sub"]}</p>')
        for x in st.get("extras", []):
            if x["t"] == "photo":
                out.append(f'<span class="photo">{x["html"]}</span>')
            elif x["t"] == "branch":
                paras = x["html"] if isinstance(x["html"], list) else [x["html"]]
                out.append(f'<details class="br"><summary>{x["summary"]}</summary>'
                           + "".join(f"<p>{p}</p>" for p in paras) + "</details>")
            else:
                out.append(x["html"])
        out.append("</div></div>")
    out.append("</div>")
    return "\n".join(out)


def r_checklist(b: dict, idx: int) -> str:
    key = b.get("key") or str(idx)
    out = [f'<div class="cl" data-cl="{esc(key)}">']
    sup = f'<span class="lbl sup">{b["sup"]}</span>' if b.get("sup") else ""
    tally = f'0 / {len(b["items"])}'
    counter = (f'<span class="c">{b["cref"]} &nbsp;&middot;&nbsp; <span class="cn">{tally}</span></span>'
               if b.get("cref") else f'<span class="c">{tally}</span>')
    if sup:
        out.append(f'<div class="hd"><div><span class="t">{b["title"]}</span>{sup}</div>{counter}</div>')
    else:
        out.append(f'<div class="hd"><span class="t">{b["title"]}</span>{counter}</div>')
    out.append("<ul>")
    for i, it in enumerate(b["items"], 1):
        iid = it.get("id") or f"{key}-{i}"
        out.append(f'<li><input type="checkbox" id="{esc(iid)}"><label for="{esc(iid)}">{it["html"]}</label></li>')
    out.append("</ul>")
    out.append('<div class="ft"><button class="btn" onclick="window.print()">Print</button>'
               f'<button class="btn cl-reset">{b.get("reset", "Reset")}</button></div>')
    out.append("</div>")
    return "\n".join(out)


def r_block(b: dict, d: dict, counter: list[int]) -> str:
    t = b["t"]
    if t == "lead":
        return f'<p class="lead">{b["html"]}</p>'
    if t == "p":
        return f'<p>{b["html"]}</p>'
    if t == "h3":
        return f'<h3>{b["html"]}</h3>'
    if t in ("ul", "ol"):
        return f"<{t}>" + "".join(f"<li>{i}</li>" for i in b["items"]) + f"</{t}>"
    if t == "scope":
        left = "\n".join(r_block(x, d, counter) for x in b["in"])
        outl = "".join(f"<li>{i}</li>" for i in b["out"])
        return (f'<div class="two"><div>{left}</div>'
                f'<div class="scope-out"><span class="lbl">{b["out_label"]}</span><ul>{outl}</ul></div></div>')
    if t == "table":
        return r_table(b)
    if t == "steps":
        return r_steps(b)
    if t == "esc":
        return '<div class="esc">' + "".join(
            f'<div><span class="s">{r["s"]}</span><span>{r["html"]}</span></div>' for r in b["rows"]) + "</div>"
    if t == "danger":
        return (f'<div class="danger"><div class="ic">!</div><div><div class="h">{b["h"]}</div>'
                f'<p>{b["html"]}</p></div></div>')
    if t == "group":
        return '<div class="cls">' + "\n".join(r_block(x, d, counter) for x in b["blocks"]) + "</div>"
    if t == "checklist":
        counter[0] += 1
        return r_checklist(b, counter[0])
    if t == "questions":
        return '<div class="oq">' + "".join(
            f'<div class="q"><span class="k">{q["k"]}</span><span>{q["html"]}</span><span class="who">{q["who"]}</span></div>'
            for q in b["items"]) + "</div>"
    if t == "links":
        return '<div class="xl">' + "".join(
            f'<div><span class="id">{x["id"]}</span><span class="r">{x["html"]}</span></div>' for x in b["items"]) + "</div>"
    if t == "changelog":
        rows = d.get("changeLog") or []
        return '<div class="chg">' + "".join(
            f'<div><span class="v">v{c["version"]}</span><span class="d">{c["date"]}</span><span>{c["summary"]}</span></div>'
            for c in rows) + "</div>"
    if t == "signoff":
        noun = "document" if d.get("kind") == "DOC" else "procedure"
        return (f'<div class="sign"><p>I have read and understood version {d["version"]} of this {noun}.</p>'
                '<div class="sigs">'
                '<div class="f"><span class="lbl">Name</span><div class="ln"></div></div>'
                '<div class="f"><span class="lbl">Date</span><div class="ln"></div></div>'
                '<div class="f"><span class="lbl">Signature</span><div class="ln"></div></div>'
                "</div></div>")
    if t == "raw":
        return b["html"]
    raise ValueError(f"unknown block type {t!r}")


def sections_for_render(d: dict) -> list[dict]:
    """Insert the Change log section before Sign-off once a document has one."""
    secs = [dict(s) for s in d["sections"]]
    has_log = any(s["id"] == "changes" for s in secs)
    if d.get("changeLog") and not has_log:
        i = next((k for k, s in enumerate(secs) if s["id"] == "sign"), len(secs))
        secs.insert(i, {"id": "changes", "title": "Change log", "blocks": [{"t": "changelog"}]})
    return secs


def render_doc(d: dict) -> str:
    secs = sections_for_render(d)

    def toc_label(title: str) -> str:  # sidebar keeps the short name: "Checklist", not "Checklist — monthly cycle"
        return re.split(r"\s*(?:&mdash;|—)\s*", title, maxsplit=1)[0]

    toc = "\n".join(f'    <a href="#{s["id"]}"><b>{i}</b>{toc_label(s["title"])}</a>' for i, s in enumerate(secs, 1))
    counter = [0]
    body = []
    for i, s in enumerate(secs, 1):
        body.append(f'    <section id="{s["id"]}">\n      <h2><span class="n">{i:02d}</span> {s["title"]}</h2>')
        for b in s["blocks"]:
            body.append(r_block(b, d, counter))
        body.append("    </section>\n")
    facts = "".join(
        f'      <div><dt>{f["label"]}</dt><dd{" class=\"mono\"" if f.get("mono") else ""}>{f["value"]}</dd></div>\n'
        for f in d["facts"])
    facts += f'      <div><dt>Issued</dt><dd class="mono">{d["issued"]}</dd></div>\n'
    if d.get("review"):
        facts += f'      <div><dt>Next review</dt><dd class="mono">{d["review"]}</dd></div>\n'
    opdoc = ""
    if d.get("opdoc"):
        op = dict(d["opdoc"])
        op["version"] = d["version"]
        op["issueDate"] = d["issued"]
        if d.get("review"):
            op["reviewDate"] = d["review"]
        opdoc = ('\n<!-- OpDoc JSON — import path into the Genesis Ops tool Library tab -->\n'
                 '<script type="application/json" id="opdoc">\n'
                 + json.dumps(op, ensure_ascii=False, indent=2).replace("</", "<\\/") + "\n</script>")
    js = CHECKLIST_JS.replace("__KEY__", f'{d["docId"]}-v{d["version"]}') if counter[0] else ""
    title_txt = BeautifulSoup(d["title"], "lxml").get_text()
    review_txt = f' &nbsp;&middot;&nbsp; review {d["review"]}' if d.get("review") else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(d["docId"])} — {esc(title_txt)}</title>
{FONTS_LINK}
<style>{CSS}</style>
</head>
<body>
<header class="mast">
  <div class="mast-in">
    <div class="top">
      <span class="co">{COMPANY}</span>
      <span class="did">{d["docId"]} &nbsp;·&nbsp; v{d["version"]}</span>
    </div>
    <h1>{d["title"]}</h1>
    <p class="standfirst">{d["standfirst"]}</p>
    <dl class="facts">
{facts}    </dl>
  </div>
</header>

<div class="strip">
  <span class="txt">{d["strip"]}</span>
  <button class="btn" onclick="window.print()">Print</button>
</div>

<div class="wrap">
  <nav class="toc" aria-label="Sections">
{toc}
  </nav>

  <main>
{chr(10).join(body)}  </main>
</div>

<footer class="doc">
  <div class="in">
    <div><b>{COMPANY_LTD}</b><br><span class="mono">Licence {LICENCE}</span> &nbsp;·&nbsp; Service 24/7, 365</div>
    <div>{KELOWNA}<br>{SURREY}</div>
    <div class="mono">{d["docId"]} &nbsp;·&nbsp; v{d["version"]} &nbsp;·&nbsp; {d["issued"]}{review_txt}<br>{SITE}</div>
  </div>
</footer>
<div class="pfoot">{d["docId"]} · v{d["version"]} · printed copies are uncontrolled</div>
{opdoc}
<script>{js}</script>
</body>
</html>
"""


# ==========================================================================
# Index
# ==========================================================================
def open_count(d: dict) -> int:
    for s in d["sections"]:
        for b in s["blocks"]:
            if b["t"] == "questions":
                return len(b["items"])
    return 0


def render_index(docs: list[dict], library_version: str, issued: str) -> str:
    rows = []
    for d in docs:
        t = BeautifulSoup(d["title"], "lxml").get_text()
        rows.append({
            "id": d["docId"], "t": t, "d": d["domain"],
            "o": BeautifulSoup(d.get("indexOwner") or d["facts"][0]["value"], "lxml").get_text(),
            "q": open_count(d), "f": file_stem(d),
        })
    n_docs = len(docs)
    n_sop = sum(1 for d in docs if d["kind"] == "SOP")
    n_doc = n_docs - n_sop
    n_open = sum(r["q"] for r in rows)
    groups_js = json.dumps([{"k": k, "label": lbl} for k, lbl in GROUPS])
    blurb = f"How the work gets done &mdash; {n_sop} procedures and {n_doc} authority matrix, out for team review."
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Genesis Operations Library</title>
{FONTS_LINK}
<style>
  :root {{
    --paper: #F5F3EF; --surface: #FFFFFF; --ink: #23241F; --ink-mid: #5C5E57; --ink-soft: #8E9089;
    --rule: #DDD9D1; --rule-soft: #EBE8E2; --band: #22231F; --brand: #FF001B;
    --danger: #C1201C; --flag: #8A6A1F; --flag-bg: #F9F2DF;
    --f-head: 'Rubik', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    --f-body: 'Lato', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    --f-mono: 'JetBrains Mono', 'Cascadia Mono', Consolas, monospace;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: var(--paper); color: var(--ink); font-family: var(--f-body); font-size: 15px; line-height: 1.6; -webkit-font-smoothing: antialiased; }}
  .lbl {{ font-family: var(--f-mono); font-size: 10px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--ink-soft); }}
  .mast {{ background: var(--band); color: #EDEBE5; border-bottom: 2px solid var(--brand); }}
  .mast-in {{ max-width: 1120px; margin: 0 auto; padding: 28px 40px 26px; }}
  .mast .co {{ font-family: var(--f-head); font-weight: 500; font-size: 13px; letter-spacing: 0.2em; text-transform: uppercase; }}
  .mast h1 {{ font-family: var(--f-head); font-weight: 400; font-size: 40px; line-height: 1.1; margin: 12px 0 8px; color: #FCFBF8; letter-spacing: -0.015em; }}
  .mast p {{ margin: 0; color: #B9B7AE; font-size: 16px; font-weight: 300; max-width: 58ch; }}
  .mast .tally {{ display: flex; gap: 34px; flex-wrap: wrap; border-top: 1px solid #3A3B36; margin-top: 24px; padding-top: 18px; }}
  .mast .tally div span {{ display: block; font-family: var(--f-mono); font-size: 9.5px; letter-spacing: 0.14em; text-transform: uppercase; color: #85847C; margin-bottom: 4px; }}
  .mast .tally div b {{ font-family: var(--f-head); font-weight: 400; font-size: 24px; color: #FCFBF8; font-variant-numeric: tabular-nums; }}
  main {{ max-width: 1120px; margin: 0 auto; padding: 26px 40px 80px; }}
  .howto {{ border-left: 2px solid var(--rule); padding: 4px 0 4px 18px; margin-bottom: 30px; max-width: 74ch; }}
  .howto .lbl {{ display: block; margin-bottom: 8px; }}
  .howto p {{ margin: 0 0 7px; font-size: 14px; color: var(--ink-mid); }}
  .howto p b {{ color: var(--ink); }}
  .howto .amber {{ color: var(--flag); background: var(--flag-bg); padding: 1px 6px; font-family: var(--f-mono); font-size: 11px; }}
  .filters {{ display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin-bottom: 26px; padding-bottom: 18px; border-bottom: 1px solid var(--rule); }}
  .filters .lbl {{ margin-right: 8px; }}
  .chip {{ font-family: var(--f-body); font-size: 13px; padding: 5px 13px; border: 1px solid var(--rule); background: transparent; color: var(--ink-mid); cursor: pointer; border-radius: 2px; }}
  .chip:hover {{ border-color: var(--ink-soft); color: var(--ink); }}
  .chip[aria-pressed="true"] {{ background: var(--ink); border-color: var(--ink); color: var(--paper); }}
  .chip:focus-visible {{ outline: 2px solid var(--brand); outline-offset: 2px; }}
  .group {{ margin-bottom: 34px; }}
  .group h2 {{ font-family: var(--f-mono); font-weight: 500; font-size: 11px; letter-spacing: 0.16em; text-transform: uppercase; color: var(--ink-soft); margin: 0 0 4px; display: flex; align-items: baseline; gap: 10px; }}
  .group h2 b {{ color: var(--ink); font-weight: 500; }}
  .rows {{ border-top: 1px solid var(--ink); }}
  .row {{ display: grid; grid-template-columns: 172px minmax(0,1fr) 190px 128px; gap: 22px; align-items: baseline; padding: 15px 0; border-bottom: 1px solid var(--rule-soft); }}
  .row:hover {{ background: rgba(255,255,255,0.55); }}
  .row .did {{ font-family: var(--f-mono); font-size: 12px; color: var(--ink-mid); }}
  .row .ttl a {{ font-family: var(--f-head); font-weight: 400; font-size: 17px; color: var(--ink); text-decoration: none; }}
  .row .ttl a:hover, .row .ttl a:focus-visible {{ text-decoration: underline; text-underline-offset: 3px; }}
  .row .meta {{ font-size: 13px; color: var(--ink-soft); }}
  .row .meta .oq {{ color: var(--flag); font-family: var(--f-mono); font-size: 11.5px; }}
  .row .meta .ver {{ font-family: var(--f-mono); font-size: 11.5px; }}
  .row .go {{ display: flex; gap: 14px; justify-content: flex-end; }}
  .row .go a {{ font-family: var(--f-mono); font-size: 11px; letter-spacing: 0.08em; text-transform: uppercase; color: var(--ink-mid); text-decoration: none; border-bottom: 1px solid var(--rule); padding-bottom: 2px; }}
  .row .go a:hover, .row .go a:focus-visible {{ color: var(--ink); border-bottom-color: var(--ink); }}
  @media (max-width: 860px) {{
    main, .mast-in {{ padding-left: 22px; padding-right: 22px; }}
    .mast h1 {{ font-size: 30px; }}
    .row {{ grid-template-columns: 1fr; gap: 4px; padding: 14px 0; }}
    .row .go {{ justify-content: flex-start; margin-top: 6px; }}
  }}
  footer {{ border-top: 1px solid var(--rule); background: var(--band); color: #93928B; }}
  footer .in {{ max-width: 1120px; margin: 0 auto; padding: 24px 40px; font-size: 11.5px; line-height: 1.8; display: flex; justify-content: space-between; gap: 24px; flex-wrap: wrap; }}
  footer b {{ color: #EDEBE5; font-weight: 500; font-family: var(--f-head); letter-spacing: 0.06em; }}
  footer .mono {{ font-family: var(--f-mono); font-size: 11px; }}
</style>
</head>
<body>
<header class="mast">
  <div class="mast-in">
    <span class="co">{COMPANY}</span>
    <h1>Operations Library</h1>
    <p>{blurb}</p>
    <div class="tally">
      <div><span>Documents</span><b>{n_docs}</b></div>
      <div><span>Issued</span><b>{issued}</b></div>
      <div><span>Version</span><b>{library_version}</b></div>
      <div><span>Open questions</span><b>{n_open}</b></div>
    </div>
  </div>
</header>

<main>
  <div class="howto">
    <span class="lbl">Reading these</span>
    <p><b>Open</b> gives you the working version &mdash; tick-able checklists, expandable branches. <b>PDF</b> is the print copy for marking up.</p>
    <p>Anything marked <span class="amber">open</span> is a question we need answered, not an oversight. Nothing was invented to fill a gap.</p>
    <p>The sign-off block at the foot of each document is what locks it once your team is happy.</p>
  </div>

  <div class="filters" id="filters">
    <span class="lbl">Filter</span>
    <button class="chip" data-f="all" aria-pressed="true">Everything</button>
{chr(10).join(f'    <button class="chip" data-f="{k}" aria-pressed="false">{lbl}</button>' for k, lbl in GROUPS)}
  </div>

  <div id="groups"></div>
</main>

<footer>
  <div class="in">
    <div><b>{COMPANY_LTD}</b><br><span class="mono">Licence {LICENCE}</span> &nbsp;·&nbsp; Service 24/7, 365</div>
    <div>{KELOWNA}<br>{SURREY}</div>
    <div class="mono">Operations Library &nbsp;·&nbsp; v{library_version} &nbsp;·&nbsp; {issued}<br>{SITE}</div>
  </div>
</footer>

<script>
const DOCS = {json.dumps(rows, ensure_ascii=False, indent=2)};
const GROUPS = {groups_js};
function esc(s) {{ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;'); }}
function row(x) {{
  return '<div class="row">'
    + '<span class="did">' + x.id + '</span>'
    + '<span class="ttl"><a href="' + x.f + '.html">' + esc(x.t) + '</a></span>'
    + '<span class="meta">' + esc(x.o) + ' &nbsp;·&nbsp; <span class="oq">' + x.q + ' open</span></span>'
    + '<span class="go"><a href="' + x.f + '.html">Open</a><a href="' + x.f + '.pdf">PDF</a></span>'
    + '</div>';
}}
function render(filter) {{
  var html = "";
  GROUPS.filter(function(g) {{ return filter === "all" || g.k === filter; }}).forEach(function(g) {{
    var docs = DOCS.filter(function(x) {{ return x.d === g.k; }});
    if (!docs.length) return;
    html += '<section class="group"><h2><b>' + g.label + '</b>' + docs.length + '</h2>'
         + '<div class="rows">' + docs.map(row).join("") + '</div></section>';
  }});
  document.getElementById("groups").innerHTML = html;
}}
document.getElementById("filters").addEventListener("click", function(e) {{
  var b = e.target.closest(".chip"); if (!b) return;
  document.querySelectorAll("#filters .chip").forEach(function(c) {{ c.setAttribute("aria-pressed", String(c === b)); }});
  render(b.dataset.f);
}});
render("all");
</script>
</body>
</html>
"""


# ==========================================================================
# Helpers
# ==========================================================================
def file_stem(d: dict) -> str:
    return f'{d["docId"]}-{d.get("fileSlug") or "Document"}-v{d["version"]}'


def src_path(doc_id: str) -> Path:
    return SRC_DIR / f"{doc_id}.json"


def load_src(doc_id: str) -> dict:
    p = src_path(doc_id)
    if not p.exists():
        sys.exit(f"no source for {doc_id}: {p}\nRun: python scripts/build_genesis_sop.py extract --all")
    return json.loads(p.read_text(encoding="utf-8"))


def save_src(d: dict) -> Path:
    p = src_path(d["docId"])
    assert_no_legacy_segment(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return p


def all_sources() -> list[dict]:
    return [json.loads(p.read_text(encoding="utf-8")) for p in sorted(SRC_DIR.glob("GC-*.json"))]


def visible_text(html_text: str) -> str:
    """Reader-visible text of masthead + main. The footer and <title> are
    regenerated on render (the issued files were inconsistent there), the
    nav is derived from the sections, so none of those count as content."""
    s = BeautifulSoup(html_text, "lxml")
    for t in s(["script", "style", "nav", "footer", "title"]):
        t.decompose()
    for t in s.select(".pfoot"):
        t.decompose()
    for div in s.select("dl.facts > div"):  # Issued / Next review cells are normalised on render
        if div.find("dt") and div.find("dt").get_text(strip=True) in ("Issued", "Next review"):
            div.decompose()
    txt = s.get_text(" ")
    txt = txt.replace("\xa0", " ")
    return re.sub(r"\s+", " ", txt).strip()


def write_html(d: dict, out_dir: Path, pdf: bool = False) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{file_stem(d)}.html"
    assert_no_legacy_segment(out)
    out.write_text(render_doc(d), encoding="utf-8")
    if pdf:
        subprocess.run([sys.executable, str(PDF_HELPER), str(out), str(out.with_suffix(".pdf"))], check=True)
    return out


def index_owners_from_issued() -> dict[str, str]:
    """Short owner strings as shown on the v1.0 index page."""
    p = FINAL_DIR / "00-INDEX-Genesis-SOP-Library-v1.0.html"
    if not p.exists():
        return {}
    t = p.read_text(encoding="utf-8")
    return {m.group(1): htmlmod.unescape(m.group(2))
            for m in re.finditer(r'\{id:"([^"]+)",t:"[^"]*",d:"[^"]*",o:"([^"]*)"', t)}


# ==========================================================================
# Commands
# ==========================================================================
def cmd_extract(a) -> None:
    owners = index_owners_from_issued()
    files = sorted(FINAL_DIR.glob("GC-*-v*.html"))
    if a.doc_ids:
        files = [f for f in files if any(f.name.startswith(x) for x in a.doc_ids)]
    n = 0
    for f in files:
        d = parse_doc(f.read_text(encoding="utf-8"), f.stem)
        if d["docId"] in owners:
            d["indexOwner"] = owners[d["docId"]]
        target = src_path(d["docId"])
        if target.exists() and not a.force:
            print(f"  skip  {d['docId']}  (source exists; --force to overwrite)")
            continue
        save_src(d)
        n += 1
        print(f"  wrote {d['docId']:24} v{d['version']}  {len(d['sections'])} sections  {open_count(d):3} open")
    print(f"{n} source files in {SRC_DIR}")


def cmd_verify(a) -> None:
    files = sorted(FINAL_DIR.glob("GC-*-v*.html"))
    bad = 0
    for f in files:
        orig = f.read_text(encoding="utf-8")
        d = parse_doc(orig, f.stem)
        out = render_doc(d)
        d2 = parse_doc(out, f.stem)
        # structural equality after a second parse (ignoring fields regenerated on render)
        strip = lambda x: {k: v for k, v in x.items() if k not in ("opdoc", "fileSlug", "indexOwner")}
        struct_ok = strip(d) == strip(d2)
        t1, t2 = visible_text(orig), visible_text(out)
        text_ok = t1 == t2
        raw = sum(1 for s in d["sections"] for b in s["blocks"] if b["t"] == "raw")
        flag = "OK " if (struct_ok and text_ok) else "DIFF"
        if flag == "DIFF":
            bad += 1
        print(f"  {flag}  {d['docId']:24} struct={'ok' if struct_ok else 'DIFF'} text={'ok' if text_ok else 'DIFF'} raw-blocks={raw}")
        if not text_ok and a.show:
            i = next((i for i, (x, y) in enumerate(zip(t1, t2)) if x != y), min(len(t1), len(t2)))
            print(f"       issued:   ...{t1[max(0, i - 70):i + 90]}")
            print(f"       rendered: ...{t2[max(0, i - 70):i + 90]}")
    print(f"{len(files) - bad} of {len(files)} documents round-trip cleanly "
          "(masthead + body text identical; footer and <title> are normalised on render)")
    if bad:
        sys.exit(1)


def cmd_render(a) -> None:
    out_dir = Path(a.out) if a.out else DRAFT_DIR / "Rendered"
    ids = a.doc_ids or [d["docId"] for d in all_sources()]
    for doc_id in ids:
        d = load_src(doc_id)
        p = write_html(d, out_dir, pdf=a.pdf)
        print(f"  {p}")


def cmd_reissue(a) -> None:
    d = load_src(a.doc_id)
    old = d["version"]
    d["version"] = a.version
    d["issued"] = a.date
    y, m, day = (int(x) for x in a.date.split("-"))
    d["review"] = f"{y + 1:04d}-{m:02d}-{day:02d}"
    d.setdefault("changeLog", [])
    if not any(c["version"] == old for c in d["changeLog"]):
        d["changeLog"].append({"version": old, "date": d.get("firstIssued", "2026-08-10"),
                               "summary": "First issue, out for team review."})
    d["changeLog"].append({"version": a.version, "date": a.date, "summary": a.note})
    if a.strip:
        d["strip"] = a.strip
    # keep the file slug; the version suffix changes on render
    p = save_src(d)
    print(f"  {a.doc_id}: v{old} -> v{a.version}, issued {a.date}, review {d['review']}")
    print(f"  source: {p}")
    if not a.no_render:
        out = write_html(d, DRAFT_DIR / f"v{a.version}", pdf=a.pdf)
        print(f"  draft:  {out}")


def plain(html_text: str) -> str:
    return BeautifulSoup(html_text, "lxml").get_text(" ").replace("\xa0", " ").strip()


def open_items(d: dict) -> list[dict]:
    for s in d["sections"]:
        for b in s["blocks"]:
            if b["t"] == "questions":
                return b["items"]
    return []


def cmd_questions(a) -> None:
    """List open questions, one line each, across one document or the library.
    Filter by who must answer (--who Tanya) to build an agenda for a 1:1."""
    docs = [load_src(x) for x in a.doc_ids] if a.doc_ids else all_sources()
    total = 0
    for d in docs:
        rows = [(i, q) for i, q in enumerate(open_items(d), 1)
                if not a.who or a.who.lower() in plain(q["who"]).lower()]
        if not rows:
            continue
        print(f"\n{d['docId']}  {plain(d['title'])}  (v{d['version']})")
        for i, q in rows:
            total += 1
            print(f"  {i:2}  [{plain(q['k']):7}]  {plain(q['html'])}\n        -> {plain(q['who'])}")
    print(f"\n{total} open question(s)")


def cmd_answer(a) -> None:
    """Close one open question: record who answered, when, and what; remove it
    from section 9; report the inline flags that now need a text edit."""
    d = load_src(a.doc_id)
    items = open_items(d)
    hits = [(i, q) for i, q in enumerate(items) if a.q.lower() in plain(q["html"]).lower()] \
        if not a.q.isdigit() else [(int(a.q) - 1, items[int(a.q) - 1])]
    if len(hits) != 1:
        sys.exit(f"'{a.q}' matches {len(hits)} questions; use the number from `questions {a.doc_id}`")
    i, q = hits[0]
    d.setdefault("answers", []).append({
        "question": plain(q["html"]), "kind": plain(q["k"]), "askedOf": plain(q["who"]),
        "answer": a.answer, "by": a.by, "date": a.date,
        "confidence": a.confidence, "source": a.source or "",
    })
    del items[i]
    save_src(d)
    print(f"  closed  {a.doc_id} q{i + 1}: {plain(q['html'])[:90]}")
    print(f"  answer  {a.by}, {a.date} ({a.confidence}): {a.answer}")
    # inline flags that reference section 9 or share a keyword with the question
    words = {w for w in re.findall(r"[a-z]{5,}", plain(q["html"]).lower())}
    flags = []
    for s in d["sections"]:
        if s["id"] == "open":
            continue
        blob = json.dumps(s, ensure_ascii=False).replace('\\"', '"')
        for m in re.finditer(r'<span class="flag">(.*?)</span>', blob):
            txt = plain(htmlmod.unescape(m.group(1)))
            if words & set(re.findall(r"[a-z]{5,}", txt.lower())):
                flags.append(f"§{s['id']}: {txt}")
    if flags:
        print("  inline flags to edit in the source (remove the flag, write the answer into the step):")
        for f in flags:
            print(f"    - {f}")
    print(f"  remaining open: {len(items)}")


def cmd_apply_asks(a) -> None:
    """Store the conversational phrasing of each open question in its source.
    The data file is keyed by docId and question number (as `questions` lists
    them); the terse August wording stays as the reference line."""
    path = Path(a.file) if a.file else WS / "scripts" / "data" / "genesis_sop_asks.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    applied = missing = 0
    for d in all_sources():
        asks = {x["n"]: x["ask"] for x in data.get(d["docId"], [])}
        items = open_items(d)
        for i, q in enumerate(items, 1):
            if i in asks:
                q["ask"] = asks[i]
                applied += 1
            else:
                missing += 1
                print(f"  no ask for {d['docId']} q{i}: {plain(q['html'])[:80]}")
        save_src(d)
    print(f"{applied} asks applied, {missing} questions without one")


def cmd_index(a) -> None:
    docs = all_sources()
    versions = sorted({d["version"] for d in docs}, key=lambda v: [int(x) for x in v.split(".")])
    lib_version = versions[-1] if len(versions) == 1 else f"{versions[0]}&ndash;{versions[-1]}"
    issued = max(d["issued"] for d in docs)
    out_dir = Path(a.out) if a.out else DRAFT_DIR / "Rendered"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"00-INDEX-Genesis-SOP-Library-v{versions[-1]}.html"
    assert_no_legacy_segment(out)
    out.write_text(render_index(docs, lib_version, issued), encoding="utf-8")
    print(f"  {out}")


def cmd_new(a) -> None:
    today = dt.date.today().isoformat()
    domain = a.domain.upper()
    kind = "DOC" if "-DOC-" in a.doc_id else "SOP"
    open_q = lambda txt, who: {"k": "Decide", "html": txt, "who": who}
    d = {
        "docId": a.doc_id, "kind": kind, "title": a.title, "standfirst": "One sentence on what this procedure protects.",
        "domain": domain, "version": "0.1", "issued": today, "review": "",
        "fileSlug": re.sub(r"[^A-Za-z0-9]+", "-", a.title).strip("-"),
        "indexOwner": a.owner or "Owner — open",
        "strip": "<b>Draft.</b> Amber items are open questions &mdash; answers close them.",
        "facts": [
            {"label": "Owner", "value": a.owner or '<span class="flag">Open &mdash; owner</span>'},
            {"label": "Approver", "value": "Trent &mdash; CGO"},
            {"label": "Who runs it", "value": '<span class="flag">Open</span>'},
            {"label": "When", "value": '<span class="flag">Open &mdash; trigger</span>'},
            {"label": "Mode", "value": "Read&ndash;Do"},
        ],
        "sections": [
            {"id": "purpose", "title": "Purpose", "blocks": [
                {"t": "lead", "html": "What this procedure protects, in one plain sentence."},
                {"t": "p", "html": "Why it exists: the failure it prevents, with the evidence that it happens today."}]},
            {"id": "scope", "title": "Scope", "blocks": [
                {"t": "scope", "in": [{"t": "p", "html": "Who and what this applies to, both offices."}],
                 "out_label": "Not this SOP", "out": ["Adjacent work &rarr; GC-SOP-XXX-000"]}]},
            {"id": "roles", "title": "Roles", "blocks": [
                {"t": "table", "cls": [], "head": ["Activity", "Does it", "Accountable", "Consulted", "Informed"],
                 "rows": [[{"html": "Step or decision"}, {"html": "Role"}, {"html": "Trent"}, {"html": "&mdash;"}, {"html": "&mdash;"}]]}]},
            {"id": "kit", "title": "Kit", "blocks": [{"t": "ul", "items": ["Tool, form or system this procedure needs"]}]},
            {"id": "safety", "title": "Safety", "blocks": [
                {"t": "p", "html": "No energized work, height, or lockout in this procedure. Otherwise GC-SOP-SAFETY-001 applies."}]},
            {"id": "proc", "title": "Procedure", "blocks": [
                {"t": "steps", "steps": [
                    {"n": "01", "act": "First action, as an imperative sentence.", "sub": '<span class="m">When</span> Detail, measurement, or branch.'},
                    {"n": "02", "act": "Second action.", "sub": ""}]}]},
            {"id": "check", "title": "Checklist", "blocks": [
                {"t": "checklist", "title": "Before this step closes", "key": "A",
                 "items": [{"id": "c1", "html": "Killer item one"}, {"id": "c2", "html": "Killer item two"}],
                 "reset": "Reset for next job"}]},
            {"id": "targets", "title": "Targets", "blocks": [
                {"t": "table", "cls": [], "head": [], "rows": [[{"html": "Measure"}, {"html": "target", "cls": ["num-col"]}]]}]},
            {"id": "open", "title": "Open questions", "blocks": [
                {"t": "questions", "items": [open_q("The decision this draft cannot make on its own.", "Trent")]}]},
            {"id": "links", "title": "Related", "blocks": [
                {"t": "links", "items": [{"id": "GC-SOP-XXX-000", "html": "How the two connect"}]}]},
            {"id": "sign", "title": "Sign-off", "blocks": [{"t": "signoff"}]},
        ],
        "changeLog": [],
        "opdoc": {"docId": a.doc_id, "kind": kind, "title": a.title, "domain": domain, "tier": 2, "pain": "",
                  "mode": "READ_DO", "status": "Draft", "version": "0.1", "ownerName": a.owner or "",
                  "approverName": "Trent (CGO)", "cycleTime": "", "trigger": "", "cadence": "",
                  "crossLinks": [], "openQuestions": []},
    }
    if src_path(a.doc_id).exists() and not a.force:
        sys.exit(f"source exists: {src_path(a.doc_id)} (--force to overwrite)")
    p = save_src(d)
    out = write_html(d, DRAFT_DIR / "v0.1")
    print(f"  source: {p}\n  draft:  {out}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("extract", help="issued HTML -> JSON sources")
    p.add_argument("doc_ids", nargs="*")
    p.add_argument("--all", action="store_true")
    p.add_argument("--force", action="store_true")
    p.set_defaults(fn=cmd_extract)

    p = sub.add_parser("verify", help="round-trip every issued document")
    p.add_argument("--show", action="store_true", help="print text diffs")
    p.set_defaults(fn=cmd_verify)

    p = sub.add_parser("render", help="JSON sources -> HTML (+PDF)")
    p.add_argument("doc_ids", nargs="*")
    p.add_argument("--out")
    p.add_argument("--pdf", action="store_true")
    p.set_defaults(fn=cmd_render)

    p = sub.add_parser("reissue", help="bump version, add change-log entry, render draft")
    p.add_argument("doc_id")
    p.add_argument("--version", required=True)
    p.add_argument("--date", required=True, help="YYYY-MM-DD")
    p.add_argument("--note", required=True, help="change-log summary")
    p.add_argument("--strip", help="status strip text (HTML allowed)")
    p.add_argument("--pdf", action="store_true")
    p.add_argument("--no-render", action="store_true")
    p.set_defaults(fn=cmd_reissue)

    p = sub.add_parser("questions", help="list open questions (optionally by who must answer)")
    p.add_argument("doc_ids", nargs="*")
    p.add_argument("--who", help="filter by answerer, e.g. Tanya")
    p.set_defaults(fn=cmd_questions)

    p = sub.add_parser("answer", help="close one open question with a recorded answer")
    p.add_argument("doc_id")
    p.add_argument("q", help="question number from `questions`, or a unique substring")
    p.add_argument("--answer", required=True)
    p.add_argument("--by", required=True, help="who answered, e.g. Tanya")
    p.add_argument("--date", required=True, help="YYYY-MM-DD")
    p.add_argument("--confidence", default="High", choices=["Very High", "High", "Medium"])
    p.add_argument("--source", help="transcript, meeting or file the answer came from")
    p.set_defaults(fn=cmd_answer)

    p = sub.add_parser("apply-asks", help="store conversational question phrasing in the sources")
    p.add_argument("--file", help="asks JSON (default scripts/data/genesis_sop_asks.json)")
    p.set_defaults(fn=cmd_apply_asks)

    p = sub.add_parser("index", help="rebuild the library index from sources")
    p.add_argument("--out")
    p.set_defaults(fn=cmd_index)

    p = sub.add_parser("new", help="scaffold a new SOP source")
    p.add_argument("doc_id")
    p.add_argument("title")
    p.add_argument("domain", help="OFFICE | PM | FIELD | SERVICE | ESTIMATING | SAFETY | GOVERNANCE")
    p.add_argument("--owner")
    p.add_argument("--force", action="store_true")
    p.set_defaults(fn=cmd_new)

    a = ap.parse_args()
    for path in (SRC_DIR, DRAFT_DIR, FINAL_DIR):
        assert_no_legacy_segment(path)
    a.fn(a)


if __name__ == "__main__":
    main()
