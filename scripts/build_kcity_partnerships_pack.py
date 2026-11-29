"""
Build the KCITY FC partnerships action pack (4 Nov 2026).

Outputs (personal OneDrive, not the Jirah shared drive):
  C:\\Users\\joshu\\OneDrive\\KCITY FC\\03 - Sponsorship\\2026-11 Partnerships Plan\\

  1. KCITY FC - Partnerships Action Plan - 2026-11-04.html   (the plan; opens in Chrome)
  2. KCITY FC - Partnerships Action Plan - 2026-11-04.md     (internal working copy)
  3. KCITY FC - Sponsor Contact Gaps - Email Draft.docx
  4. KCITY FC - AJ Hazzi Meeting Prep.docx
  5. KCITY FC - Sponsorship Valuation Model.xlsx
  6. KCITY FC - Creative Trophies Needs Chart.xlsx
  7. KCITY FC - Goalkeeper Award Rubric.docx
  8. KCITY FC - SET GK Marketing Ask - Email Draft.docx
  9. KCITY FC - Sponsorship Committee Biweekly Report.xlsx

Naming rule (Notion, Commercial Execution page): the club is "Kelowna City FC"
or "KCITY FC". Never "KCFC" in new artifacts.

Sources used (all read 4 Nov 2026):
  - Google Sheet "KCITY Partners_Sponsorships - 2026-2027" (finance@kelownacityfc.com), tab
    "2026-2027 CLUB SPONSORS", "Company Needs", "Crystals -Targets", "Fund Allocation"
  - Fireflies: Weekly Ezra x Joshua 29 Sep 2026; Bi-Weekly Ezra x Joshua 3 Nov 2026;
    SETGK x KCITY FC 22 Oct 2026; Oct 06 2:04 PM (Joshua / Ezra / Eli at KCS)
  - OneDrive KCITY FC\\03 - Sponsorship\\Prospects\\SET GK\\ (deal record, brief, memo)
  - Ezra email 14 Aug 2026 "Kelowna City FC - 2027 Competitive Deck" (Admiral PDF)
  - OneDrive KCITY FC\\03 - Sponsorship\\Sponsorship Potential.xlsx (member contact export)
  - OneDrive KCITY FC\\04 - Documents\\Communications\\KCFC_Seven_Messages_One_Pager.docx
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))
from jirah_docx import (  # type: ignore  # noqa: E402
    EM, EN, new_genesis_doc, title, subtitle, section, subsection, body, bullet, make_table,
)

OUT_DIR = Path(r"C:\Users\joshu\OneDrive\KCITY FC\03 - Sponsorship\2026-11 Partnerships Plan")
DATE_LONG = "November 6, 2026"
DATE_ISO = "2026-11-06"

if "NEW - JIRAH MASTER" in str(OUT_DIR):
    raise RuntimeError("legacy path segment")


# =====================================================================
# Shared data
# =====================================================================

# Live tracker rows, tab "2026-2027 CLUB SPONSORS" (read 4 Nov 2026).
# (sponsor, lead, contact name, email, phone, amount / terms, gap)
SPONSORS = [
    ("Vantage West Realty", "Ezra", "AJ Hazzi", "", "", "$12,500 (sheet); title jersey ask $15,000", "Email + phone missing. Ezra holds the relationship; warm intro pending since 29 Sep."),
    ("Glenmore Dental", "Joshua", "Ersilia Coccaro", "info@glenmoredental.ca", "(250) 808-8400", "$3,000, Jerseys (Futures)", "Complete."),
    ("Sunbelt Rentals", "Joshua", "Marcus (Steven's rep)", "", "250 328 5559", "$5,000 in rentals, 2-year banner", "Last name + email missing."),
    ("Discovery Glass", "Crystal", "Gary Alton", "", "", "$15,000 cash 2026 + ~$30K in kind", "Email + phone missing in tracker. Joshua has gary@discoveryglass.com and partner Hannibal Rison (hannibal@discoveryglass.com) from the Feb 2026 lunch thread."),
    ("Joe & Sons Concrete", "Steven", "", "", "250 525 1555", "$3,200, facility signage 1 year", "Contact name + email missing."),
    ("Kelowna Sand & Gravel", "", "", "", "", "$5,000 Gold (expired Jul 2026)", "Marked 'no longer with the club'. No contact on file. Confirm whether to pursue a renewal."),
    ("Precision Greens", "Steven", "", "", "", "$10K in kind, 5-year signage", "No name, email or phone. Also still need their digital assets and the 6x4 banner graphic."),
    ("Wiltech", "Joshua / Evan", "get from Crystal", "", "", "Camera discount (~$3,000)", "No contact on file. Need the invoice date to set the renewal date."),
    ("Fix Auto Kelowna", "Joshua", "", "", "", "$5,000 Gold, 2-year signage", "Tracker says 'emailed you his contact' but name, email and phone are not in the sheet."),
    ("Creative Trophies & Gifts", "Joshua", "Jessica (owner) / Julian", "", "", "Level of sponsorship pending", "Not in tracker. Public: sales@creativetrophies.ca, 250-860-1153, 105-1960 Springfield Rd. Joshua to confirm Jess's direct line."),
    ("Pakwaan Restaurant", "Steven / Joshua", "", "", "236 420 2558", "$2,997 Silver (Feb 2026 to Feb 2027)", "Contact name + email missing. Cheque pickup timing still open."),
    ("Illichmann's Meats", "Steven / Joshua", "Danny Illichmann", "dano_7@hotmail.com", "250 862 7220", "$5,000 Gold", "Complete."),
    ("Sunset Ranch", "Joshua", "Jeff", "", "", "3 banners yearly (proposed)", "Tracker says 'emailed you his contact'. Last name, email, phone not in sheet."),
    ("OK Civil", "Steven / Joshua", "Jack Orchard", "", "250 870 1197", "Pending approval", "Email missing."),
    ("Turner Volkswagen", "", "", "", "", "Crystal sees jersey-sponsor potential", "No contact at all. Watch-party partner since June 2026; need the dealership contact who approved that."),
    ("Hub International", "Joshua / Evan", "Evan Stait", "", "250 215 3028", "$5,000/yr x 3 years", "Email missing."),
]


# =====================================================================
# Helpers
# =====================================================================

def ensure_out():
    OUT_DIR.mkdir(parents=True, exist_ok=True)


def save(doc, name):
    p = OUT_DIR / name
    doc.save(str(p))
    print("wrote", p)
    return p


HDR_FILL = PatternFill("solid", fgColor="1F2937")
HDR_FONT = Font(bold=True, color="FFFFFF", name="Calibri", size=10)
BODY_FONT = Font(name="Calibri", size=10)
BOLD = Font(name="Calibri", size=10, bold=True)
INPUT_FILL = PatternFill("solid", fgColor="FFF4CE")
CALC_FILL = PatternFill("solid", fgColor="EEF3F8")
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")


def sheet_header(ws, headers, row=1):
    for i, h in enumerate(headers, start=1):
        c = ws.cell(row=row, column=i, value=h)
        c.fill = HDR_FILL
        c.font = HDR_FONT
        c.alignment = Alignment(wrap_text=True, vertical="center")
        c.border = BORDER


def sheet_rows(ws, rows, start_row=2, fill=None):
    r = start_row
    for row in rows:
        for i, v in enumerate(row, start=1):
            c = ws.cell(row=r, column=i, value=v)
            c.font = BODY_FONT
            c.alignment = WRAP
            c.border = BORDER
            if fill is not None:
                c.fill = fill
        r += 1
    return r


def widths(ws, ws_widths):
    for i, w in enumerate(ws_widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w


# =====================================================================
# 1 + 2. Action plan (HTML + MD)
# =====================================================================

ACTIONS = [
    # (num, action, due, priority, status, owner, what is ready now, next step)
    (1, "Send the email listing remaining sponsor contact gaps", "This week", "Critical", "Sent Nov 4", "Joshua",
     "Sent Nov 4 from partners@kelownacityfc.com as three targeted emails (Ezra: AJ intro and ask ladder; Crystal: Gary, Vantage West payment, mock-ups, contacts, Creative Trophies; Michele: inventory numbers).",
     "Chase on Nov 11 if any of the three has not replied."),
    (2, "Work existing sponsors for renewal, then new leads: AJ (Vantage West), Gary (Discovery Glass), Volkswagen", "Starting now", "Critical", "In motion", "Joshua",
     "Nov 4: asked Ezra for the AJ warm intro; asked Crystal for 15 minutes on Gary, the Vantage West payment status, and her brand-colour mock-ups. Sponsorship asset inventory shared with the exec team; more reach detail promised in the coming days.",
     "Wait for Ezra's intro and Crystal's time. When reach numbers land, fill the yellow cells in the inventory and lock the 2027 rate card before the AJ meeting."),
    (3, "Prepare for the AJ meeting: jersey mock-ups, Admiral kits, Crystal's brand-colour mock-ups, hold a $10,000 minimum", "Before the AJ meeting", "Critical", "Prepared / Reviewing", "Joshua",
     "Meeting prep brief in this pack: relationship facts, Ezra's position, ask ladder ($15,000 / $12,500 / $10,000 floor), back-door tier, kit-reset timing, and a materials checklist. Mock-ups requested from Crystal on Nov 4.",
     "Once Crystal replies, ask Brad at Blue Mountain for jersey mock-ups with the Vantage West logo on the 2027 Admiral kit."),
    (4, "Share the Brent Barootes sponsorship book and build a defensible sponsorship valuation with AI using club numbers", "Before the AJ meeting", "High", "Shared with exec Nov 5", "Joshua",
     "Valuation model plus the Sponsorship Asset Inventory and Reach workbook (44 assets, rate card, KYSA and Pinnacles market position) shared with the exec team. Joshua owns the Barootes book already.",
     "Exec team to supply reach detail in the coming days. Then finalise the rate card."),
    (5, "Build the Creative Trophies needs chart (immediate, annual, full-club extrapolation) with trophy case naming, preferred vendor and perks page terms; submit for approval", "Nov 6 visit to Jess", "High", "Projection built; visiting today", "Joshua",
     "Needs projection built from Joshua's confirmed list (badges, age-group cups, Little Bear trophy, KCITY Cup awards, Candy Cane plaque and badges), with proposed terms and a Jess question list. Candy Cane badge count per year still blank.",
     "Visit Creative Trophies after lunch Nov 6. Bring the Projection for Jess tab and the questions tab. Approval of the terms from Crystal and Ezra still outstanding; discuss terms as proposals only."),
    (6, "Ask Jess for the lead time on fall league awards (needed Tue Dec 8; last league day Sat Dec 12); raise a larger trophy case and a custom build with Julian", "Nov 6 visit to Jess", "High", "In motion", "Joshua",
     "Messaged Creative Trophies Nov 6; visiting after lunch. 32 days to the Dec 8 deadline.",
     "Get the lead time in writing, agree an order date (expect about Nov 17), and raise the larger case and custom build with Julian."),
    (7, "Build a goalkeeper award rubric for coaches", "Before awards are selected", "High", "Sent to Michele Nov 4", "Joshua / Michele",
     "Rubric (docx) sent to Michele on Nov 4 to distribute to Ariel and the team coaches for scoring. Ariel is not in the exec meetings, so coach-facing material routes through Michele.",
     "Confirm with Michele that coaches have it by Nov 10; completed scoring sheets back before the awards order (~Nov 17)."),
    (8, "Share the transcript of the Joshua, Ezra and Eli meeting with Crystal", "This week", "Medium", "Done Nov 4", "Joshua",
     "Shared by Joshua with Crystal and Michele on Nov 4. Fireflies recording 'Oct 06, 02:04 PM': https://app.fireflies.ai/view/01M49GFPRF49V8CRC7MQNRQXBM",
     "None."),
    (9, "Start biweekly sponsorship committee reporting with Evan and Charmaine (emailed, called, met, discussed)", "Biweekly", "Medium", "Prepared / Reviewing", "Joshua",
     "Report workbook (xlsx) seeded with all 16 tracker rows plus a period summary tab. First period: Nov 4 to Nov 17.",
     "Agree the cadence day with Evan and Charmaine; send the first report Nov 18."),
    (11, "Holiday keeper camp marketing: build and run the campaign to 10 to 12 registrations by Nov 20, with StixAnalytix as presenting sponsor", "Nov 30 early-bird; Nov 20 registration target", "Critical", "Prepared / Reviewing", "Joshua / Michele",
     "Camp named 'The Art of Shot Stopping': Dec 28 to 30, 4:00 to 7:00 pm, $499 + GST ($449 + GST before Nov 30), two pairs of SET GK gloves per keeper (over $225), Yann Fillion as guest coach. Marketing pack built Nov 10 (camp copy, club email, 5 Instagram and 5 Facebook posts, gaps list) in the SET GK prospect folder.",
     "Confirm venue booking and create the PowerUp item (Michele); set age band and cap; approve the presenting-sponsor line with Ezra and Crystal; send Section 1 to Yann for bio approval; first post Nov 12."),
    (10, "Christmas camps: ask SET GK what marketing they will contribute before and after the keeper camp, then bring it back for go or no-go", "This week", "Critical", "Approved; awaiting SET GK assets", "Joshua",
     "Camp approved to move forward. Marketing ask sent to Yann; meeting this week; SET GK marketing assets still to arrive. StixAnalytix will be the camp's presenting sponsor. Registration target Nov 20; Yann leaves ~Jan 10.",
     "Start club-side marketing now rather than waiting on SET GK assets: dates, price, registration link, and a first post. Chase Yann's written terms (gloves, exclusivity as 'goalkeeping gloves', revenue split) alongside the assets."),
]


def build_plan_md():
    lines = [
        f"# KCITY FC Partnerships Action Plan {EM} {DATE_LONG}",
        "",
        "Internal working copy. The HTML version is the one to read.",
        "",
        "| # | Action | Due | Priority | Status | Ready now | Next step |",
        "|---|---|---|---|---|---|---|",
    ]
    for n, a, due, pr, st, own, ready, nxt in sorted(ACTIONS):
        lines.append(f"| {n} | {a} | {due} | {pr} | {st} | {ready} | {nxt} |")
    lines += [
        "",
        "## This week, in order",
        "",
        "1. Creative Trophies visit after lunch Nov 6: lead time in writing, order date, case build with Julian (actions 5, 6).",
        "2. Start camp marketing without waiting for SET GK assets (action 11).",
        "3. Chase Yann for written terms alongside the assets (action 10).",
        "4. Fill reach numbers into the inventory as the exec team supplies them (action 4).",
        "5. Wait on Ezra's AJ intro and Crystal's mock-ups (actions 2, 3).",
        "",
        "## Facts to verify before anything goes to a sponsor",
        "",
        "- Registered players for 2026/27 (model assumes ~700; Medium confidence).",
        "- Instagram follower count (model input left blank; verify).",
        "- Jerseys ordered for 2027 Admiral kit (model assumes 325 of the 250 to 400 range; Medium).",
        "- Whether Vantage West's $12,500 for 2026 was ever invoiced or paid (tracker says Payment Received: No).",
        "- Whether Kelowna Sand & Gravel is closed or just lapsed.",
    ]
    p = OUT_DIR / f"KCITY FC - Partnerships Action Plan - {DATE_ISO}.md"
    p.write_text("\n".join(lines), encoding="utf-8")
    print("wrote", p)


def build_plan_html():
    prio_class = {"Critical": "crit", "High": "high", "Medium": "med"}
    rows = []
    for n, a, due, pr, st, own, ready, nxt in sorted(ACTIONS):
        rows.append(
            f"<tr><td class='num'>{n}</td><td><strong>{a}</strong></td><td>{due}</td>"
            f"<td><span class='pill {prio_class[pr]}'>{pr}</span></td><td>{st}</td>"
            f"<td>{ready}</td><td>{nxt}</td></tr>"
        )
    sponsor_rows = []
    for s, lead, name, email, phone, terms, gap in SPONSORS:
        flag = "ok" if gap == "Complete." else "gap"
        sponsor_rows.append(
            f"<tr><td><strong>{s}</strong></td><td>{lead or EM}</td><td>{name or EM}</td>"
            f"<td>{email or EM}</td><td>{phone or EM}</td><td>{terms}</td><td class='{flag}'>{gap}</td></tr>"
        )
    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>KCITY FC Partnerships Action Plan</title>
<style>
:root{{--ink:#1f2937;--muted:#5b6472;--rule:#d9d2c4;--zebra:#f4f1ea;--crit:#b42318;--high:#b54708;--med:#175cd3;--ok:#067647;--bg:#fbfaf7}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 Calibri,"Segoe UI",system-ui,sans-serif}}
.wrap{{max-width:1280px;margin:0 auto;padding:40px 32px 64px}}
h1{{font-size:30px;margin:0 0 4px}}
.sub{{color:var(--muted);margin:0 0 28px}}
h2{{font-size:20px;margin:36px 0 10px;padding-top:12px;border-top:2px solid var(--ink)}}
table{{width:100%;border-collapse:collapse;font-size:13.5px;background:#fff}}
th{{background:var(--ink);color:#fff;text-align:left;padding:8px 10px;font-weight:600;vertical-align:bottom}}
td{{padding:8px 10px;border:1px solid var(--rule);vertical-align:top}}
tbody tr:nth-child(even) td{{background:var(--zebra)}}
td.num{{text-align:center;font-weight:700;width:36px}}
.pill{{display:inline-block;padding:2px 8px;border-radius:999px;font-size:12px;font-weight:700;color:#fff;white-space:nowrap}}
.crit{{background:var(--crit)}}.high{{background:var(--high)}}.med{{background:var(--med)}}
td.gap{{color:var(--crit)}} td.ok{{color:var(--ok);font-weight:600}}
ol li,ul li{{margin:4px 0}}
.note{{background:#fff;border-left:4px solid var(--ink);padding:12px 16px;margin:14px 0}}
.scroll{{overflow-x:auto}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}}
.card{{background:#fff;border:1px solid var(--rule);padding:14px 16px}}
.card h3{{margin:0 0 6px;font-size:15px}}
.card p{{margin:0;color:var(--muted);font-size:13.5px}}
@media print{{h2{{page-break-before:always}} h2:first-of-type{{page-break-before:auto}}}}
</style></head><body><div class="wrap">
<h1>KCITY FC Partnerships Action Plan</h1>
<p class="sub">Director of Partnerships working plan &middot; updated {DATE_LONG} &middot; 11 actions: 3 done, 2 handed off, 4 in motion, 2 prepared</p>

<div class="grid">
<div class="card"><h3>Done since Nov 4</h3><p>Contact-gaps and partner emails sent from partners@. Eli recording shared with Crystal and Michele. GK rubric handed to Michele for coaches. Asset inventory shared with the exec team. SET GK marketing ask sent; camp approved. Creative Trophies visit booked for Nov 6.</p></div>
<div class="card"><h3>Before the AJ meeting</h3><p>Prep brief and valuation model are built. Open the conversation at $15,000 title jersey; $12,500 is current; $10,000 is the floor. Ezra wants AJ offered a graceful step-down, not a hard line.</p></div>
<div class="card"><h3>Hard dates</h3><p>Camp early-bird closes Nov 30; aim for 10 to 12 registrations by Nov 20. Awards order by about Nov 17 for Tue Dec 8 (last league day Sat Dec 12). First committee report Nov 18. Yann leaves ~Jan 10.</p></div>
</div>

<h2>Action register</h2>
<div class="scroll"><table><thead><tr><th>#</th><th>Action</th><th>Due</th><th>Priority</th><th>Status</th><th>What is ready now</th><th>Next step</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></div>
<div class="note"><strong>Status language.</strong> "Prepared / Reviewing" means a draft exists in this folder and needs your eye. "Ready to send" means one click. "Delivered" is reserved for items the recipient has acknowledged.</div>

<h2>Sponsor contact gaps (from the live tracker, 4 Nov 2026)</h2>
<div class="scroll"><table><thead><tr><th>Sponsor</th><th>Lead</th><th>Contact</th><th>Email</th><th>Phone</th><th>Terms on file</th><th>Gap</th></tr></thead>
<tbody>{''.join(sponsor_rows)}</tbody></table></div>
<p>Source: Google Sheet <em>KCITY Partners_Sponsorships - 2026-2027</em>, tab "2026-2027 CLUB SPONSORS", owned by finance@kelownacityfc.com, last edited 3 Nov 2026.</p>

<h2>Renewal and lead sequence</h2>
<ol>
<li><strong>AJ Hazzi, Vantage West Realty (renewal, title jersey).</strong> Ezra said on 29 Sep he prefers not to negotiate the head sponsor himself, will make the warm intro, and is "okay moving away from Vantage even without another head sponsor." He also wants AJ given a back door. Hold the $10,000 floor, open at $15,000, and have a step-down tier ready. Ezra's day job is at Vantage West, which is why he wants distance.</li>
<li><strong>Gary Alton, Discovery Glass (renewal).</strong> $15,000 cash committed for 2026 (bus $5,000, marketing $2,000, coaching kits $5,000, reserve $3,000) plus roughly $30,000 in kind. Ezra's instruction: coordinate with Crystal first; the relationship has always run through her. Gary also gave West Kelowna $15,000, so he is a known sports giver. Pitched next: $10,000 to $15,000 toward coach licensing.</li>
<li><strong>Turner Volkswagen (new lead).</strong> Partnered on the watch-party series in June 2026. Crystal flagged jersey-sponsor potential. No contact on file; find who approved the watch parties before reaching out. This is the natural fallback if Vantage West steps down.</li>
</ol>

<h2>Eli meeting recording, for Crystal</h2>
<p>Fireflies: <a href="https://app.fireflies.ai/view/01M49GFPRF49V8CRC7MQNRQXBM">Oct 06, 02:04 PM</a> (49 minutes). Two-line summary you can paste: <em>Eli confirmed strong student and parent demand and a preference to start with soccer-focused PE classes (possibly Grades 6 to 8) before a separate academy; he will check BC School Sports rules on academy status and transfers. A PE pilot could start January or February of next school year; a full academy is unlikely before 2028; field improvements run about $10,000 per season over three seasons.</em></p>

<h2>Facts to verify before anything goes to a sponsor</h2>
<ul>
<li>Registered players for 2026/27 (model assumes ~700; Medium confidence).</li>
<li>Instagram follower count (model input left blank).</li>
<li>Jerseys in the 2027 Admiral order (model assumes 325 of the 250 to 400 range).</li>
<li>Whether Vantage West's 2026 $12,500 was invoiced or paid; the tracker says Payment Received: No.</li>
<li>Whether Kelowna Sand &amp; Gravel is closed or just lapsed.</li>
</ul>
</div></body></html>"""
    p = OUT_DIR / f"KCITY FC - Partnerships Action Plan - {DATE_ISO}.html"
    p.write_text(html, encoding="utf-8")
    print("wrote", p)
    return p


