"""
Build the one-page guide to the Genesis Operations Library pipeline: what
the library is, how a procedure gets reissued, who does what between TSCA,
JIRAH and Genesis, and where the files live.

Audience: Joshua (owner of the process) and the TSCA SOP team (Amy
Straforelli, Brooklynn Snee, Sophia Bryenton, Elizabeth Elaine). Written in
plain language at the same reading level as the TSCA statement of work.

Output: 08 - Monthly Retainer/SOP and Job Desc/Genesis-SOP-Library-How-It-Is-Built-v1.html
Run:    python scripts/build_genesis_sop_guide.py
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))
from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore  # noqa: E402

SOP_ROOT = ACTIVE_CLIENTS / "Genesis Systems" / "08 - Monthly Retainer" / "SOP and Job Desc"
OUT = SOP_ROOT / "Genesis-SOP-Library-How-It-Is-Built-v1.html"
assert_no_legacy_segment(OUT)

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Genesis SOP Library — How It Is Built</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500&family=Lato:wght@300;400;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
  :root { --paper:#F5F3EF; --surface:#fff; --ink:#23241F; --ink-mid:#5C5E57; --ink-soft:#8E9089; --rule:#DDD9D1; --rule-soft:#EBE8E2; --band:#22231F; --brand:#FF001B; --flag:#8A6A1F; --flag-bg:#F9F2DF;
    --f-head:'Rubik',-apple-system,'Segoe UI',sans-serif; --f-body:'Lato',-apple-system,'Segoe UI',sans-serif; --f-mono:'JetBrains Mono',Consolas,monospace; }
  * { box-sizing:border-box; }
  body { margin:0; background:var(--paper); color:var(--ink); font-family:var(--f-body); font-size:15px; line-height:1.6; }
  .mast { background:var(--band); color:#EDEBE5; border-bottom:2px solid var(--brand); }
  .mast-in { max-width:960px; margin:0 auto; padding:26px 40px 24px; }
  .mast .co { font-family:var(--f-head); font-weight:500; font-size:13px; letter-spacing:.2em; text-transform:uppercase; }
  .mast h1 { font-family:var(--f-head); font-weight:400; font-size:34px; margin:10px 0 8px; color:#FCFBF8; }
  .mast p { margin:0; color:#B9B7AE; font-size:16px; font-weight:300; max-width:62ch; }
  main { max-width:960px; margin:0 auto; padding:34px 40px 70px; }
  h2 { font-family:var(--f-mono); font-weight:500; font-size:11px; letter-spacing:.16em; text-transform:uppercase; color:var(--ink-soft); margin:38px 0 14px; padding-bottom:8px; border-bottom:1px solid var(--rule); }
  h2:first-child { margin-top:0; }
  p { margin:0 0 12px; max-width:70ch; }
  .lead { font-size:17px; font-weight:300; max-width:64ch; }
  ol, ul { margin:0 0 14px; padding-left:20px; max-width:70ch; } li { margin-bottom:7px; }
  .flag { font-family:var(--f-mono); font-size:10px; letter-spacing:.08em; text-transform:uppercase; color:var(--flag); background:var(--flag-bg); padding:2px 7px; white-space:nowrap; }
  .m { font-family:var(--f-mono); font-size:12.5px; color:var(--ink); border-bottom:1px solid var(--rule); white-space:nowrap; }
  table { width:100%; border-collapse:collapse; font-size:14px; margin-bottom:10px; }
  th { text-align:left; font-family:var(--f-mono); font-weight:500; font-size:9.5px; letter-spacing:.13em; text-transform:uppercase; color:var(--ink-soft); padding:0 12px 8px 0; border-bottom:1px solid var(--ink); }
  td { padding:10px 12px 10px 0; vertical-align:top; border-bottom:1px solid var(--rule-soft); }
  .steps { border-top:1px solid var(--rule); max-width:72ch; }
  .step { display:grid; grid-template-columns:42px 1fr; gap:0 16px; padding:14px 0; border-bottom:1px solid var(--rule-soft); }
  .step .n { font-family:var(--f-mono); font-size:13px; color:var(--ink-soft); padding-top:2px; }
  .step .act { font-size:15.5px; margin:0; }
  .step .sub { font-size:13.5px; color:var(--ink-mid); margin:4px 0 0; }
  footer { border-top:1px solid var(--rule); background:var(--band); color:#93928B; font-size:11.5px; }
  footer .in { max-width:960px; margin:0 auto; padding:18px 40px; display:flex; justify-content:space-between; gap:20px; flex-wrap:wrap; }
  @media print { @page { size:Letter; margin:.7in; } body { background:#fff; font-size:11.5px; } .mast-in, main { padding-left:0; padding-right:0; } h2 { page-break-after:avoid; } .step, tr { page-break-inside:avoid; } }
</style>
</head>
<body>
<header class="mast"><div class="mast-in">
  <span class="co">Genesis Building Controls &middot; Operations Library</span>
  <h1>How a procedure is built, answered and reissued</h1>
  <p>One page for the people touching the library: the TSCA SOP team, JIRAH, and the Genesis owners who sign each document off.</p>
</div></header>
<main>
  <h2>01 What the library is</h2>
  <p class="lead">Twenty documents, issued 10 August 2026: nineteen procedures and one authority matrix. Every one is out for team review and carries open questions, 150 in all.</p>
  <p>Each document has the same eleven parts in the same order: Purpose, Scope, Roles, Kit, Safety, Procedure, Checklist, Targets, Open questions, Related, Sign-off. The authority matrix is the one exception, with seven parts. Anything marked <span class="flag">Open &mdash; &sect;9</span> is a question that still needs an answer from someone at Genesis. Nothing in a procedure was invented to fill a gap, and nothing should be.</p>
  <p>A document is not finished until the Genesis owner named in its masthead has signed the block at the foot. Until then it is a working draft, whatever its version number says.</p>

  <h2>02 Where the files live</h2>
  <table>
    <thead><tr><th>Folder</th><th>What is in it</th><th>Who writes there</th></tr></thead>
    <tbody>
      <tr><td><span class="m">Final SOPs\</span></td><td>The issued documents, HTML and PDF, plus the library index. The copy Genesis reads.</td><td>JIRAH only, at issue</td></tr>
      <tr><td><span class="m">SOP Source\</span></td><td>One structured source file per document. This is where edits are made. The HTML is generated from it and is never hand-edited.</td><td>JIRAH</td></tr>
      <tr><td><span class="m">Draft SOPs\v1.1\</span></td><td>Reissued drafts awaiting Genesis review, one folder per version.</td><td>JIRAH, from the sources</td></tr>
      <tr><td><span class="m">Draft SOPs\Rendered\</span></td><td>A regenerated copy of the whole library. Useful for checking; not the issued copy.</td><td>Generated</td></tr>
      <tr><td><span class="m">Genesis-SOP-Team-Question-Packs-2026-08-10.md</span></td><td>The 150 open questions sorted by the person who can answer them, each one citing the document it unlocks.</td><td>TSCA records answers against it</td></tr>
      <tr><td><span class="m">Draft SOPs\00 - Genesis-SOP-Clarification-Workbook-v1.html</span></td><td>The same questions in workbook form, for working sessions with Genesis staff.</td><td>TSCA</td></tr>
    </tbody>
  </table>

  <h2>03 How an answer becomes a reissued procedure</h2>
  <div class="steps">
    <div class="step"><div class="n">01</div><div><p class="act">TSCA gets the answer from the Genesis person named in the question pack.</p><p class="sub">Record who answered, the date, and the answer in their words. An answer with no name and date is not an answer.</p></div></div>
    <div class="step"><div class="n">02</div><div><p class="act">TSCA writes the change the answer causes, in plain language, against the document and section it touches.</p><p class="sub">Example: "GC-SOP-PM-003, step 02 and &sect;9: material bought but not installed is valued at cost. Tanya, 28 Nov." One line per closed question. Send the batch to Joshua.</p></div></div>
    <div class="step"><div class="n">03</div><div><p class="act">JIRAH edits the source file: the step text changes, the inline flag comes off, the question leaves &sect;9.</p><p class="sub">Only the parts the answer touches change. Accepted wording elsewhere stays as it is.</p></div></div>
    <div class="step"><div class="n">04</div><div><p class="act">JIRAH reissues the document as the next version, with a change log.</p><p class="sub">The version, issue date and next-review date move. A Change log section appears before Sign-off listing every version and what changed. The earlier sign-off no longer applies; the new version needs its own.</p></div></div>
    <div class="step"><div class="n">05</div><div><p class="act">Genesis owner reviews the draft, then signs it.</p><p class="sub">Signed copies go to Final SOPs and the library index updates its open-question count. "Delivered" means signed, nothing less.</p></div></div>
  </div>

  <h2>04 Rules that keep the library honest</h2>
  <ul>
    <li><b>Every open question stays visible until it is closed.</b> The amber flag is the point. Do not reword a question away; close it with an answer or leave it.</li>
    <li><b>Say how sure you are.</b> A single interview is Medium confidence. Two sources that agree, or a document that confirms the interview, is High. Note it in the batch you send.</li>
    <li><b>Numbers beat adjectives.</b> A target is a figure and a date. "Soon" and "most" are not targets.</li>
    <li><b>No blanks in a finished-looking document.</b> If something is unknown, it is an open question in &sect;9, not a placeholder.</li>
    <li><b>Owners are seats, named.</b> Every procedure names the person who owns it today and the role that owns it after them.</li>
    <li><b>The PDF is uncontrolled.</b> The HTML in Final SOPs is the document of record until the Ops Tool's library module goes live; the sources are kept structured so they load there without rework.</li>
  </ul>

  <h2>05 Who does what</h2>
  <table>
    <thead><tr><th>TSCA SOP team</th><th>JIRAH</th><th>Genesis</th></tr></thead>
    <tbody><tr>
      <td>Map the 20 documents (PR0). Get 90 of the 150 questions answered and recorded (PR1, by 4 Dec). Test three procedures on real work in one region (PR2). Build the growth RACI (PR3).</td>
      <td>Hold the sources. Apply TSCA's recorded answers. Reissue versions with change logs. Keep the index current. Decide what is in scope.</td>
      <td>Answer the questions asked of them. Review each reissued draft. Sign the documents they own. Tell JIRAH when a procedure does not match how the work is actually done.</td>
    </tr></tbody>
  </table>
</main>
<footer><div class="in"><div><b>JIRAH Growth Partners</b> for Genesis Building Controls Ltd.</div><div>Operations Library guide &middot; v1 &middot; 2026-11-25</div></div></footer>
</body>
</html>
"""


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(HTML, encoding="utf-8")
    print(f"  {OUT}")
    if "--open" in sys.argv:
        subprocess.Popen(["cmd", "/c", "start", "chrome", str(OUT)], shell=False)


if __name__ == "__main__":
    main()
