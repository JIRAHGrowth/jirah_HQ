r"""
Per-person question sheets for the Genesis SOP answer sessions.

One sheet per Genesis answerer (Trent, Lance, Tanya, Derrick, Trevor, ...),
generated from the JSON sources in SOP Source\ so every question carries the
same id (docId + number) that `build_genesis_sop.py answer` closes against.

Each question is shown with its context so the person answering does not
need the SOP open beside them:
  * the procedure's purpose, once per group;
  * the fuller wording of the question as it was first raised in August;
  * where it sits in the procedure, with what the draft says there today.

Audience: the TSCA student leading the session and the Genesis person
answering. Printed and taken into the room; the student writes the answer on
the lines, ticks the confidence, and the sheet becomes the answer batch.

Output (both locations, so the students see the same files JIRAH works from):
  08 - Monthly Retainer/SOP and Job Desc/Draft SOPs/Question Sheets/
  11 - TSCA/SOP and Job Desc/Draft SOPs/Question Sheets/
Run:
  python scripts/build_genesis_sop_question_sheets.py [Tanya Trevor ...] [--pdf] [--open]
"""
from __future__ import annotations

import datetime as dt
import html as htmlmod
import re
import shutil
import subprocess
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))
import build_genesis_sop as B  # type: ignore  # noqa: E402
from _paths import assert_no_legacy_segment  # type: ignore  # noqa: E402

OUT_DIR = B.DRAFT_DIR / "Question Sheets"
TSCA_SOP = B.GENESIS / "11 - TSCA" / "SOP and Job Desc"
TSCA_OUT = TSCA_SOP / "Draft SOPs" / "Question Sheets"
GUIDE = B.SOP_ROOT / "Genesis-SOP-Library-How-It-Is-Built-v1.html"
TODAY = dt.date.today().isoformat()

PEOPLE = {
    "Trent": ["trent"], "Lance": ["lance"], "Tanya": ["tanya"], "Derrick": ["derrick"],
    "Trevor": ["trevor"], "Nathan": ["nathan"], "Mike": ["mike"], "Charles": ["charles"],
    "Hayden": ["hayden", "jack"], "Safety Rep": ["safety"], "RMs": ["rms", "regional"],
}
ROLE = {
    "Trent": "Chief Growth Officer, owner", "Lance": "Regional Manager, Okanagan",
    "Tanya": "Office Manager", "Derrick": "Regional Manager, Metro Vancouver",
    "Trevor": "Lead Estimator", "Nathan": "Service and Warranty Lead", "Mike": "Technical authority",
    "Charles": "Lead Foreman", "Hayden": "Foreman", "Safety Rep": "Safety Representative (seat open)",
    "RMs": "Regional Managers, jointly",
}
KIND_HELP = {
    "Decide": "a choice only you can make; the draft is waiting on it",
    "Gap": "tell us how it is actually done today; the draft has a hole there",
    "Confirm": "yes or no to something the draft assumed",
}
KIND_LABEL = {"Decide": "Your call", "Gap": "How it works today", "Confirm": "Did we get this right?"}


def kind_label(k: str) -> str:
    k = B.plain(k)
    return KIND_LABEL.get(k, k)
SECTION_NAMES = {"purpose": "Purpose", "scope": "Scope", "roles": "Roles", "kit": "Kit", "safety": "Safety",
                 "proc": "Procedure", "check": "Checklist", "targets": "Targets", "links": "Related",
                 "matrix": "The matrix", "gov": "Governance"}