# =====================================================================
# 3. Contact gaps email draft
# =====================================================================

def build_contact_gaps_email():
    doc = new_genesis_doc(footer=False)
    title(doc, "SPONSOR CONTACT GAPS")
    subtitle(doc, f"Email draft for Joshua to send  |  {DATE_LONG}")

    section(doc, "Send details")
    bullet(doc, "**To:** Crystal Cremers (finance@kelownacityfc.com); Ezra Cremers (ezra@kelownacityfc.com); Steven Craig (corporate@kelownacityfc.com)")
    bullet(doc, "**Cc:** Michele Dakin (admin@kelownacityfc.com)")
    bullet(doc, "**Subject:** Sponsor tracker: contact gaps to close this week")

    section(doc, "Email body")
    body(doc, "Hi Crystal, Ezra and Steven,", justify=False)
    body(doc, "I went through the 2026-2027 Club Sponsors tab line by line this morning. Thirteen of the sixteen sponsor rows are missing a contact name, an email, or a phone number, which means renewals cannot start without someone going back to their inbox. Below is what is missing and who I think can close each one fastest. If I have the wrong person, just say so.")

    subsection(doc, "Ezra")
    bullet(doc, "**Vantage West Realty, AJ Hazzi.** No email or phone on the sheet. I would rather not cold-call AJ; the warm intro we talked about on September 29 is the better path. Could you make that introduction this week?")

    subsection(doc, "Steven")
    bullet(doc, "**Sunbelt Rentals, Marcus.** Last name and email.")
    bullet(doc, "**Joe & Sons Concrete.** Contact name and email (phone 250 525 1555 is on file).")
    bullet(doc, "**Precision Greens.** Name, email and phone. We also still need their digital assets for the 6x4 banner.")
    bullet(doc, "**Pakwaan Restaurant.** Contact name and email, and whether the cheque is ready for pickup.")
    bullet(doc, "**OK Civil, Jack Orchard.** Email.")

    subsection(doc, "Crystal")
    bullet(doc, "**Wiltech.** Contact name, email, phone, and the invoice date so we can set the renewal date.")
    bullet(doc, "**Fix Auto Kelowna.** The sheet says the contact was emailed to me, but I do not have it. Could you resend?")
    bullet(doc, "**Sunset Ranch, Jeff.** Same: last name, email and phone.")
    bullet(doc, "**Turner Volkswagen.** Who approved the watch-party partnership in June? That is our way in on the jersey conversation.")
    bullet(doc, "**Kelowna Sand & Gravel.** The sheet says they are no longer with the club. Is that closed, or lapsed and worth a renewal call?")

    subsection(doc, "I will fill these myself")
    bullet(doc, "**Discovery Glass.** Gary Alton and Hannibal Rison. I will add their emails, and I will check with you, Crystal, before any sponsorship conversation with Gary, as Ezra asked.")
    bullet(doc, "**Creative Trophies & Gifts.** Jess and Julian. I will confirm Jess's direct line when we speak about the fall awards.")
    bullet(doc, "**Hub International, Evan Stait.** Email.")

    body(doc, "Glenmore Dental and Illichmann's Meats are complete. Once the rest are in, I will start the renewal calls in the order we agreed: Vantage West, Discovery Glass, then Volkswagen, with the smaller renewals running alongside.")
    body(doc, "Thanks,", justify=False)
    body(doc, "Joshua", justify=False)

    section(doc, "Notes before sending")
    bullet(doc, "The tracker's Vantage West row still shows Payment Received: No for the $12,500. Raise that with Crystal separately, not in a group email.")
    bullet(doc, "If you would rather keep Ezra's ask private, move the Vantage West line to a one-to-one note.")
    return save(doc, "KCITY FC - Sponsor Contact Gaps - Email Draft.docx")


# =====================================================================
# 4. AJ meeting prep
# =====================================================================

def build_aj_prep():
    doc = new_genesis_doc(footer=False)
    title(doc, "AJ HAZZI MEETING PREP")
    subtitle(doc, f"Vantage West Realty  |  Title jersey renewal  |  prepared {DATE_LONG}")

    section(doc, "The one-paragraph brief")
    body(doc, "Vantage West Realty has been the club's lead jersey sponsor since spring 2024 at $12,500, after years of gifting $2,500 to $7,500. The tracker says the title jersey amount needs to be $15,000, the 2026 payment is not marked received, and the sponsorship end is listed as Fall 2026. Ezra has asked not to negotiate this one himself. He also said, on September 29, that he is comfortable if Vantage West steps away even without a replacement head sponsor, and that AJ should be offered a graceful back door. Your job in the room: present the 2027 Admiral kit, show the value with numbers, open at $15,000, and hold $10,000 as the floor with a lower non-title tier ready if AJ wants out of the front of the jersey.")

    section(doc, "What the record says")
    make_table(doc, ["Fact", "Source"], [
        ["Amount on file: $12,500. Package: Factory Platinum. Asset: jerseys U7+. Yeti redone. Social post 7 Mar 2024; newsletter story 1 May 2026; newsletter mentions Oct 21 and Dec 19.", "Tracker, 2026-2027 Club Sponsors"],
        ["Next step on the sheet: \"Ezra to bridge the gap with Joshua and AJ Hazzi, 15,000 needs to be title jersey sponsor amount. Has been gifting 2500 - 7500 each year.\"", "Tracker, Next Steps column"],
        ["Payment Received: No. Sponsorship End: Fall 2026. Expiry Date: Dec 2027 (the two fields disagree).", "Tracker"],
        ["Ezra: warm intro preferred; \"I've sold the farm to AJ... pretty cheap\"; \"really okay with moving away from Vantage, even if we don't have another head sponsor\"; wants to give AJ \"a back door\"; \"we did say it's now this and each year it'll go up.\"", "Fireflies, Weekly Ezra x Joshua, 29 Sep 2026, 35:46 to 38:08"],
        ["Ezra works at Vantage West Realty (ezra@vantagewestrealty.com). He wants distance from the money conversation for that reason.", "Fireflies, 29 Sep; email headers"],
        ["Admiral 2027 competitive kit: custom sublimated jersey and short, Tourney II sock, GK home and away kits, coach range; design team at no extra cost. Sent by Brad at Blue Mountain Sport, 14 Aug 2026.", "Ezra email, \"Kelowna City FC - 2027 Competitive Deck\""],
        ["Lead jersey sponsorship asset: 250 to 400 jerseys, logo on front of all jerseys, Platinum, historical budget $10,000.", "Tracker, Types of Sponsorship (archive)"],
    ], col_widths_in=[4.6, 2.1])

    section(doc, "Materials checklist")
    bullet(doc, "**Jersey mock-ups** with the Vantage West logo placed on the 2027 Admiral competitive home and away shirts. Ask Brad (bradl@bluemountainsport.com) for the mock-up files; Admiral's design team does this at no cost.")
    bullet(doc, "**Admiral kit deck** (PDF attached to Ezra's 14 Aug email). Print the competitive kit and GK kit pages.")
    bullet(doc, "**Crystal's brand-colour mock-ups.** Ask Crystal for the files and confirm which colourway the club is committing to.")
    bullet(doc, "**Valuation one-pager** from the model (Summary tab). Bring the printed version, not the spreadsheet.")
    bullet(doc, "**Value delivered report**: what Vantage West received in 2024 to 2026 (jersey seasons, social posts, newsletter story, Yeti, Factory Platinum signage). Pull dates from the tracker.")
    bullet(doc, "**A one-page term sheet** for the 2027 title position, left blank on price until the room decides.")

    section(doc, "The ask ladder")
    make_table(doc, ["Tier", "Price", "What it buys", "When to use it"], [
        ["Title jersey sponsor 2027", "$15,000", "Front-of-jersey logo on every 2027 Admiral competitive kit (250 to 400 jerseys), Factory Platinum signage, 12 newsletter mentions, quarterly social features, two web stories, watch-party presenting rights, Yeti.", "Open here. It is the number on the tracker and the step-up Ezra said was agreed."],
        ["Title jersey sponsor, current rate", "$12,500", "Same package, hold price for one more year.", "If AJ pushes on budget but wants to stay on the front of the shirt."],
        ["Floor", "$10,000", "Title position retained; drop the watch-party presenting rights and one web story.", "Do not go below this for the front of the jersey. Below $10,000 the asset is worth more to Turner Volkswagen."],
        ["Back door: Factory Platinum partner", "$5,000", "Signage, newsletter and social, no jersey.", "Ezra's graceful exit. Offer it warmly; it keeps AJ in the family without the front-of-shirt commitment."],
    ], col_widths_in=[1.7, 0.8, 2.7, 1.5])

    section(doc, "Suggested flow (45 minutes)")
    bullet(doc, "**Thank and report (10 min).** Three seasons of jerseys, what families saw, where the logo lived. Hand over the value-delivered page.")
    bullet(doc, "**2027 (10 min).** The Admiral kit, the brand-colour direction, the growth story: the club is building toward two keepers on every team and 60 to 80 teams.")
    bullet(doc, "**Value (10 min).** The valuation summary: audience, impressions, and the realtor-side arithmetic (one referred transaction covers the sponsorship).")
    bullet(doc, "**The ask (10 min).** Open at $15,000 for the 2027 title position. Listen. Step down the ladder only on a real objection.")
    bullet(doc, "**Close (5 min).** Agree a decision date and who sends the term sheet. If AJ wants out of the jersey, offer the Platinum partner tier on the spot.")

    section(doc, "Watch-outs")
    bullet(doc, "Do not reference Ezra's willingness to let Vantage West go. It is context for you, not leverage in the room.")
    bullet(doc, "Confirm with Crystal before the meeting whether the 2026 $12,500 was invoiced and paid. Walking in with an unpaid balance changes the conversation.")
    bullet(doc, "Turner Volkswagen is the quiet alternative for the jersey. Do not name them to AJ; just know the floor is real.")
    bullet(doc, "**Kit timing.** The Admiral kit launches September 2027, so the title position you are selling is the 2027/28 kit onward; the current kit carries the Vantage West logo through summer 2027. Pitch a two-season term (Sept 2027 to Aug 2029) at the new rate, with the Jan to Aug 2027 bridge covered by the existing arrangement. Confirm with Crystal whether the tracker's Dec 2027 expiry or the Fall 2026 end date is the one the club recognises.")
    bullet(doc, "**Sleeves are now a separate product.** The club will sell the left and right sleeve positions on the competitive kit (about $3,500 each in the asset inventory). Use one as an add-on if AJ wants more than the front at $15,000, or hold both for a second brand. Do not fold them into the title price.")
    return save(doc, "KCITY FC - AJ Hazzi Meeting Prep.docx")