CSS = """
  :root { --paper:#F5F3EF; --surface:#fff; --ink:#23241F; --mid:#5C5E57; --soft:#8E9089; --rule:#DDD9D1; --rule-soft:#EBE8E2; --band:#22231F; --brand:#FF001B; --flag:#8A6A1F; --flag-bg:#F9F2DF;
    --f-head:'Rubik',-apple-system,'Segoe UI',sans-serif; --f-body:'Lato',-apple-system,'Segoe UI',sans-serif; --f-mono:'JetBrains Mono',Consolas,monospace; }
  * { box-sizing:border-box; }
  body { margin:0; background:var(--paper); color:var(--ink); font-family:var(--f-body); font-size:14px; line-height:1.5; }
  .mast { background:var(--band); color:#EDEBE5; border-bottom:2px solid var(--brand); }
  .in { max-width:920px; margin:0 auto; padding:22px 36px; }
  .co { font-family:var(--f-head); font-weight:500; font-size:12px; letter-spacing:.2em; text-transform:uppercase; }
  h1 { font-family:var(--f-head); font-weight:400; font-size:30px; margin:8px 0 4px; color:#FCFBF8; }
  .mast p { margin:0; color:#B9B7AE; font-size:15px; font-weight:300; max-width:70ch; }
  .facts { display:flex; gap:28px; flex-wrap:wrap; border-top:1px solid #3A3B36; margin-top:16px; padding-top:12px; }
  .facts div span { display:block; font-family:var(--f-mono); font-size:9px; letter-spacing:.14em; text-transform:uppercase; color:#85847C; }
  .facts div b { font-family:var(--f-head); font-weight:400; font-size:18px; color:#FCFBF8; }
  main { max-width:920px; margin:0 auto; padding:22px 36px 60px; }
  .how { border-left:2px solid var(--rule); padding:2px 0 2px 16px; margin-bottom:26px; font-size:13.5px; color:var(--mid); max-width:78ch; }
  .how b { color:var(--ink); } .how p { margin:0 0 6px; }
  .grp { margin-top:34px; page-break-before:always; }
  .grp:first-of-type { page-break-before:auto; }
  h2 { font-family:var(--f-mono); font-weight:500; font-size:10.5px; letter-spacing:.16em; text-transform:uppercase; color:var(--soft); margin:0 0 4px; padding-bottom:6px; border-bottom:1px solid var(--rule); }
  h2 b { color:var(--ink); font-weight:500; }
  .ttl { font-family:var(--f-head); font-size:18px; margin:4px 0 6px; }
  .about { background:var(--surface); border:1px solid var(--rule); padding:12px 16px; margin:0 0 14px; font-size:13.5px; color:var(--mid); max-width:none; }
  .about b { color:var(--ink); }
  .about p { margin:0 0 5px; max-width:none; } .about p:last-child { margin:0; }
  .q { display:grid; grid-template-columns:118px 1fr; gap:0 16px; padding:14px 0 16px; border-bottom:1px solid var(--rule-soft); page-break-inside:avoid; }
  .id { font-family:var(--f-mono); font-size:11px; color:var(--mid); line-height:1.4; }
  .id .k { display:inline-block; margin-top:4px; font-size:9px; letter-spacing:.1em; text-transform:uppercase; color:var(--flag); background:var(--flag-bg); padding:1px 6px; }
  .q .txt { font-size:15px; margin:0 0 6px; font-weight:700; }
  .q .with { font-family:var(--f-mono); font-size:10.5px; color:var(--soft); font-weight:400; margin-left:6px; }
  .q .ctx { font-size:13px; color:var(--mid); margin:0 0 5px; }
  .q .ctx b { color:var(--ink); font-weight:700; }
  .q .ctx .where { font-family:var(--f-mono); font-size:10.5px; color:var(--soft); }
  .q .ctx q { font-style:italic; }
  .ans { border-bottom:1px solid var(--ink); height:26px; margin-top:8px; }
  .ans + .ans { margin-top:0; }
  .meta { font-family:var(--f-mono); font-size:10px; color:var(--soft); display:flex; gap:18px; flex-wrap:wrap; margin-top:6px; }
  .meta span { white-space:nowrap; }
  .box { display:inline-block; width:10px; height:10px; border:1px solid var(--mid); vertical-align:-1px; margin-right:4px; }
  footer { border-top:1px solid var(--rule); background:var(--band); color:#93928B; font-size:11px; }
  footer .in { padding:14px 36px; display:flex; justify-content:space-between; gap:20px; flex-wrap:wrap; }
  @media print { @page { size:Letter; margin:.6in; } body { background:#fff; font-size:12px; } .in, main { padding-left:0; padding-right:0; } .about { background:#fff; } .ans { height:22px; } }
"""