# =====================================================================
# 5. Sponsorship valuation model (xlsx)
# =====================================================================

def build_valuation_model():
    wb = Workbook()

    # ---- Inputs ----
    ws = wb.active
    ws.title = "Inputs"
    sheet_header(ws, ["Input", "Value", "Unit", "Confidence", "Source / how to verify"])
    inputs = [
        ("Unique member contacts (parents and players) on the club email list", 2952, "contacts", "High", "Sponsorship Potential.xlsx, Raw tab, Jan 2026 export: 3,556 rows, 2,952 unique emails"),
        ("Households represented (contacts / 2)", "=B2/2", "households", "Medium", "Derived: most families register two parent emails"),
        ("Registered players 2026/27", 700, "players", "Medium", "Estimate: ~31 competitive team tabs in [2026] MASTER ROSTER plus 300 to 400 minis (Seven Messages one-pager). Verify with Michele / PowerUp."),
        ("Competitive jerseys in the 2027 Admiral order", 325, "jerseys", "Medium", "Tracker archive says 250 to 400; midpoint used. Verify with Crystal / Brad."),
        ("Player-season touchpoints (training + games) per player", 100, "sessions/yr", "Medium", "Seven Messages one-pager: roughly 100 opportunities to train the position this year"),
        ("Spectators per touchpoint who see a jersey", 25, "people", "Medium", "Assumption: own team, opponents, families at games; fewer at training. Conservative."),
        ("Instagram followers", None, "followers", "Verify", "Not on file. Check instagram.com/kelownacityfc and enter."),
        ("Instagram posts per year that feature the sponsor", 4, "posts", "High", "Quarterly thank-you post per tracker Sheet15 recognition schedule"),
        ("Newsletter sends per year", 12, "sends", "High", "Monthly newsletter recognition per tracker"),
        ("Newsletter open rate", 0.35, "share", "Medium", "Typical PowerUp club newsletter range 30% to 45%; verify in PowerUp"),
        ("Football Factory visits per year (players + parents)", 50000, "visits", "Medium", "~700 players x ~60 indoor visits + a parent on roughly 20% of visits. Verify with Factory schedule."),
        ("Watch parties per year", 6, "events", "Medium", "Watch-party series launched June 2026 with Turner Volkswagen; count for 2027 TBD"),
        ("Include watch-party presenting rights in the title package (1 = yes, 0 = no)", 0, "toggle", "High", "Default 0: Turner Volkswagen currently holds this. Switch to 1 only if the title package absorbs it."),
        ("CPM equivalent: branded apparel impressions (local out-of-home benchmark)", 8.0, "$ per 1,000", "Medium", "Local OOH/transit CPMs commonly $4 to $12; mid used. Sensitivity tab runs $5 / $8 / $11."),
        ("Market rate: indoor facility signage, one prominent sign for a year (comparable)", 2500.0, "$ per year", "Medium", "KYSA (cross-town) sells facility banners at $1,500 and field signs at $1,000/yr; facility naming $5,000/yr. Platinum signage at the Factory sits between. Verify against a Kelowna rink-board rate card."),
        ("Value per sponsored newsletter send (flat, ~3,000 contacts)", 150.0, "$ per send", "Medium", "Sponsored placement in a community newsletter of ~3,000 contacts; $100 to $200 typical"),
        ("Value per sponsored Instagram post", 150.0, "$ per post", "Medium", "Micro-community account; adjust once follower count is known"),
        ("Value per event presenting right", 400.0, "$ per event", "Medium", "Local event sponsorship, 80 attendees, signage + mention"),
        ("Intangible premium: title + category exclusivity + 10-year family audience", 0.25, "share of tangible", "Medium", "Barootes approach: 10% to 50% premium for exclusivity and audience fit. 25% used."),
        ("Kelowna benchmark home price", 900000, "$", "Medium", "Verify current CREA / AIR benchmark; used only for the sponsor-side ROI tab"),
        ("Realtor commission share on one side of a transaction", 0.0225, "share", "Medium", "Illustrative; AJ will know the real number"),
        ("Share of households that move in a given year", 0.03, "share", "Medium", "Canadian mobility is roughly 3% to 5% per year; conservative"),
    ]
    r = sheet_rows(ws, inputs)
    for row in ws.iter_rows(min_row=2, max_row=r - 1, min_col=2, max_col=2):
        for c in row:
            c.fill = INPUT_FILL
    widths(ws, [62, 14, 16, 12, 90])
    ws.freeze_panes = "A2"

    # Named cell references (row numbers follow the list order above)
    REF = {name: f"Inputs!$B${i + 2}" for i, (name, *_rest) in enumerate(inputs)}
    def ref(prefix):
        for k, v in REF.items():
            if k.startswith(prefix):
                return v
        raise KeyError(prefix)

    # ---- Asset valuation ----
    av = wb.create_sheet("Asset valuation")
    sheet_header(av, ["Asset in the title package", "Quantity formula", "Impressions / units per year", "Rate", "Tangible value ($)", "Notes"])
    assets = [
        ("Front-of-jersey logo, all competitive kits", "jerseys x touchpoints x spectators",
         f"={ref('Competitive jerseys')}*{ref('Player-season touchpoints')}*{ref('Spectators per touchpoint')}",
         f"={ref('CPM equivalent: branded apparel')}/1000", "Largest asset. Exclusive, worn every session for a full season."),
        ("Factory Platinum signage (indoor home)", "one prominent sign, market comparable",
         "1", f"={ref('Market rate: indoor facility signage')}", "Dwell-time environment; parents sit for 60 to 90 minutes. ~50,000 visits a year (Inputs)."),
        ("Monthly newsletter recognition (logo + link)", "sends x flat rate",
         f"={ref('Newsletter sends')}", f"={ref('Value per sponsored newsletter')}", "~12,400 opens a year at the open rate on Inputs."),
        ("Quarterly Instagram thank-you posts and stories", "posts", f"={ref('Instagram posts per year')}", f"={ref('Value per sponsored Instagram post')}", "Re-rate once follower count is entered."),
        ("Watch-party presenting rights", "events x toggle", f"={ref('Watch parties per year')}*{ref('Include watch-party')}", f"={ref('Value per event presenting')}", "Currently held by Turner Volkswagen; counts only when the toggle on Inputs is 1."),
        ("Two website feature articles per year", "articles", "2", "250", "Evergreen content with backlink."),
        ("Yeti, banner, recognition at Candy Cane Cup and KCITY Cup", "allowance", "1", "600", "Hard-cost items plus event presence."),
    ]
    rr = 2
    for name, qf, qty, rate, note in assets:
        av.cell(row=rr, column=1, value=name)
        av.cell(row=rr, column=2, value=qf)
        av.cell(row=rr, column=3, value=qty)
        av.cell(row=rr, column=4, value=rate)
        av.cell(row=rr, column=5, value=f"=C{rr}*D{rr}")
        av.cell(row=rr, column=6, value=note)
        for c in range(1, 7):
            cell = av.cell(row=rr, column=c)
            cell.font = BODY_FONT
            cell.border = BORDER
            cell.alignment = WRAP
        av.cell(row=rr, column=5).fill = CALC_FILL
        av.cell(row=rr, column=3).number_format = "#,##0"
        av.cell(row=rr, column=4).number_format = "0.0000"
        av.cell(row=rr, column=5).number_format = "$#,##0"
        rr += 1
    last = rr - 1
    av.cell(row=rr, column=1, value="Tangible subtotal").font = BOLD
    av.cell(row=rr, column=5, value=f"=SUM(E2:E{last})").font = BOLD
    av.cell(row=rr, column=5).number_format = "$#,##0"
    av.cell(row=rr + 1, column=1, value="Intangible premium (exclusivity, title, audience fit)").font = BOLD
    av.cell(row=rr + 1, column=5, value=f"=E{rr}*{ref('Intangible premium')}").font = BOLD
    av.cell(row=rr + 1, column=5).number_format = "$#,##0"
    av.cell(row=rr + 2, column=1, value="Fair market value of the title package").font = BOLD
    av.cell(row=rr + 2, column=5, value=f"=E{rr}+E{rr+1}").font = BOLD
    av.cell(row=rr + 2, column=5).number_format = "$#,##0"
    av.cell(row=rr + 2, column=5).fill = CALC_FILL
    widths(av, [46, 34, 22, 12, 18, 70])
    av.freeze_panes = "A2"
    fmv_cell = f"'Asset valuation'!$E${rr + 2}"
    tang_cell = f"'Asset valuation'!$E${rr}"

    # ---- Sensitivity ----
    sv = wb.create_sheet("Sensitivity")
    sheet_header(sv, ["Scenario", "Apparel CPM", "Spectators per touchpoint", "Jersey impressions", "Jersey value ($)", "Other tangible ($)", "Tangible ($)", "With premium ($)"])
    scen = [("Low", 5.0, 15), ("Base", 8.0, 25), ("High", 11.0, 35)]
    rr = 2
    for n, cpm, spec in scen:
        sv.cell(row=rr, column=1, value=n)
        sv.cell(row=rr, column=2, value=cpm)
        sv.cell(row=rr, column=3, value=spec)
        sv.cell(row=rr, column=4, value=f"={ref('Competitive jerseys')}*{ref('Player-season touchpoints')}*C{rr}")
        sv.cell(row=rr, column=5, value=f"=D{rr}*B{rr}/1000")
        sv.cell(row=rr, column=6, value=f"={tang_cell}-'Asset valuation'!$E$2")
        sv.cell(row=rr, column=7, value=f"=E{rr}+F{rr}")
        sv.cell(row=rr, column=8, value=f"=G{rr}*(1+{ref('Intangible premium')})")
        for c in range(1, 9):
            cell = sv.cell(row=rr, column=c)
            cell.font = BODY_FONT
            cell.border = BORDER
        sv.cell(row=rr, column=4).number_format = "#,##0"
        for c in (5, 6, 7, 8):
            sv.cell(row=rr, column=c).number_format = "$#,##0"
        rr += 1
    sv.cell(row=rr + 1, column=1, value="Read: the opening ask ($15,000) should sit at or below Base with premium, and the floor ($10,000) between Low and Base. The floor is also a scarcity decision: below $10,000 the front of the jersey is worth more to the next realty or dealership brand than to the club.").font = BODY_FONT
    widths(sv, [12, 14, 22, 18, 16, 18, 14, 18])

    # ---- Comparables ----
    cp = wb.create_sheet("Comparables")
    sheet_header(cp, ["Club", "Package", "Price", "What it buys", "Players / teams covered", "Per-player rate", "Source (read 4 Nov 2026)"])
    comps = [
        ("Kelowna Youth Soccer Association (cross-town)", "Select Program game kits", "$25,000 / yr (or $1,900 per team)", "Premier logo on home + away jerseys, ~25 to 30 games per team, website recognition", "300 players, 17 select teams, 2 kits each", "=25000/300", "KYSA Sponsorship Opportunities 2026 PDF (rampinteractive)"),
        ("Kelowna Youth Soccer Association", "Grassroots Program kit", "$27,500 / yr", "Premier logo on all grassroots jerseys, homepage main sponsor", "700 players, 50 teams, 1 kit each", "=27500/700", "same"),
        ("Kelowna Youth Soccer Association", "Select training kit", "$12,000 / yr", "Logo on training jersey, ~1,080 sessions across select teams", "300 players, 15 teams", "=12000/300", "same"),
        ("Kelowna Youth Soccer Association", "Facility naming", "$5,000 / yr, min 3 years", "Indoor facility named for the sponsor", "n/a", "", "same"),
        ("Kelowna Youth Soccer Association", "Field sign / facility banner", "$1,000 / yr; $1,500", "Single sign or banner", "n/a", "", "same"),
        ("Pinnacles FC (South Okanagan)", "Platinum", "from $15,000 / yr", "Front-of-jersey logo on all competitive teams, year-round signage, priority digital, event recognition", "all competitive teams (count not published)", "", "pinnaclesfc.ca sponsorship page"),
        ("Prince Rupert Youth Soccer Association", "Platinum", "$3,000 to $5,000 / yr, 3 years", "Front-jersey naming on futsal camp and senior team shirts, signage, website", "small club", "", "pryouthsoccer.ca"),
        ("Kelowna City FC (own published tiers)", "Platinum / Platinum+", "$10,000 / $15,000", "Published on kelownacityclub.com; benefits not itemised on the page", "~325 competitive jerseys (Inputs)", f"=15000/{ref('Competitive jerseys')}", "kelownacityclub.com/sponsorship-packages"),
    ]
    rr2 = sheet_rows(cp, comps)
    for row in range(2, rr2):
        cp.cell(row=row, column=6).number_format = "$#,##0"
    cp.cell(row=rr2 + 1, column=1, value="Cross-check: KCITY's title jersey at KYSA's select per-player rate").font = BOLD
    cp.cell(row=rr2 + 1, column=3, value=f"=F2*{ref('Competitive jerseys')}").number_format = "$#,##0"
    cp.cell(row=rr2 + 2, column=1, value="Cross-check: KCITY's title jersey at KYSA's grassroots per-player rate").font = BOLD
    cp.cell(row=rr2 + 2, column=3, value=f"=F3*{ref('Competitive jerseys')}").number_format = "$#,##0"
    cp.cell(row=rr2 + 3, column=1, value="Read: the cross-town club prices jersey-front exposure at roughly $39 to $83 per player per year. At 325 competitive jerseys that brackets $12,700 to $27,000, which puts $15,000 at the low end of market, not the high end.").font = BODY_FONT
    widths(cp, [40, 26, 26, 60, 34, 14, 44])

    # ---- Sponsor-side ROI ----
    ro = wb.create_sheet("Sponsor ROI (Vantage West)")
    sheet_header(ro, ["Line", "Value", "Note"])
    roi = [
        ("Households in the club audience", f"={ref('Households represented')}", "From Inputs"),
        ("Households that move in a year", f"=B2*{ref('Share of households that move')}", "At the mobility share on Inputs"),
        ("Gross commission on one side of one benchmark transaction", f"={ref('Kelowna benchmark home price')}*{ref('Realtor commission share')}", "Illustrative; AJ will have the real number"),
        ("Transactions needed to cover a $15,000 title sponsorship", "=15000/B4", "Fewer than one"),
        ("Share of moving households Vantage West must win to break even", "=B5/B3", "The question for AJ: is the club audience worth this share of its moves?"),
    ]
    rr = sheet_rows(ro, roi)
    for row in range(2, rr):
        ro.cell(row=row, column=2).fill = CALC_FILL
    ro.cell(row=2, column=2).number_format = "#,##0"
    ro.cell(row=3, column=2).number_format = "#,##0.0"
    ro.cell(row=4, column=2).number_format = "$#,##0"
    ro.cell(row=5, column=2).number_format = "0.00"
    ro.cell(row=6, column=2).number_format = "0.0%"
    widths(ro, [62, 16, 70])

    # ---- Summary ----
    sm = wb.create_sheet("Summary", 0)
    sm["A1"] = "KCITY FC title jersey sponsorship: what it is worth"
    sm["A1"].font = Font(name="Calibri", size=14, bold=True)
    sm["A2"] = f"Prepared {DATE_LONG}. Every number traces to the Inputs tab with a confidence tag. Yellow cells are inputs; blue cells are calculated."
    sm["A2"].font = BODY_FONT
    lines = [
        ("Tangible value of the title package (base case)", f"={tang_cell}"),
        ("Fair market value with 25% exclusivity premium", f"={fmv_cell}"),
        ("Low scenario, with premium", "=Sensitivity!H2"),
        ("High scenario, with premium", "=Sensitivity!H4"),
        ("Opening ask", 15000),
        ("Current rate", 12500),
        ("Floor", 10000),
        ("Transactions Vantage West needs to break even at $15,000", "='Sponsor ROI (Vantage West)'!B5"),
    ]
    rr = 4
    for label, val in lines:
        sm.cell(row=rr, column=1, value=label).font = BOLD
        c = sm.cell(row=rr, column=2, value=val)
        c.font = BODY_FONT
        c.number_format = "$#,##0" if rr < 11 else "0.00"
        c.fill = CALC_FILL
        rr += 1
    sm.cell(row=rr + 1, column=1, value="How to defend it in the room").font = BOLD
    notes = [
        "1. The jersey is the asset. A logo worn by ~325 players for ~100 sessions in front of ~25 people each time is roughly 800,000 branded impressions a year; at a mid out-of-home rate that alone is worth about $6,500 before anything else.",
        "2. The cross-town comparable settles it. KYSA sells jersey-front exposure at $25,000 for 300 select players and $27,500 for 700 grassroots players ($39 to $83 per player). KCITY's 325 jerseys at those rates bracket $12,700 to $27,000. See the Comparables tab.",
        "3. Everything else is additive and documented: Factory signage (comparable to a $2,500 facility sign), 12 newsletter placements to ~3,000 contacts, quarterly social, two web features, event presence.",
        "4. The premium is for exclusivity: one realty brand on the front of every competitive shirt in a 10-year family audience. Barootes puts that premium between 10% and 50%; the model uses 25%.",
        "5. For a realtor the test is simpler: one referred transaction from ~1,500 club households pays for the whole package.",
        "6. Be honest about what is estimated. Three inputs are Medium confidence (players, jerseys, Instagram). Say so if asked; it builds trust and none of them move the answer below the floor.",
    ]
    for i, n in enumerate(notes):
        sm.cell(row=rr + 2 + i, column=1, value=n).font = BODY_FONT
        sm.cell(row=rr + 2 + i, column=1).alignment = WRAP
    widths(sm, [110, 18])

    p = OUT_DIR / "KCITY FC - Sponsorship Valuation Model.xlsx"
    wb.save(str(p))
    print("wrote", p)
    return p


# =====================================================================
# 6. Creative Trophies needs chart (xlsx)
# =====================================================================

def build_trophies_chart():
    """Needs projection for Jess at Creative Trophies & Gifts, from Joshua's list of 4 Nov 2026."""
    wb = Workbook()

    # ---- Projection for Jess (presentable) ----
    ws = wb.active
    ws.title = "Projection for Jess"
    ws["A1"] = "Kelowna City FC: trophy, medal and engraving needs, 2026 to 2031"
    ws["A1"].font = Font(name="Calibri", size=14, bold=True)
    ws["A2"] = f"Prepared {DATE_LONG}. Confirmed needs from the club; quantities in yellow are the club's working numbers and can be refined with Jess."
    ws["A2"].font = BODY_FONT
    sheet_header(ws, ["Item", "What it is for", "Now (2026/27 season)", "Annual, steady state", "5-year total (to 2031)", "Notes for Jess"], row=4)
    needs = [
        ("Engraved badges for existing trophies", "Winner plates added to the club's perpetual trophies each season", 10, 20, "=C5+D5*4",
         "10 needed now; grows to about 20 a year as more age groups get a trophy. Consistent plate size and font across all trophies."),
        ("Age-group cup / trophy (perpetual)", "One per age group, engraved annually", 1, 2, 10,
         "Club has 1 today and needs 10 over five years, roughly two a year. Standard design so the case reads as a set."),
        ("Little Bear Tournament trophy", "One-off tournament trophy", 1, 0, 1,
         "Single build; annual engraving plate afterwards (counted under badges)."),
        ("KCITY Cup awards", "Individual awards for the club's own cup", 30, 45, "=30+40+45+50+60",
         "30 this year, growing to about 60 within five years (30, 40, 45, 50, 60 shown)."),
        ("Candy Cane Cup badges", "Winner badges for the holiday cup", None, None, "=IF(ISNUMBER(D9),D9*5,\"\")",
         "Quantity to confirm with Michele (2025 used 100 ribbons). Enter the per-year number in D9 and the 5-year total fills in."),
        ("Candy Cane Cup perpetual plaque", "Wall plaque with dozens of badge positions, engraved every year", 1, 0, 1,
         "One build now with room for 24 to 48 small badges; one or two badges engraved per year thereafter."),
        ("Candy Cane Cup plaque badges (annual engraving)", "Small badges added to the plaque each year", 1, 2, "=C11+D11*4",
         "Winner and runner-up per year; confirm whether one per age group."),
    ]
    r = sheet_rows(ws, needs, start_row=5)
    for row in range(5, r):
        for col in (3, 4, 5):
            ws.cell(row=row, column=col).fill = INPUT_FILL
    ws.cell(row=r, column=1, value="Total pieces").font = BOLD
    for col in (3, 4, 5):
        L = get_column_letter(col)
        ws.cell(row=r, column=col, value=f"=SUM({L}5:{L}{r-1})").font = BOLD
    ws.cell(row=r + 2, column=1, value="Timing").font = BOLD
    ws.cell(row=r + 3, column=1, value="Fall league awards are needed in hand by Tuesday, December 8, 2026 (last league day Saturday, December 12). Everything else is annual and can be scheduled with Jess.").font = BODY_FONT
    ws.cell(row=r + 3, column=1).alignment = WRAP
    ws.merge_cells(start_row=r + 3, start_column=1, end_row=r + 3, end_column=6)
    ws.row_dimensions[r + 3].height = 30
    widths(ws, [40, 46, 20, 20, 22, 70])
    ws.freeze_panes = "A5"

    # ---- Unconfirmed, for discussion (Joshua's earlier estimates, not yet confirmed by the club) ----
    u = wb.create_sheet("Unconfirmed ideas")
    u["A1"] = "Possible additional items, not confirmed by the club. Do not present these to Jess as needs."
    u["A1"].font = BOLD
    sheet_header(u, ["Item", "Use", "Annual estimate", "Why it might be wanted", "Who decides"], row=3)
    ideas = [
        ("Player medals for league and cup winners", "Every player on a winning team", 300, "Standard youth-club practice; not on the club's confirmed list", "Ezra / Michele"),
        ("Goalkeeper award per age group", "Chosen with the GK rubric", 12, "Rubric is being distributed; award format not yet decided", "Joshua / Ezra"),
        ("Player of the Month plaque", "Steven's February 2026 proposal", 12, "Only if the programme is approved", "Ezra"),
        ("Coach and volunteer recognition plaques", "Year-end, per Recognition Framework", 40, "Framework exists; recognition item not chosen", "Ezra / Crystal"),
        ("Jersey cresting for award kits", "Creative Trophies offers cresting", 100, "Decide between Admiral and Creative Trophies for 2027 kit", "Crystal"),
    ]
    sheet_rows(u, ideas, start_row=4)
    widths(u, [40, 36, 16, 60, 18])

    # ---- Proposed terms ----
    t = wb.create_sheet("Proposed terms")
    sheet_header(t, ["Term", "Proposal", "Status"])
    terms = [
        ("Preferred vendor", "Creative Trophies & Gifts is the club's exclusive supplier for trophies, badges, plaques, medals, ribbons and engraving for the 2027 season, with first right on jersey cresting and promotional items.", "For Crystal and Ezra approval"),
        ("Trophy case naming", "The Football Factory trophy case is named for Creative Trophies & Gifts, with an engraved plate and a line in the Legacy Wall copy.", "For Crystal and Ezra approval"),
        ("Larger case and custom build", "Julian to scope a larger, custom-built case for the Factory lobby sized for 10 age-group cups, the Little Bear trophy and the Candy Cane plaque. Club supplies wall space and a budget ceiling; Creative Trophies supplies design and build at cost or in kind against the sponsorship level.", "Raise with Jess and Julian"),
        ("Perks page", "Creative Trophies listed on the member perks page with a stated member discount (suggest 10% on personal orders) and a link; promoted in one newsletter per quarter.", "For Crystal and Ezra approval"),
        ("Sponsorship level", "In-kind value of awards supplied over the season, plus the case build, mapped to the Factory package ladder (Bronze $555 tile through Platinum). Tracker row currently says 'awaiting level of sponsorship'.", "Crystal to set"),
        ("Recognition", "Logo on the awards page of the website, mention at every awards presentation, quarterly social thank-you.", "Standard"),
    ]
    sheet_rows(t, terms)
    widths(t, [26, 110, 28])

    # ---- Questions for Jess ----
    q = wb.create_sheet("Questions for Jess")
    sheet_header(q, ["#", "Question", "Why it matters"])
    qs = [
        (1, "What is your lead time in late November and early December for engraved badges and cups? We need the fall league awards in hand by Tuesday, December 8 (last league day is Saturday, December 12).", "Sets the order deadline; likely around November 17."),
        (2, "If we send art and names by that date, can you commit to December 8?", "Converts lead time into a commitment."),
        (3, "For the age-group cups (10 over five years), can we lock a standard design and price now so each year's additions match?", "The case should read as a set."),
        (4, "For the Candy Cane Cup plaque, what badge format gives us 24 to 48 positions and easy annual engraving?", "One build now, decades of engraving."),
        (5, "What does a larger trophy case for the Factory lobby look like, and would Julian take on a custom build? Rough budget range?", "Trophy case naming depends on having a case worth naming."),
        (6, "Would you supply awards in kind as our preferred vendor, with the case named for Creative Trophies and a perks-page listing in return? What level makes sense to you?", "Closes the 'awaiting level of sponsorship' row."),
        (7, "Can you do jersey cresting for award kits, and at what unit price?", "Decides whether cresting sits with Admiral or Creative Trophies."),
        (8, "Best direct line and email for you for orders, and for Julian for the case?", "Fills the contact gap in the tracker."),
    ]
    sheet_rows(q, qs)
    widths(q, [5, 110, 50])

    p = OUT_DIR / "KCITY FC - Creative Trophies Needs Chart.xlsx"
    wb.save(str(p))
    print("wrote", p)
    return p