STOP = {"which", "where", "there", "their", "about", "after", "before", "these", "those", "would",
        "should", "could", "still", "today", "confirm", "whether", "every", "other", "between"}


def words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z]{5,}", B.plain(text).lower())} - STOP


def who_matches(who: str, person: str) -> bool:
    w = B.plain(who).lower()
    return any(k in w for k in PEOPLE[person])


def long_form(d: dict, q: dict, used: set[int]) -> str:
    """The fuller August wording of the same question, from the OpDoc block."""
    cands = d.get("opdoc", {}).get("openQuestions", [])
    qw = words(q["html"])
    best, score = -1, 0.0
    for i, c in enumerate(cands):
        if i in used:
            continue
        cw = words(c.get("q", ""))
        s = len(qw & cw) / (len(qw) + 1)
        if s > score:
            best, score = i, s
    if best < 0 or score < 0.25:
        return ""
    used.add(best)
    txt = cands[best]["q"].strip()
    short = B.plain(q["html"])
    if B.plain(txt) == short or len(txt) <= len(short) + 12:
        return ""
    # only worth showing when it adds something the short form does not say
    extra = words(txt) - words(short)
    return txt if len(extra) >= 3 else ""


def strip_flags(h: str) -> str:
    h = re.sub(r'\s*<span class="flag">.*?</span>', "", h)
    return B.plain(htmlmod.unescape(h))


def locations(d: dict, q: dict) -> list[tuple[str, str]]:
    """(where, what the draft says) for each place the question's flag sits."""
    qw = words(q["html"])
    out = []
    for s in d["sections"]:
        if s["id"] == "open":
            continue
        name = SECTION_NAMES.get(s["id"], s["title"])
        for b in B.walk_blocks({"sections": [s]}):
            if b["t"] == "steps":
                for st in b["steps"]:
                    blob = st.get("act", "") + " " + st.get("sub", "")
                    for f in re.findall(r'<span class="flag">(.*?)</span>', blob):
                        if words(f) & qw or (not words(f) and "§9" in B.plain(f)):
                            out.append((f"{name}, step {st['n']}", strip_flags(st["act"]) + (" " + strip_flags(st["sub"]) if st.get("sub") else "")))
                            break
            elif b["t"] in ("p", "lead", "ul", "ol", "h3"):
                blob = b.get("html", "") if b["t"] != "ul" and b["t"] != "ol" else " ".join(b["items"])
                for f in re.findall(r'<span class="flag">(.*?)</span>', blob):
                    if words(f) & qw:
                        out.append((name, strip_flags(blob)[:260]))
                        break
            elif b["t"] == "table":
                for row in b["rows"]:
                    blob = " ".join(c["html"] for c in row)
                    for f in re.findall(r'<span class="flag">(.*?)</span>', blob):
                        if words(f) & qw:
                            out.append((name, strip_flags(" — ".join(c["html"] for c in row))[:260]))
                            break
            elif b["t"] == "scope":
                blob = " ".join(x.get("html", "") for x in b["in"])
                for f in re.findall(r'<span class="flag">(.*?)</span>', blob):
                    if words(f) & qw:
                        out.append((name, strip_flags(blob)[:260]))
                        break
    out = [(w, t) for w, t in out if t.strip()]
    steps = [(b, st) for s in d["sections"] for b in B.walk_blocks({"sections": [s]}) if b["t"] == "steps" for st in b["steps"]]

    def step_text(st: dict) -> str:
        return strip_flags(st["act"]) + (" " + strip_flags(st["sub"]) if st.get("sub") else "")

    # explicit references in the question: "step 4", "steps 2–3"
    if not out:
        for n in re.findall(r"\bsteps?\s+(\d+)", B.plain(q["html"]).lower()):
            for _, st in steps:
                if int(st["n"]) == int(n):
                    out.append((f"Procedure, step {st['n']}", step_text(st)))
    # otherwise the step whose wording overlaps the question most
    if not out and steps:
        scored = sorted(((len(qw & words(step_text(st))), st) for _, st in steps), key=lambda x: -x[0])
        if scored and scored[0][0] >= 2:
            st = scored[0][1]
            out.append((f"Most related step, {st['n']}", step_text(st)))
    seen, uniq = set(), []
    for w, t in out:
        if w not in seen:
            seen.add(w)
            uniq.append((w, t))
    return uniq[:2]