# =====================================================================
# 7. Goalkeeper award rubric (docx)
# =====================================================================

def build_gk_rubric():
    doc = new_genesis_doc(footer=False)
    title(doc, "GOALKEEPER AWARD RUBRIC")
    subtitle(doc, f"For team coaches selecting goalkeeper awards  |  Kelowna City FC  |  {DATE_LONG}")

    section(doc, "Purpose")
    body(doc, "This rubric gives every coach the same lens for choosing a goalkeeper award, so the award rewards how a keeper trains and plays, not the scoreline. It follows the club's goalkeeper philosophy: technique first, brave decisions, communication, and resilience after mistakes. Score each eligible keeper on the five criteria below, add the scores, and use the tie-break rules if needed.")

    section(doc, "Eligibility")
    bullet(doc, "Registered as a goalkeeper with the club (core or enhanced) and played at least half of the segment's matches in goal, per the club's minimum-50% rule.")
    bullet(doc, "Attended at least 70% of goalkeeper training sessions offered in the segment.")
    bullet(doc, "One award per age group per segment unless the club decides otherwise.")

    section(doc, "Criteria and anchors (score 1 to 5)")
    make_table(doc, ["Criterion", "1 (emerging)", "3 (competent)", "5 (exceptional)", "Evidence to look for"], [
        ["**Technical:** handling, footwork, set position, dives, catches at head height", "Frequent drops; feet flat; dives late", "Secure handling most of the time; set before the strike", "Clean handling under pressure; moves early; makes the hard save look simple", "Training clips, match saves, T1TAN technique cues"],
        ["**Distribution and build-up:** throws, kicks, decisions with the ball", "Kicks long by default; slow release", "Picks the right option most of the time", "Starts attacks; varies distribution; composed under press", "Pass completion, assists from distribution, sweeper actions"],
        ["**Tactical:** positioning, angles, starting position, 1v1 decisions", "Deep on the line; caught out of position", "Good angles; reads most situations", "Anticipates; manages space behind the line; wins 1v1s by decision", "Shots faced vs saves, crosses claimed, 1v1 outcomes"],
        ["**Communication and leadership:** organises the defence, talks early", "Quiet; reacts", "Talks on set pieces and when asked", "Constant, specific, early; defenders trust the voice", "Coach and teammate observation"],
        ["**Character:** resilience after errors, effort in training, coachability, teammate", "Head drops after a goal; inconsistent effort", "Recovers within the match; works hard", "Resets immediately; lifts others; asks for feedback and applies it", "Attendance, response after conceding, feedback from GK coach"],
    ], col_widths_in=[1.5, 1.2, 1.2, 1.4, 1.4])

    section(doc, "Scoring")
    bullet(doc, "Maximum score 25. Technical and Character carry the most weight in the club's philosophy; if you want a weighted total, double those two (maximum 35).")
    bullet(doc, "Score every eligible keeper, not only the one you have in mind. Write one line of evidence for any 1 or 5.")
    bullet(doc, "Ask the goalkeeper coach for a training score on Technical and Character before finalising. Matches show results; training shows habits.")

    section(doc, "Tie-break rules")
    bullet(doc, "1. Higher Character score.")
    bullet(doc, "2. Higher goalkeeper-training attendance.")
    bullet(doc, "3. Goalkeeper coach's call, explained to both players.")

    section(doc, "What the award is not")
    bullet(doc, "Not a clean-sheet count. A keeper behind a strong defence can win that by standing still.")
    bullet(doc, "Not a reward for the loudest parent or the longest kick.")
    bullet(doc, "Not a comparison across age groups. Score within the group.")

    section(doc, "Scoring sheet")
    make_table(doc, ["Keeper", "Technical", "Distribution", "Tactical", "Communication", "Character", "Total", "Evidence (one line)"], [
        ["", "", "", "", "", "", "", ""],
        ["", "", "", "", "", "", "", ""],
        ["", "", "", "", "", "", "", ""],
        ["", "", "", "", "", "", "", ""],
    ], col_widths_in=[1.3, 0.7, 0.8, 0.7, 0.9, 0.7, 0.6, 1.6])
    body(doc, "Return completed sheets to the goalkeeper coach before awards are ordered.", justify=False)
    return save(doc, "KCITY FC - Goalkeeper Award Rubric.docx")


# =====================================================================
# 8. SET GK marketing ask (docx)
# =====================================================================

def build_setgk_ask():
    doc = new_genesis_doc(footer=False)
    title(doc, "SET GK MARKETING ASK")
    subtitle(doc, f"Email draft to Yann Fillion plus the go / no-go frame  |  {DATE_LONG}")

    section(doc, "Where this stands")
    bullet(doc, "Oct 22 call: three-day premium holiday camp, mornings roughly 9:00 to 12:30, $500 per keeper including two pairs of gloves, viable at 10 to 12 keepers; Yann said travel and glove costs come off before any revenue share; Harry Butler (UBC Okanagan) as possible coach; Yann proposed a formal document by Oct 23 and a registration target of Nov 20.")
    bullet(doc, "As of today no formal document has arrived in the inbox. Yann leaves for preseason around Jan 10, so the camp has to be locked in by early December or it moves to next winter.")
    bullet(doc, "Ownership decisions (Ezra and Crystal) on the four items in the Oct 14 memo are still the gate. The camp's marketing contribution is one of the inputs to that decision.")

    section(doc, "Send details")
    bullet(doc, "**To:** Yann Fillion, cateam@setgk.com (WhatsApp +1 613 897-9696 if no reply in 48 hours)")
    bullet(doc, "**Subject:** KCITY FC holiday keeper camp: marketing plan and the written proposal")

    section(doc, "Email body")
    body(doc, "Hi Yann,", justify=False)
    body(doc, "Thanks again for the call on the 22nd. Our keepers are still talking about the gloves, and the camp idea has real pull with parents. I am bringing it to our owners for a go or no-go decision, and the one piece I cannot answer for them yet is marketing: what SET GK will put behind the camp before and after, so we are not relying on club channels alone to reach 10 to 12 registrations by your Nov 20 target.")
    body(doc, "Could you set out, in writing, what SET GK will contribute? Specifically:")
    bullet(doc, "**Before the camp:** posts from SET GK's channels (which accounts, how many posts, approximate reach), an email to your Okanagan and BC list, co-branded flyer and social graphics from your design team, and a registration landing page or code we can share.")
    bullet(doc, "**During the camp:** branded presence (pop-up, banner, product table), photo and video capture, and any athlete or ambassador content with Harry.")
    bullet(doc, "**After the camp:** a recap post and video, individual keeper features we can share with families, and a restock code for attendees.")
    bullet(doc, "**Numbers:** follower counts for the accounts you would use and the size of the email list, so I can show our owners the reach honestly.")
    body(doc, "Alongside that, could you send the formal partnership document you mentioned for Oct 23? I would like to put gloves, exclusivity wording (we are proposing \"goalkeeping gloves\"), and the camp terms in front of ownership together, including how the $500 splits after travel and glove cost.")
    body(doc, "If I can have both by the end of next week, I can give you a clear yes or no before the end of November and we keep the January window.")
    body(doc, "Best,", justify=False)
    body(doc, "Joshua", justify=False)

    section(doc, "Go / no-go frame (for the ownership check-in)")
    make_table(doc, ["Criterion", "Go if", "No-go if"], [
        ["SET GK marketing commitment", "Written plan with named channels, reach numbers and at least one email send to their list before registration closes", "Verbal only, or reach depends entirely on club channels"],
        ["Written terms", "Term sheet covering gloves, exclusivity limited to goalkeeping gloves, camp revenue split after travel and gloves, who collects fees", "No document by mid-November"],
        ["Registrations", "10 confirmed by the decision date (use Nov 20 unless ownership sets another)", "Fewer than 8 with no marketing lift coming"],
        ["Dates and coach", "Three mornings confirmed before Jan 10 with the coach of record named and insurance covered", "Dates slip past Yann's departure"],
        ["Facility", "Football Factory mornings booked and not displacing paid programming", "No indoor slot without cost"],
        ["Club margin", "Positive after gloves, travel, facility and coach pay, at 10 keepers", "Break-even depends on 12+"],
    ], col_widths_in=[1.6, 2.6, 2.5])
    body(doc, "Cross-reference the separate camp document for the budget lines; this frame is the decision gate, not the budget.")
    return save(doc, "KCITY FC - SET GK Marketing Ask - Email Draft.docx")