def purpose(d: dict) -> tuple[str, str]:
    sec = next((s for s in d["sections"] if s["id"] == "purpose"), None)
    lead = next((b["html"] for b in sec["blocks"] if b["t"] == "lead"), "") if sec else ""
    why = next((b["html"] for b in sec["blocks"] if b["t"] == "p"), "") if sec else ""
    return lead, why


def sheet(person: str, docs: list[dict]) -> tuple[str, int]:
    groups, total = [], 0
    for d in docs:
        rows = [(i, q) for i, q in enumerate(B.open_items(d), 1) if who_matches(q["who"], person)]
        if rows:
            groups.append((d, rows))
            total += len(rows)
    kinds = {k: sum(1 for _, rows in groups for _, q in rows if B.plain(q["k"]).startswith(k[:3])) for k in KIND_HELP}
    body = []
    for d, rows in groups:
        lead, why = purpose(d)
        owner = next((f["value"] for f in d["facts"] if f["label"] == "Owner"), "")
        when = next((f["value"] for f in d["facts"] if f["label"] in ("When", "Trigger", "Cadence", "Cycle")), "")
        body.append(f'<section class="grp"><h2><b>{d["docId"]}</b> &nbsp; {len(rows)} of {len(B.open_items(d))} open questions are yours</h2>')
        body.append(f'<p class="ttl">{d["title"]}</p>')
        body.append('<div class="about">'
                    f'<p><b>What this procedure does.</b> {strip_flags(lead)}</p>'
                    + (f'<p><b>Why it exists.</b> {strip_flags(why)}</p>' if why else "")
                    + f'<p><b>Owner</b> {strip_flags(owner)}' + (f' &nbsp;&middot;&nbsp; <b>When</b> {strip_flags(when)}' if when else "") + '</p></div>')
        used: set[int] = set()
        for i, q in rows:
            others = [n for n in re.split(r"[,/+&]| and ", B.plain(q["who"])) if n.strip() and not who_matches(n, person)]
            with_ = f'<span class="with">also {", ".join(o.strip() for o in others)}</span>' if others else ""
            lf = long_form(d, q, used)
            locs = locations(d, q)
            ctx = []
            if lf:
                ctx.append(f'<p class="ctx"><b>Background.</b> {htmlmod.escape(lf)}</p>')
            for where, what in locs:
                ctx.append(f'<p class="ctx"><b>Where it sits.</b> <span class="where">{where}</span> &mdash; the draft says: <q>{htmlmod.escape(what)}</q></p>')
            if not locs:
                ctx.append('<p class="ctx"><b>Where it sits.</b> <span class="where">Open questions, section 9</span> &mdash; not tied to one step; the answer shapes the procedure as a whole.</p>')
            ask = q.get("ask")
            if ask:
                lead_line = f'<p class="txt">{htmlmod.escape(ask)}{with_}</p>'
                ctx.insert(0, f'<p class="ctx"><b>What we need to pin down.</b> {q["html"]}</p>')
            else:
                lead_line = f'<p class="txt">{q["html"]}{with_}</p>'
            body.append(
                f'<div class="q"><div class="id">{d["docId"]}<br>question {i}<br><span class="k">{kind_label(q["k"])}</span></div>'
                f'<div>{lead_line}{"".join(ctx)}'
                f'<div class="ans"></div><div class="ans"></div><div class="ans"></div>'
                f'<div class="meta"><span>Answered by ______________</span><span>Date __________</span>'
                f'<span><i class="box"></i>Very High <i class="box"></i>High <i class="box"></i>Medium</span></div></div></div>')
        body.append("</section>")
    role = ROLE.get(person, "")
    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{person} — SOP Questions</title>
{B.FONTS_LINK}
<style>{CSS}</style></head>
<body>
<header class="mast"><div class="in">
  <span class="co">Genesis Building Controls &middot; Operations Library</span>
  <h1>Questions for {person}</h1>
  <p>{role}. Twenty procedures were written in August from what the team told us. These are the places in the ones you own or run where the draft is waiting on you. Your answers close them.</p>
  <div class="facts">
    <div><span>Questions</span><b>{total}</b></div>
    <div><span>Your call</span><b>{kinds["Decide"]}</b></div>
    <div><span>How it works today</span><b>{kinds["Gap"]}</b></div>
    <div><span>Did we get this right?</span><b>{kinds["Confirm"]}</b></div>
    <div><span>Procedures</span><b>{len(groups)}</b></div>
    <div><span>Sheet date</span><b>{TODAY}</b></div>
  </div>