# =====================================================================
# 9. Biweekly committee report (xlsx)
# =====================================================================

def build_committee_report():
    wb = Workbook()
    ws = wb.active
    ws.title = "Period 1 (Nov 4-17)"
    ws["A1"] = "KCITY FC Sponsorship Committee: biweekly activity report"
    ws["A1"].font = Font(name="Calibri", size=13, bold=True)
    ws["A2"] = "Period: Nov 4 to Nov 17, 2026. Prepared by Joshua Marshall. Recipients: Evan, Charmaine, Crystal, Ezra, Steven."
    ws["A2"].font = BODY_FONT
    sheet_header(ws, ["Organisation", "Owner", "Stage", "Emailed (date)", "Called (date)", "Met (date)", "Discussed (summary)", "Next step", "Due", "Amount / terms"], row=4)
    rows = []
    stage = {
        "Vantage West Realty": "Renewal: title jersey", "Discovery Glass": "Renewal", "Turner Volkswagen": "New lead",
        "Glenmore Dental": "Renewal: spring ask", "Sunbelt Rentals": "Renewal: annual gifting", "Joe & Sons Concrete": "Renewal: annual gifting",
        "Kelowna Sand & Gravel": "Lapsed", "Precision Greens": "Active: banner outstanding", "Wiltech": "Renewal", "Fix Auto Kelowna": "Renewal",
        "Creative Trophies & Gifts": "Package to create", "Pakwaan Restaurant": "Active: cheque pickup", "Illichmann's Meats": "Active",
        "Sunset Ranch": "New: 3 banners", "OK Civil": "Approval pending", "Hub International": "New: $5,000 x 3 years",
    }
    for s, lead, name, email, phone, terms, gap in SPONSORS:
        rows.append((s, lead, stage.get(s, ""), "", "", "", "", "Fill contact gap" if gap != "Complete." else "", "", terms))
    sheet_rows(ws, rows, start_row=5)
    widths(ws, [28, 16, 24, 14, 14, 14, 44, 30, 12, 34])
    ws.freeze_panes = "A5"

    sm = wb.create_sheet("Summary", 0)
    sm["A1"] = "Biweekly summary (counts update from the period tab)"
    sm["A1"].font = Font(name="Calibri", size=13, bold=True)
    sheet_header(sm, ["Measure", "Count", "Note"], row=3)
    p = "'Period 1 (Nov 4-17)'"
    lines = [
        ("Organisations tracked", f"=COUNTA({p}!A5:A200)", ""),
        ("Emailed this period", f"=COUNTA({p}!D5:D200)", "Any row with an email date"),
        ("Called this period", f"=COUNTA({p}!E5:E200)", ""),
        ("Met this period", f"=COUNTA({p}!F5:F200)", ""),
        ("Discussed (any note)", f"=COUNTA({p}!G5:G200)", ""),
        ("Next steps with a due date", f"=COUNTA({p}!I5:I200)", ""),
    ]
    sheet_rows(sm, lines, start_row=4)
    sm.cell(row=11, column=1, value="How to use: copy the period tab, rename it for the next two weeks, clear the date columns, keep the rows. Email the Summary and the period tab every second Tuesday.").font = BODY_FONT
    widths(sm, [36, 10, 40])

    p = OUT_DIR / "KCITY FC - Sponsorship Committee Biweekly Report.xlsx"
    wb.save(str(p))
    print("wrote", p)
    return p


# =====================================================================
# main
# =====================================================================

def main():
    ensure_out()
    build_plan_md()
    html = build_plan_html()
    for fn in (build_contact_gaps_email, build_aj_prep, build_valuation_model, build_trophies_chart,
               build_gk_rubric, build_setgk_ask, build_committee_report):
        try:
            fn()
        except PermissionError as exc:
            # File is open in Word / Excel on the user's machine; leave the existing copy in place.
            print("SKIPPED (file open elsewhere):", exc.filename)
    if os.name == "nt":
        try:
            subprocess.run(["cmd", "/c", "start", "chrome", str(html)], check=False)
        except Exception as exc:  # pragma: no cover
            print("could not open Chrome:", exc)


if __name__ == "__main__":
    main()