</div></header>
<main>
  <div class="how">
    <p><b>For the student leading the session.</b> This is a conversation, not a form. Start each procedure by reading the grey box aloud so the person knows which part of their work you are talking about. Then ask the bold question in your own words if that feels more natural; it is written the way you might say it. The lines underneath are for you: what the answer has to settle, the longer background, and where it lands in the draft. Use them if the person asks "what do you mean?" Write the answer in their words, fill in who answered and the date, and tick how sure: <b>Very High</b> if it is written down somewhere, <b>High</b> if a second person or document agrees, <b>Medium</b> if it is one person's say-so today.</p>
    <p><b>Your call</b> means {KIND_HELP["Decide"]}. <b>How it works today</b> means {KIND_HELP["Gap"]}. <b>Did we get this right?</b> means {KIND_HELP["Confirm"]}. "Also" names the other people who share the question; one answer in the room covers it if they are present.</p>
    <p>"I don't know" or "ask someone else" is still an answer. Write it down with the name. Leave nothing blank. The full procedure is in the Final SOPs folder if you need more than the box gives you.</p>
  </div>
{chr(10).join(body)}
</main>
<footer><div class="in"><div><b>JIRAH Growth Partners</b> for Genesis Building Controls Ltd. &middot; Confidential</div><div>{person} &middot; SOP question sheet &middot; {TODAY}</div></div></footer>
</body></html>
"""
    return html, total


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    pdf = "--pdf" in sys.argv
    open_ = "--open" in sys.argv
    people = args or list(PEOPLE)
    docs = B.all_sources()
    for p in (OUT_DIR, TSCA_OUT):
        assert_no_legacy_segment(p)
        p.mkdir(parents=True, exist_ok=True)
    made = []
    for person in people:
        if person not in PEOPLE:
            sys.exit(f"unknown person {person!r}; known: {', '.join(PEOPLE)}")
        html, n = sheet(person, docs)
        if n == 0:
            print(f"  {person:12} 0 questions — no sheet")
            continue
        out = OUT_DIR / f"{person.replace(' ', '-')}-SOP-Questions-{TODAY}.html"
        out.write_text(html, encoding="utf-8")
        line = f"  {person:12} {n:3} questions  {out.name}"
        if pdf:
            subprocess.run([sys.executable, str(B.PDF_HELPER), str(out), str(out.with_suffix(".pdf"))],
                           check=True, capture_output=True)
            import pypdf
            line += f"  ({len(pypdf.PdfReader(str(out.with_suffix('.pdf'))).pages)} pages)"
        # mirror to the students' folder
        for f in (out, out.with_suffix(".pdf")):
            if f.exists():
                shutil.copy2(f, TSCA_OUT / f.name)
        print(line)
        made.append(out)
    if GUIDE.exists():
        shutil.copy2(GUIDE, TSCA_SOP / GUIDE.name)
        print(f"  guide mirrored to {TSCA_SOP / GUIDE.name}")
    if open_ and made:
        subprocess.Popen(["cmd", "/c", "start", "chrome", str(made[0])])


if __name__ == "__main__":
    main()
