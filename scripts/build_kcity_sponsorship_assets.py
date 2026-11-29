"""
Build the KCITY FC sponsorship asset inventory and marketing-reach workbook.

Output: C:\\Users\\joshu\\OneDrive\\KCITY FC\\03 - Sponsorship\\2026-11 Partnerships Plan\\
        KCITY FC - Sponsorship Asset Inventory and Reach.xlsx

Tabs
  Read me          how the workbook works, colour code, confidence tags
  Reach            every audience number the club can sell against, with source + confidence
  Asset inventory  every sellable asset, its reach basis, who holds it, and a low / base / high rate
  Rate card        presentable view: impressions, CPM basis, tangible value, comparable, recommended rate
  Market position  KYSA and Pinnacles FC per-player normalisation and what it means for KCITY's rates
  Package builder  the club's five published tiers mapped to asset bundles, priced from the data
  Data gaps        what Michele / Crystal still have to supply (mirrors the 4 Nov emails)
  Comparables      KYSA, Pinnacles FC, PRYSA, and KCITY's own published tiers

Pricing method per asset (column "Method"):
  COMP   market comparable (KYSA 2026 rate card, Pinnacles FC, club's own tiers)
  CPM    annual impressions x a local out-of-home / digital CPM equivalent
  COST+  hard cost of the item plus a 25% to 50% margin (benches, tents, tiles)
  JUDG   judgement where no comparable or impression basis exists; flagged Low confidence

Yellow cells are inputs or estimates to confirm; blue cells are calculated.
"""

from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

OUT_DIR = Path(r"C:\Users\joshu\OneDrive\KCITY FC\03 - Sponsorship\2026-11 Partnerships Plan")
if "NEW - JIRAH MASTER" in str(OUT_DIR):
    raise RuntimeError("legacy path segment")

HDR_FILL = PatternFill("solid", fgColor="1F2937")
HDR_FONT = Font(bold=True, color="FFFFFF", name="Calibri", size=10)
BODY_FONT = Font(name="Calibri", size=10)
BOLD = Font(name="Calibri", size=10, bold=True)
H1 = Font(name="Calibri", size=14, bold=True)
INPUT_FILL = PatternFill("solid", fgColor="FFF4CE")
CALC_FILL = PatternFill("solid", fgColor="EEF3F8")
SOLD_FILL = PatternFill("solid", fgColor="E6F4EA")
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")


def header(ws, headers, row=1):
    for i, h in enumerate(headers, start=1):
        c = ws.cell(row=row, column=i, value=h)
        c.fill, c.font, c.border = HDR_FILL, HDR_FONT, BORDER
        c.alignment = Alignment(wrap_text=True, vertical="center")


def rows(ws, data, start=2):
    r = start
    for row in data:
        for i, v in enumerate(row, start=1):
            c = ws.cell(row=r, column=i, value=v)
            c.font, c.border, c.alignment = BODY_FONT, BORDER, WRAP
        r += 1
    return r


def widths(ws, ws_widths):
    for i, w in enumerate(ws_widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w


# ---------------------------------------------------------------------
# Reach
# ---------------------------------------------------------------------

REACH = [
    # key, metric, value, unit, confidence, source, who confirms
    ("contacts", "Unique member contacts on the club email list", 2952, "contacts", "High", "Sponsorship Potential.xlsx (Raw tab), Jan 2026 PowerUp export: 3,556 rows, 2,952 unique emails", "Michele: current list size"),
    ("households", "Households represented", "=C2/2", "households", "Medium", "Derived: most families register two parent emails", "Michele"),
    ("players", "Registered players 2026/27, all programs", 700, "players", "Medium", "Estimate: ~31 competitive team tabs in [2026] MASTER ROSTER plus 300 to 400 minis (Seven Messages one-pager)", "Michele: by program"),
    ("minis", "Minis U3 to U6 and futures U7 to U8", 350, "players", "Medium", "Seven Messages one-pager: 300 to 400 minis at the base", "Michele"),
    ("teams", "Competitive teams U9+", 31, "teams", "Medium", "Team tabs in [2026] MASTER ROSTER", "Michele"),
    ("jerseys", "Competitive jerseys in the 2027 Admiral order", 325, "jerseys", "Medium", "Tracker archive: 250 to 400; midpoint", "Crystal / Brad at Blue Mountain"),
    ("gk_now", "Goalkeepers in the programme today", 24, "keepers", "High", "SETGK x KCITY FC call, 22 Oct 2026", "Joshua"),
    ("gk_target", "Goalkeepers at full build (two per team)", 140, "keepers", "High", "Seven Messages one-pager", "Joshua"),
    ("touch", "Player-season touchpoints (training + games) per player", 100, "sessions/yr", "Medium", "Seven Messages one-pager: ~100 opportunities to train the position", "Ariel"),
    ("spect", "People who see a jersey at each touchpoint", 25, "people", "Medium", "Own team, opponents, families at games; fewer at training", "Assumption"),
    ("ig", "Instagram followers (@kelownacityfc)", 1728, "followers", "High", "instagram.com/kelownacityfc, read 4 Nov 2026 (853 following)", "Michele: monthly"),
    ("fb", "Facebook followers", None, "followers", "Verify", "Page exists; count not readable without login", "Michele"),
    ("yt", "YouTube subscribers", None, "subscribers", "Verify", "Channel referenced on kelownacityfc.com", "Michele"),
    ("pod", "Podcast listens per episode (Spotify)", None, "listens", "Verify", "Podcast linked on kelownacityfc.com", "Michele"),
    ("web", "Website visitors per month", None, "visits", "Verify", "Not on file", "Michele / web host"),
    ("nl_sends", "Newsletter sends per year", 12, "sends", "High", "Monthly recognition cadence in tracker Sheet15", "Michele"),
    ("nl_open", "Newsletter open rate", 0.35, "share", "Medium", "Club newsletter range 30% to 45%; verify in PowerUp", "Michele"),
    ("powerup", "Registration confirmation / receipt emails per year", 1200, "emails", "Low", "Rough: every registration and program add-on generates a PowerUp receipt", "Michele"),
    ("factory_visits", "Football Factory visits per year (players + parents)", 50000, "visits", "Medium", "~700 players x ~60 indoor visits + a parent on ~20% of visits", "Michele: schedule"),
    ("factory_sqft", "Football Factory size", 10000, "sq ft", "High", "Steven Craig outreach email, Jan 2026: 'newly renovated 10,000 sq ft indoor home'; 920 Leathead Road", ""),
    ("games", "Competitive games per year, all teams", "=C6*25", "games", "Medium", "~25 games per team per season (KYSA reports the same for select teams)", "Ariel"),
    ("watch_n", "Watch parties per year", 6, "events", "Medium", "Series launched June 2026 with Turner Volkswagen", "Michele: 2026 count"),
    ("watch_att", "Attendance per watch party", 80, "people", "Medium", "Estimate", "Michele"),
    ("cup_cc", "Candy Cane Cup attendance (players + families)", 300, "people", "Medium", "100 ribbons ordered in 2025 implies ~100 players; families x3", "Michele"),
    ("cup_kc", "KCITY Cup attendance (players + families)", 600, "people", "Low", "No record on file", "Michele"),
    ("camps", "Camp and clinic registrations per year (summer, holiday, Keepers Lab, Level Up)", 250, "registrations", "Low", "July 2026 GK Lab: 7 full-camp + 11 drop-ins; Level Up and Finishing School run in parallel", "Michele"),
    ("men", "Men's soccer night participants per session", 30, "people", "Low", "Company Needs tab lists a $2,500 sponsor ask; no attendance on file", "Michele"),
]
REACH_ROW = {k: i + 2 for i, (k, *_r) in enumerate(REACH)}


def R(key):
    return f"Reach!$C${REACH_ROW[key]}"


# ---------------------------------------------------------------------
# Asset inventory
# ---------------------------------------------------------------------
# (id, category, asset, description, inventory, held by (tracker), exclusivity,
#  reach basis text, annual impressions formula or None, method, low, base, high, confidence, notes)

ASSETS = [
    # --- Apparel ---
    ("A1", "Apparel", "Front-of-jersey title, all competitive kits (home + away)", "Logo on the chest of every U9+ competitive match jersey for the season", "1 per season", "Vantage West Realty ($12,500; renewal open)", "Exclusive, category-exclusive",
     "jerseys x touchpoints x spectators", f"={R('jerseys')}*{R('touch')}*{R('spect')}", "COMP + CPM", 12500, 15000, 20000, "High",
     "KYSA sells the equivalent at $39 to $83 per player (Comparables). 325 jerseys brackets $12,700 to $27,000. Club's Platinum+ is $15,000."),
    ("A2", "Apparel", "Back-of-jersey logo (upper back), all competitive kits", "Secondary logo position; visible in play and in every team photo", "1 per season", "Available", "Exclusive",
     "same impressions, lower prominence (x0.5)", f"={R('jerseys')}*{R('touch')}*{R('spect')}*0.5", "CPM", 5000, 7500, 10000, "Medium",
     "PRYSA prices back-jersey Gold at half of front-jersey Platinum."),
    ("A3a", "Apparel", "Left sleeve logo, all competitive match kits", "Small sleeve patch, left sleeve, home + away", "1 per season", "Available (club confirmed open to selling both sleeves, 4 Nov 2026)", "Exclusive",
     "same impressions, small format (x0.25)", f"={R('jerseys')}*{R('touch')}*{R('spect')}*0.25", "CPM", 2500, 3500, 5000, "Medium", "PRYSA prices sleeve at about a quarter of front-of-jersey."),
    ("A3b", "Apparel", "Right sleeve logo, all competitive match kits", "Small sleeve patch, right sleeve, home + away", "1 per season", "Available", "Exclusive",
     "same impressions, small format (x0.25)", f"={R('jerseys')}*{R('touch')}*{R('spect')}*0.25", "CPM", 2500, 3500, 5000, "Medium", "Sell the pair to one sponsor at a small discount, or split."),
    ("A4a", "Apparel", "Training kit, black: front", "Logo on the chest of the black training shirt, worn at roughly half of all sessions, Sept to July", "1 per season", "Available (resets with the Admiral kit, Sept 2027)", "Exclusive",
     "players x ~36 sessions x ~15 spectators", f"={R('jerseys')}*36*15", "COMP", 5000, 7000, 9000, "Medium",
     "KYSA: $12,000 for all select training kits (300 players, one kit). Two kits here, so each carries about half the sessions."),
    ("A4b", "Apparel", "Training kit, grey: front", "Logo on the chest of the grey training shirt, the other half of sessions", "1 per season", "Available", "Exclusive",
     "players x ~36 sessions x ~15 spectators", f"={R('jerseys')}*36*15", "COMP", 5000, 7000, 9000, "Medium", "Sell black and grey together for a single-brand training look, or split."),
    ("A4c", "Apparel", "Training kit, black: back", "Logo on the upper back of the black training shirt", "1 per season", "Available (resets with the Admiral kit, Sept 2027)", "Exclusive",
     "same impressions, lower prominence (x0.5)", f"={R('jerseys')}*36*15*0.5", "CPM", 2500, 3500, 5000, "Medium", ""),
    ("A4d", "Apparel", "Training kit, grey: back", "Logo on the upper back of the grey training shirt", "1 per season", "Available", "Exclusive",
     "same impressions, lower prominence (x0.5)", f"={R('jerseys')}*36*15*0.5", "CPM", 2500, 3500, 5000, "Medium", ""),
    ("A5a", "Apparel", "Goalkeeper game-day kit sponsor (GK home + away)", "Logo on every goalkeeper match jersey; the most photographed player on the pitch", "1 per season", "Available (Company Needs: keeper kits $2,500/yr, owner Joshua)", "Exclusive",
     "keepers x ~25 games x spectators", f"={R('gk_now')}*25*{R('spect')}", "COST+ / JUDG", 2500, 3500, 5000, "Medium",
     "Low volume today (24 keepers) but grows to 140. Price as a programme sponsorship. Natural fit for a glove brand; keep SET GK exclusivity to gloves."),
    ("A5b", "Apparel", "Goalkeeper training kit sponsor", "Logo on the keepers' dedicated training shirt, worn at every GK session", "1 per season", "Available", "Exclusive",
     "keepers x ~75 sessions x ~10 spectators", f"={R('gk_now')}*75*10", "JUDG", 1000, 1500, 2500, "Low", "Bundle with A5a for one goalkeeper-programme partner."),
    ("A6", "Apparel", "Minis and futures jerseys (U3 to U8)", "Logo on the smallest players' shirts; parents photograph these constantly", "1 per season", "Glenmore Dental (Futures, $3,000)", "Exclusive",
     "minis x ~40 sessions x ~20 spectators", f"={R('minis')}*40*20", "COMP", 3000, 5000, 7500, "Medium",
     "KYSA grassroots: $27,500 for 700 players ($39/player). 350 minis at that rate is $13,700; the club has sold it at $3,000. Under-priced."),
    ("A7", "Apparel", "Coaching kit sponsor (polo, quarter-zip, jacket)", "Sponsor space on the coach range; coaches are on the touchline at every session and game and in every team photo", "1 per season (chest); sleeve also available", "Available on the Admiral coach range from Sept 2027", "Exclusive per position",
     "coaches x ~120 sessions x ~25 spectators", "=60*120*25", "JUDG", 2000, 3000, 4500, "Low", "~60 coaches and volunteers. Pair with the Recognition Framework kit so volunteers get the gear."),
    ("A7b", "Apparel", "Coaching kit back position", "Logo on the upper back of the coach polo and jacket", "1 per season", "Discovery Glass today (on the current kit); resets with the Admiral kit, Sept 2027", "Exclusive",
     "coaches x ~120 sessions x ~25 spectators x0.5", "=60*120*25*0.5", "JUDG", 1500, 2000, 3000, "Low", "Offer Gary first right of renewal on the Admiral coach range as part of the 2027 Discovery Glass conversation."),
    ("A10", "Apparel", "Track suit (jacket + pants) sponsor", "Logo on the club track suit worn to and from games, at tournaments and on travel days", "1 per season", "Available", "Exclusive",
     "wearers x ~60 off-pitch wears x ~30 people", "=400*60*30", "JUDG", 2000, 3000, 4500, "Low", "Off-pitch visibility: hotels, tournaments, schools. Confirm how many families buy the track suit."),
    ("A11", "Apparel", "Hoodie sponsor", "Logo on the club hoodie, the most-worn item off the pitch", "1 per season", "Available", "Exclusive",
     "wearers x ~100 wears x ~20 people", "=400*100*20", "JUDG", 1500, 2500, 4000, "Low", "Confirm hoodie sales volume with Michele; price scales with units."),
    ("A12", "Apparel", "Backpack sponsor", "Logo on the club backpack (Admiral Voyageur range)", "1 per season", "Available", "Exclusive",
     "wearers x ~150 carries x ~15 people", "=300*150*15", "JUDG", 1000, 1500, 2500, "Low", "Worn to school daily by younger players; strong parent visibility."),
    ("A8", "Apparel", "Branded team tents", "Sponsor logo on a KCITY team tent used at every game and tournament", "15+ tents", "Available (club site: $1,299.99 per tent)", "Per tent",
     "tent at ~25 games x ~60 people", "=25*60", "COMP", 1300, 1500, 2500, "High", "KYSA sells the same at $2,500 for the life of the tent. Club price is below market."),
    ("A9", "Apparel", "Benches", "Sponsor plate on a team bench", "per bench", "Available (club site: $250)", "Per bench", "bench at games", None, "COST+", 250, 350, 500, "High", "Hard-cost item; keep as an entry-level product."),
    # --- Facility ---
    ("F1", "Facility", "Football Factory naming rights", "'The [Sponsor] Football Factory': exterior sign, all references in schedules, web, newsletter", "1", "Available", "Exclusive",
     "facility visits + every mention", f"={R('factory_visits')}", "COMP", 5000, 7500, 10000, "Medium",
     "KYSA: facility naming $5,000/yr, min 3 years, for a smaller venue. KCITY venue is larger and year-round; 150% of KYSA is the ceiling. Only sell with a 3-year term."),
    ("F2", "Facility", "Platinum wall signage (prime sightline)", "Large banner in the main sightline of the indoor turf", "4 positions", "Precision Greens (warm-up area, 5-yr in kind); Vantage West (Platinum); Discovery Glass (Platinum)", "Per position",
     "facility visits", f"={R('factory_visits')}", "COMP", 2000, 2500, 3500, "Medium", "KYSA: $1,500 facility banner, $1,000 field sign. Dwell time at the Factory justifies the premium."),
    ("F3", "Facility", "Gold wall banner (secondary sightline)", "Standard banner, secondary wall", "8 positions", "Sunbelt (2-yr), Fix Auto (2-yr), Joe & Sons (sidewalk, 1-yr), Kelowna Sand & Gravel (lapsed)", "Per position",
     "facility visits", f"={R('factory_visits')}", "COMP", 1000, 1500, 2000, "Medium", "Matches KYSA's $1,500 facility banner."),
    ("F4", "Facility", "Entry and sidewalk signage", "Sign at the entrance walkway", "2", "Joe & Sons (sidewalk)", "Per position", "every visit", f"={R('factory_visits')}", "COMP", 750, 1000, 1500, "Medium", ""),
    ("F5", "Facility", "Trophy case naming", "'The [Sponsor] Trophy Case' in the lobby, engraved plate", "1", "Proposed to Creative Trophies & Gifts (in kind)", "Exclusive",
     "lobby traffic", f"={R('factory_visits')}*0.5", "JUDG", 1000, 1500, 2500, "Low", "Best used as in-kind consideration for the case build and awards supply."),
    ("F6", "Facility", "Legacy Wall tile", "Engraved tile on the community partner wall", "unlimited", "3 sold at $555 (tracker Wall Tiles)", "Per tile", "lobby traffic", None, "COST+", 555, 555, 750, "High", "Keep at $555; it is a recognition product, not advertising."),
    ("F7", "Facility", "Lobby screen loop", "Sponsor slide on a lobby TV loop between sessions", "10 slots", "Not yet built", "Per slot", "lobby dwell", f"={R('factory_visits')}*0.5", "JUDG", 300, 500, 750, "Low", "Needs a screen; cheap to add and sells to small businesses."),
    ("F8", "Facility", "Pitch-side boards (indoor)", "Rink-board style panels at turf edge", "8 to 12 panels", "Not yet built", "Per panel", "facility visits", f"={R('factory_visits')}", "COMP", 800, 1200, 1800, "Low", "Price like a rink board; verify against a Kelowna arena rate card."),
    # --- Digital ---
    ("D1", "Digital", "Newsletter logo placement (monthly)", "Logo + link in every monthly newsletter", "12 per year", "All Platinum/Gold sponsors (tracker Sheet15)", "Shared, 6 to 8 logos",
     "sends x contacts x open rate", f"={R('nl_sends')}*{R('contacts')}*{R('nl_open')}", "CPM", 1200, 1800, 2400, "Medium", "$100 to $200 per send equivalent."),
    ("D2", "Digital", "Dedicated sponsor newsletter story", "A feature story about the sponsor, once a year", "6 per year", "Vantage West (May 2026)", "Per story",
     "one send x contacts x open rate", f"={R('contacts')}*{R('nl_open')}", "CPM", 300, 500, 750, "Medium", ""),
    ("D3", "Digital", "Instagram thank-you post (quarterly)", "Dedicated post + story, tagged", "per sponsor, 4 per year", "Part of Platinum / Gold packages", "Shared",
     "followers x 4 posts x ~30% reach", f"={R('ig')}*4*0.3", "CPM", 400, 600, 900, "Medium", "Re-rate when follower count grows past 3,000."),
    ("D4", "Digital", "Website logo + link (sponsors page)", "Logo on the partners page and footer", "unlimited", "All sponsors", "Shared", "web visitors", f"={R('web')}", "JUDG", 250, 400, 600, "Low", "Verify web traffic."),
    ("D5", "Digital", "Website feature article (2 per year)", "Long-form feature with backlink", "per sponsor", "Platinum packages", "Per article", "web visitors + newsletter link", None, "JUDG", 250, 400, 600, "Low", ""),
    ("D6", "Digital", "PowerUp receipt and confirmation email footer", "Sponsor line in every registration receipt and confirmation", "1 per season", "Not yet sold", "Exclusive",
     "receipt emails per year", f"={R('powerup')}", "JUDG", 500, 1000, 1500, "Low", "Every family reads a receipt. Check PowerUp allows a footer."),
    ("D7", "Digital", "Member perks page listing", "Listing with member discount on the perks page, promoted quarterly", "unlimited", "Ethan Danish Golf (in progress), Creative Trophies (proposed)", "Shared",
     "contacts x quarterly mention", f"={R('contacts')}*4*{R('nl_open')}", "JUDG", 0, 300, 500, "Low", "Usually given in exchange for a member discount rather than cash."),
    ("D8", "Digital", "Podcast and YouTube mention", "Presenting mention on the club podcast and video content", "per episode", "Not yet sold", "Per episode", "listens", f"={R('pod')}", "JUDG", 100, 250, 500, "Low", "Verify audience first."),
    # --- Events and programmes ---
    ("E1", "Events", "Candy Cane Cup presenting sponsor", "Naming, signage, awards presentation, social coverage", "1 per year", "Company Needs: sponsor wanted", "Exclusive",
     "attendance", f"={R('cup_cc')}", "COMP", 1500, 2500, 3500, "Medium", "KYSA: $2,500 per indoor camp/clinic."),
    ("E2", "Events", "KCITY Cup presenting sponsor", "Naming, signage, awards presentation, social coverage", "1 per year", "Company Needs: sponsor wanted", "Exclusive",
     "attendance", f"={R('cup_kc')}", "COMP", 2500, 4000, 6000, "Medium", "Larger event; confirm attendance."),
    ("E3", "Events", "Watch-party series presenting sponsor", "Naming of the series, signage at the Factory, social coverage", "1 per year", "Turner Volkswagen (since June 2026)", "Exclusive",
     "events x attendance", f"={R('watch_n')}*{R('watch_att')}", "COMP", 1500, 2400, 3500, "Medium", "$400 per event equivalent."),
    ("E4", "Events", "Camp or clinic presenting sponsor", "Logo on camp shirts, signage, social", "per camp", "Available", "Per camp",
     "registrations per camp x families", f"={R('camps')}/6*3", "COMP", 1500, 2000, 2500, "Medium", "KYSA: $1,500 summer, $2,500 indoor."),
    ("E5", "Programmes", "Goalkeeper programme naming ('Keepers Lab presented by')", "Naming across GK training, camps, kit and reports", "1 per season", "Available (SET GK is the obvious candidate; keep exclusivity to gloves)", "Exclusive",
     "keepers x sessions x families", f"={R('gk_now')}*100*3", "JUDG", 2500, 4000, 6000, "Low", "Grows with the programme; price a 3-year step-up."),
    ("E6", "Programmes", "Minis programme lead sponsor (U3 to U6)", "Naming of the minis programme, logo on minis shirts and parent comms", "1 per season", "Company Needs: '???'", "Exclusive",
     "minis x families", f"={R('minis')}*3", "COMP", 3000, 5000, 7500, "Medium", "Overlaps A6; sell together."),
    ("E7", "Programmes", "Men's soccer night sponsor", "Naming, signage, social", "1 per season", "Company Needs: $2,500/yr", "Exclusive",
     "participants x ~40 nights", f"={R('men')}*40", "COMP", 1500, 2500, 3500, "Low", ""),
    ("E8", "Programmes", "Team bus sponsor", "Logo on the team bus for away travel", "1", "Discovery Glass ($5,000 in 2026 allocation)", "Exclusive",
     "road impressions, tournaments", None, "COMP", 4000, 5000, 7500, "Medium", "Already funded for 2026; renew with Gary."),
    ("E9", "Programmes", "Coach education fund", "Named fund for C-licence and children's licence courses", "1", "Pitched to Discovery Glass ($10,000 to $15,000)", "Exclusive",
     "goodwill; story-driven", None, "JUDG", 5000, 10000, 15000, "Medium", "Sell on impact, not impressions."),
    # --- Hospitality / recognition ---
    ("H1", "Recognition", "Yeti, plaque, team photo, facility tour", "Hard-cost recognition items bundled into Gold and up", "per sponsor", "Included in packages", "n/a", "", None, "COST+", 150, 250, 400, "High", "Cost line, not revenue."),
    ("H2", "Recognition", "Awards-night presenting role", "Sponsor presents awards at season end", "2 per year", "Available", "Per event", "attendance", f"={R('cup_kc')}", "JUDG", 500, 1000, 1500, "Low", ""),
]


# Value basis per asset: CPM equivalent for impression-based assets, a market comparable where one
# exists, and a hard cost for COST+ items. Tangible value = impressions x CPM / 1000 when impressions
# exist, else the hard cost, else the comparable. The Rate card shows all three next to the rate.
VALUE = {
    "A1":  (8.0, "=25000/300*" + R("jerseys"), None, "KYSA select kit: $25,000 / 300 players (2 kits) x KCITY jerseys"),
    "A2":  (8.0, "=25000/300*" + R("jerseys") + "*0.5", None, "Half of front-of-jersey comparable"),
    "A3a": (8.0, "=25000/300*" + R("jerseys") + "*0.25", None, "Quarter of front-of-jersey comparable (PRYSA ratio)"),
    "A3b": (8.0, "=25000/300*" + R("jerseys") + "*0.25", None, "Quarter of front-of-jersey comparable"),
    "A4a": (6.0, "=12000/300*" + R("jerseys") + "/2", None, "KYSA training kit: $12,000 / 300 players, split across two kits"),
    "A4b": (6.0, "=12000/300*" + R("jerseys") + "/2", None, "Same as A4a"),
    "A4c": (6.0, "=12000/300*" + R("jerseys") + "/4", None, "Half of the training-kit front comparable"),
    "A4d": (6.0, "=12000/300*" + R("jerseys") + "/4", None, "Same as A4c"),
    "A5a": (8.0, "=25000/300*" + R("gk_now"), None, "KYSA select per-player rate x keepers today"),
    "A5b": (6.0, "=12000/300*" + R("gk_now"), None, "KYSA training per-player rate x keepers"),
    "A6":  (6.0, "=27500/700*" + R("minis"), None, "KYSA grassroots kit: $27,500 / 700 players x KCITY minis"),
    "A7":  (6.0, "=25000/300*60", None, "KYSA select per-player rate x ~60 coaches"),
    "A7b": (6.0, "=25000/300*60*0.5", None, "Half of coaching-kit front"),
    "A10": (5.0, None, None, "No published comparable; judgement"),
    "A11": (5.0, None, None, "No published comparable; judgement"),
    "A12": (5.0, None, None, "No published comparable; judgement"),
    "A8":  (None, 2500, 1000, "KYSA logo tent $2,500; hard cost ~$1,000 (verify)"),
    "A9":  (None, None, 250, "Hard cost of the bench plate"),
    "F1":  (None, 5000, None, "KYSA facility naming $5,000/yr (smaller venue); KCITY venue is larger and year-round"),
    "F2":  (8.0, 1500, None, "KYSA facility banner $1,500"),
    "F3":  (8.0, 1500, None, "KYSA facility banner $1,500"),
    "F4":  (8.0, 1000, None, "KYSA field sign $1,000"),
    "F5":  (8.0, None, None, "No comparable; judgement"),
    "F6":  (None, None, 150, "Engraved tile hard cost (verify)"),
    "F7":  (8.0, None, None, "No comparable"),
    "F8":  (8.0, 1000, None, "KYSA field sign $1,000 (rink boards typically higher)"),
    "D1":  (25.0, 1500, None, "Community newsletter placement $100 to $200 per send x 12"),
    "D2":  (25.0, 400, None, "One dedicated send"),
    "D3":  (20.0, 500, None, "Micro-account sponsored posts ~$125 x 4"),
    "D4":  (10.0, 300, None, "Logo + link on a small-club site"),
    "D5":  (10.0, 300, None, "Feature article"),
    "D6":  (25.0, 500, None, "No published comparable; email footer sponsorship"),
    "D7":  (10.0, 200, None, "Perks listing"),
    "D8":  (20.0, 200, None, "Per-episode mention"),
    "E1":  (40.0, 2500, None, "KYSA indoor camp/clinic $2,500"),
    "E2":  (40.0, 3000, None, "KYSA indoor camp $2,500, larger event"),
    "E3":  (40.0, 2400, None, "$400 per event x 6"),
    "E4":  (40.0, 2000, None, "KYSA $1,500 summer / $2,500 indoor"),
    "E5":  (10.0, None, None, "No comparable; programme naming"),
    "E6":  (10.0, "=27500/700*" + R("minis"), None, "KYSA grassroots per-player rate x minis"),
    "E7":  (20.0, 2000, None, "Small event series"),
    "E8":  (None, 5000, None, "Current Discovery Glass allocation"),
    "E9":  (None, 10000, None, "Pitched to Discovery Glass"),
    "H1":  (None, None, 250, "Hard cost"),
    "H2":  (20.0, 750, None, "Judgement"),
}


def build():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    wb = Workbook()

    # ---- Read me ----
    rm = wb.active
    rm.title = "Read me"
    rm["A1"] = "KCITY FC sponsorship asset inventory and marketing reach"
    rm["A1"].font = H1
    lines = [
        "Prepared November 4, 2026. Purpose: list every asset the club can offer a sponsor, attach the audience number behind it, and derive a defensible price for each so that package prices rest on data.",
        "Colour code: yellow = input or estimate to confirm; blue = calculated; green = currently sold or held by a sponsor.",
        "Confidence tags: High = documented in a club source or read directly today; Medium = derived from a club source with an assumption; Low = judgement, needs a number from Michele or Crystal; Verify = no number yet.",
        "Methods: COMP = market comparable (KYSA 2026 rate card, Pinnacles FC, club's own tiers); CPM = annual impressions x a local out-of-home or digital CPM equivalent; COST+ = hard cost plus margin; JUDG = judgement.",
        "How to use: 1) fill the Data gaps tab as numbers arrive; 2) the Reach tab feeds the Asset inventory impressions; 3) adjust low / base / high rates where the comparables disagree; 4) use Package builder to check each published tier against the value it bundles.",
        "What this is not: a promise of audience to a sponsor. Quote the High and Medium numbers; say plainly which are estimates.",
        "Kit reset: the club switches every kit to Admiral for September 2027. Every apparel position (A1 to A12) is re-sold for the new kit; current placements carry no right to the new kit. Work back from Admiral's artwork deadline (confirm with Brad at Blue Mountain; assume spring 2027) so apparel sponsorships are signed before art is locked.",
    ]
    for i, t in enumerate(lines, start=3):
        rm.cell(row=i, column=1, value=t).font = BODY_FONT
        rm.cell(row=i, column=1).alignment = WRAP
    widths(rm, [140])

    # ---- Reach ----
    rs = wb.create_sheet("Reach")
    header(rs, ["Key", "Metric", "Value", "Unit", "Confidence", "Source", "Who confirms"])
    end = rows(rs, REACH)
    for r in range(2, end):
        c = rs.cell(row=r, column=3)
        c.fill = CALC_FILL if isinstance(c.value, str) and str(c.value).startswith("=") else INPUT_FILL
        if rs.cell(row=r, column=4).value == "share":
            c.number_format = "0%"
        else:
            c.number_format = "#,##0"
    widths(rs, [14, 58, 12, 14, 12, 90, 26])
    rs.freeze_panes = "A2"

    # ---- Asset inventory ----
    ai = wb.create_sheet("Asset inventory")
    hdrs = ["ID", "Category", "Asset", "Description", "Inventory", "Held by (tracker, 4 Nov 2026)", "Exclusivity", "Reach basis",
            "Annual impressions / units", "Method", "Rate low ($)", "Rate base ($)", "Rate high ($)", "CPM basis ($/1,000)", "Confidence", "Notes",
            "Tangible value ($)", "Tangible basis", "Market comparable ($)", "Comparable note", "Rate vs tangible", "Rate vs comparable"]
    header(ai, hdrs)
    r = 2
    for a in ASSETS:
        (aid, cat, name, desc, inv, held, excl, basis, imp, method, lo, base, hi, conf, note) = a
        cpm, comp, cost, cnote = VALUE.get(aid, (None, None, None, ""))
        vals = [aid, cat, name, desc, inv, held, excl, basis, imp, method, lo, base, hi, cpm, conf, note, None, None, comp, cnote, None, None]
        for i, v in enumerate(vals, start=1):
            c = ai.cell(row=r, column=i, value=v)
            c.font, c.border, c.alignment = BODY_FONT, BORDER, WRAP
        if imp is not None and cpm is not None:
            ai.cell(row=r, column=17, value=f"=I{r}*N{r}/1000")
            ai.cell(row=r, column=18, value="impressions x CPM")
        elif cost is not None:
            ai.cell(row=r, column=17, value=cost)
            ai.cell(row=r, column=18, value="hard cost")
        elif comp is not None:
            ai.cell(row=r, column=17, value=f"=S{r}")
            ai.cell(row=r, column=18, value="comparable")
        else:
            ai.cell(row=r, column=18, value="judgement")
        ai.cell(row=r, column=21, value=f'=IF(AND(ISNUMBER(Q{r}),Q{r}>0),L{r}/Q{r},"")')
        ai.cell(row=r, column=22, value=f'=IF(AND(ISNUMBER(S{r}),S{r}>0),L{r}/S{r},"")')
        for col in (14, 17, 18, 19, 20, 21, 22):
            ai.cell(row=r, column=col).font = BODY_FONT
            ai.cell(row=r, column=col).border = BORDER
            ai.cell(row=r, column=col).alignment = WRAP
        ai.cell(row=r, column=14).fill = INPUT_FILL
        ai.cell(row=r, column=14).number_format = "0.00"
        for col in (17, 19):
            ai.cell(row=r, column=col).fill = CALC_FILL
            ai.cell(row=r, column=col).number_format = "$#,##0"
        for col in (21, 22):
            ai.cell(row=r, column=col).fill = CALC_FILL
            ai.cell(row=r, column=col).number_format = "0%"
        ai.cell(row=r, column=9).number_format = "#,##0"
        for col in (11, 12, 13):
            ai.cell(row=r, column=col).number_format = "$#,##0"
            ai.cell(row=r, column=col).fill = INPUT_FILL
        if held and held != "Available" and not held.startswith("Not yet") and not held.startswith("Company Needs"):
            ai.cell(row=r, column=6).fill = SOLD_FILL
        r += 1
    last = r - 1
    ai.cell(row=r + 1, column=3, value="Total base value of every asset if sold once").font = BOLD
    ai.cell(row=r + 1, column=12, value=f"=SUM(L2:L{last})").font = BOLD
    ai.cell(row=r + 1, column=12).number_format = "$#,##0"
    ai.cell(row=r + 2, column=3, value="Base value of assets currently held by a sponsor (green)").font = BOLD
    ai.cell(row=r + 2, column=12, value=f'=SUMPRODUCT((LEFT(F2:F{last},9)<>"Available")*(LEFT(F2:F{last},7)<>"Not yet")*(LEFT(F2:F{last},13)<>"Company Needs")*(F2:F{last}<>"")*L2:L{last})').font = BOLD
    ai.cell(row=r + 2, column=12).number_format = "$#,##0"
    widths(ai, [6, 12, 40, 50, 14, 40, 18, 34, 16, 12, 11, 11, 11, 12, 11, 60, 14, 16, 14, 44, 12, 12])
    ai.freeze_panes = "D2"
    ai.auto_filter.ref = f"A1:V{last}"


    # ---- Rate card (presentable) ----
    rc = wb.create_sheet("Rate card")
    rc["A1"] = "KCITY FC sponsorship inventory: what each asset reaches, what it is worth, and what we ask"
    rc["A1"].font = H1
    rc["A2"] = "Every figure links to the Asset inventory and Reach tabs. Impressions are annual. Tangible value = impressions x a local CPM equivalent (or hard cost). Market comparable = the nearest published price (KYSA, Pinnacles FC), normalised to KCITY's size. Rate = what we ask."
    rc["A2"].font = BODY_FONT
    rc["A2"].alignment = WRAP
    rc.merge_cells("A2:J2")
    rc.row_dimensions[2].height = 32
    header(rc, ["ID", "Category", "Asset", "Status", "Impressions / units per year", "CPM basis ($/1,000)", "Tangible value ($)", "Market comparable ($)", "Recommended rate ($)", "Rate vs comparable"], row=4)
    rr = 5
    for i in range(2, last + 1):
        rc.cell(row=rr, column=1, value=f"='Asset inventory'!A{i}")
        rc.cell(row=rr, column=2, value=f"='Asset inventory'!B{i}")
        rc.cell(row=rr, column=3, value=f"='Asset inventory'!C{i}")
        rc.cell(row=rr, column=4, value=(f'=IF(OR(LEFT(\'Asset inventory\'!F{i},9)="Available",LEFT(\'Asset inventory\'!F{i},7)="Not yet",'
                                          f'LEFT(\'Asset inventory\'!F{i},13)="Company Needs",\'Asset inventory\'!F{i}=""),"Available","Held: "&\'Asset inventory\'!F{i})'))
        rc.cell(row=rr, column=5, value=f"='Asset inventory'!I{i}")
        rc.cell(row=rr, column=6, value=f'=IF(\'Asset inventory\'!N{i}="","",\'Asset inventory\'!N{i})')
        rc.cell(row=rr, column=7, value=f"='Asset inventory'!Q{i}")
        rc.cell(row=rr, column=8, value=f'=IF(\'Asset inventory\'!S{i}="","",\'Asset inventory\'!S{i})')
        rc.cell(row=rr, column=9, value=f"='Asset inventory'!L{i}")
        rc.cell(row=rr, column=10, value=f"='Asset inventory'!V{i}")
        for c in range(1, 11):
            cell = rc.cell(row=rr, column=c)
            cell.font, cell.border, cell.alignment = BODY_FONT, BORDER, WRAP
        rc.cell(row=rr, column=5).number_format = "#,##0"
        rc.cell(row=rr, column=6).number_format = "0.00"
        for c in (7, 8, 9):
            rc.cell(row=rr, column=c).number_format = "$#,##0"
        rc.cell(row=rr, column=10).number_format = "0%"
        rc.cell(row=rr, column=9).font = BOLD
        rr += 1
    rc.cell(row=rr + 1, column=3, value="Total recommended rate, every asset sold once").font = BOLD
    rc.cell(row=rr + 1, column=9, value=f"=SUM(I5:I{rr - 1})").font = BOLD
    rc.cell(row=rr + 1, column=9).number_format = "$#,##0"
    rc.cell(row=rr + 2, column=3, value="Total tangible value").font = BOLD
    rc.cell(row=rr + 2, column=7, value=f"=SUM(G5:G{rr - 1})").font = BOLD
    rc.cell(row=rr + 2, column=7).number_format = "$#,##0"
    widths(rc, [6, 12, 46, 36, 16, 12, 14, 14, 14, 12])
    rc.freeze_panes = "A5"

    # ---- Market position ----
    mp = wb.create_sheet("Market position")
    mp["A1"] = "How KYSA's and Pinnacles FC's published prices shape KCITY's rates"
    mp["A1"].font = H1
    header(mp, ["Club", "Asset", "Published price", "Players covered", "Kits", "Price per player per year", "Price per player per kit", "Source"], row=3)
    comps = [
        ("KYSA (cross-town, 1,030 players, 67 teams)", "Select game kits, front of jersey", 25000, 300, 2, "KYSA 2026 PDF"),
        ("KYSA", "Grassroots kit, front of jersey", 27500, 700, 1, "KYSA 2026 PDF"),
        ("KYSA", "Select training kit", 12000, 300, 1, "KYSA 2026 PDF"),
        ("KYSA", "Full select team (home + away)", 4200, 20, 2, "KYSA 2026 PDF"),
        ("Pinnacles FC (South Okanagan)", "Platinum: front of jersey, all competitive teams", 15000, None, 2, "pinnaclesfc.ca ('from $15,000'; team count not published)"),
        ("Prince Rupert YSA", "Platinum: front of jersey", 4000, None, 1, "pryouthsoccer.ca ($3,000 to $5,000; size not published)"),
        ("KCITY FC, recommended", "Title: front of jersey, all competitive kits (A1)", "='Asset inventory'!L2", "=" + R("jerseys"), 2, "This workbook"),
        ("KCITY FC, recommended", "Training kit front, one of two kits (A4a)", "=SUMIF('Asset inventory'!$A:$A,\"A4a\",'Asset inventory'!$L:$L)", "=" + R("jerseys"), 1, "This workbook"),
        ("KCITY FC, recommended", "Minis and futures jerseys (A6)", "=SUMIF('Asset inventory'!$A:$A,\"A6\",'Asset inventory'!$L:$L)", "=" + R("minis"), 1, "This workbook"),
        ("KCITY FC, as sold today", "Futures jerseys, Glenmore Dental", 3000, "=" + R("minis"), 1, "Tracker"),
        ("KCITY FC, as sold today", "Title jersey, Vantage West", 12500, "=" + R("jerseys"), 2, "Tracker"),
    ]
    rr = 4
    for club, asset, price, players, kits, src in comps:
        vals = [club, asset, price, players, kits, None, None, src]
        for i, v in enumerate(vals, start=1):
            c = mp.cell(row=rr, column=i, value=v)
            c.font, c.border, c.alignment = BODY_FONT, BORDER, WRAP
        mp.cell(row=rr, column=6, value=f'=IF(AND(ISNUMBER(C{rr}),ISNUMBER(D{rr}),D{rr}>0),C{rr}/D{rr},"")')
        mp.cell(row=rr, column=7, value=f'=IF(AND(ISNUMBER(F{rr}),ISNUMBER(E{rr}),E{rr}>0),F{rr}/E{rr},"")')
        mp.cell(row=rr, column=3).number_format = "$#,##0"
        mp.cell(row=rr, column=4).number_format = "#,##0"
        for c in (6, 7):
            mp.cell(row=rr, column=c).number_format = "$#,##0.00"
            mp.cell(row=rr, column=c).fill = CALC_FILL
        rr += 1
    guidance = [
        "What the published prices do to KCITY's numbers",
        "1. They are the sponsor's anchor. AJ, Gary or a dealership marketing manager can find the KYSA PDF in one search, and Pinnacles publishes 'from $15,000' on its site. KCITY's rate has to make sense next to those, not in isolation. Price relative to the market, then explain the difference.",
        "2. Normalise per player, then per kit. KYSA charges $83 per select player for two kits ($42 per kit) and $39 per grassroots player for one kit. KCITY's recommended title rate works out to about $46 per player for two kits ($23 per kit). That is below the cross-town rate, which is a selling point in the room ('you pay less per player than you would across town') and headroom for future years.",
        "3. Parity by default, premium only where the asset is better. KCITY is smaller (~700 players against 1,030), so per-player parity is the honest target for apparel. Charge above KYSA only where KCITY delivers more: the private 10,000 sq ft indoor venue (dwell time, year-round signage), the goalkeeper programme, and the photography and social content a volunteer association does not produce.",
        "4. They expose where KCITY has under-sold. The Futures jerseys went for $3,000; at KYSA's grassroots rate the same asset is worth about $13,650. The title jersey at $12,500 is roughly half of KYSA's select-kit price for a comparable player count. Both go up at renewal, with the comparison in hand.",
        "5. Pinnacles FC sets the headline, KYSA sets the per-player rate. Pinnacles prices front-of-jersey across all competitive teams 'from $15,000' without publishing team counts, so it anchors the number a sponsor expects to hear; KYSA's PDF is the one that lets you show the per-player maths. Use both: '$15,000 is what the South Okanagan club starts at, and per player it is still below the cross-town rate.'",
        "6. 'From' pricing matters. Pinnacles' 'from $15,000' means $15,000 is their floor for the title position, not their ask. KCITY opening at $15,000 is therefore opening at a competitor's floor; that is the argument for the Platinum+ figure being conservative rather than ambitious.",
        "7. Rule of thumb for every apparel asset: never price below 80% of the KYSA per-player rate for a like asset without a reason, and never above 120% without an asset that is demonstrably better. The 'Rate vs comparable' column on the Rate card flags anything outside that band.",
        "8. The reset is the opportunity. Because every apparel position re-sells for the Admiral kit in September 2027, the 2027 rate card can move to market in one step rather than through piecemeal renewals. Lead with the title and the training kits; they are the assets where the gap to market is largest.",
    ]
    rr += 1
    for i, t in enumerate(guidance):
        c = mp.cell(row=rr + i, column=1, value=t)
        c.font = BOLD if i == 0 else BODY_FONT
        c.alignment = WRAP
        mp.merge_cells(start_row=rr + i, start_column=1, end_row=rr + i, end_column=8)
        mp.row_dimensions[rr + i].height = 18 if i == 0 else 46
    widths(mp, [36, 44, 16, 14, 8, 16, 16, 40])

    # ---- Package builder ----
    pb = wb.create_sheet("Package builder")
    pb["A1"] = "Published tiers (kelownacityclub.com, 4 Nov 2026) mapped to asset bundles, priced from the Asset inventory base rates"
    pb["A1"].font = BOLD
    header(pb, ["Tier", "Published price", "Assets bundled (IDs)", "Sum of base rates", "Price vs value", "Read"], row=3)
    base_by_id = {a[0]: a[11] for a in ASSETS}

    def sumf(ids):
        return "=" + "+".join(f"SUMIF('Asset inventory'!$A:$A,\"{i}\",'Asset inventory'!$L:$L)" for i in ids)

    tiers = [
        ("Bronze", 555, ["F6"], "Legacy Wall tile only. Priced at cost; fine as an entry product."),
        ("Silver", 2997, ["F3", "D1", "D4", "H1"], "One Gold-position banner, newsletter logo, web logo, recognition items."),
        ("Gold", 4997, ["F3", "D1", "D3", "D4", "D5", "H1"], "Banner, newsletter, quarterly Instagram, web logo, one feature article, recognition."),
        ("Platinum", 10000, ["F2", "D1", "D2", "D3", "D4", "D5", "E4", "H1"], "Prime signage, newsletter logo + story, Instagram, web, one camp presenting, recognition. No jersey."),
        ("Platinum+ (title jersey)", 15000, ["A1", "F2", "D1", "D2", "D3", "D4", "D5", "H1"], "Front of jersey plus the Platinum digital and signage set. This is the Vantage West position."),
    ]
    rr = 4
    for name, price, ids, read in tiers:
        pb.cell(row=rr, column=1, value=name).font = BOLD
        pb.cell(row=rr, column=2, value=price).number_format = "$#,##0"
        pb.cell(row=rr, column=3, value=", ".join(ids))
        pb.cell(row=rr, column=4, value=sumf(ids)).number_format = "$#,##0"
        pb.cell(row=rr, column=4).fill = CALC_FILL
        pb.cell(row=rr, column=5, value=f"=B{rr}/D{rr}").number_format = "0%"
        pb.cell(row=rr, column=5).fill = CALC_FILL
        pb.cell(row=rr, column=6, value=read)
        for c in range(1, 7):
            pb.cell(row=rr, column=c).border = BORDER
            pb.cell(row=rr, column=c).alignment = WRAP
            if c not in (1,):
                pb.cell(row=rr, column=c).font = BODY_FONT
        rr += 1
    pb.cell(row=rr + 1, column=1, value="Read: 'Price vs value' under 100% means the tier is priced below the data; over 100% means the bundle needs more in it or the price needs to come down. Jersey positions (A1, A4a to A4d, A6) are the under-priced assets today; the two sleeves, training-kit backs, track suit, hoodie and backpack are all unsold inventory.").font = BODY_FONT
    pb.cell(row=rr + 1, column=1).alignment = WRAP
    pb.merge_cells(start_row=rr + 1, start_column=1, end_row=rr + 1, end_column=6)
    widths(pb, [26, 16, 34, 18, 14, 80])

    # ---- Data gaps ----
    dg = wb.create_sheet("Data gaps")
    header(dg, ["#", "Number needed", "Why it matters", "Who", "Asked (date)", "Received"])
    gaps = [
        (1, "Registered players 2026/27 by program, and team count", "Drives every apparel and programme impression figure", "Michele", "2026-11-04", ""),
        (2, "Newsletter list size, sends per month, open rate (PowerUp)", "Prices D1 and D2", "Michele", "2026-11-04", ""),
        (3, "Facebook, YouTube, podcast and website audience", "Prices D3, D4, D8", "Michele", "2026-11-04", ""),
        (4, "Football Factory weekly schedule and visits", "Prices F1 to F8", "Michele", "2026-11-04", ""),
        (5, "2027 event calendar with 2026 attendance (Candy Cane Cup, KCITY Cup, watch parties, camps)", "Prices E1 to E4", "Michele", "2026-11-04", ""),
        (6, "2027 Admiral order: competitive jersey count by program", "Prices A1 to A6", "Michele / Crystal", "2026-11-04", ""),
        (7, "Winter League Segment 1 age groups and team count", "Fall awards order by Nov 17", "Michele", "2026-11-04", ""),
        (8, "Turner Volkswagen contact; Evan Stait email", "Lead and renewal", "Michele", "2026-11-04", ""),
        (9, "Vantage West 2026 payment status", "AJ meeting", "Crystal", "2026-11-04", ""),
        (10, "Discovery Glass 2027 ask and what Gary's in-kind covers (training-kit back?)", "A4c and E8, E9", "Crystal", "2026-11-04", ""),
        (13, "Units sold per season: track suits, hoodies, backpacks; number of coaches kitted", "Prices A7, A10, A11, A12", "Michele", "", ""),
        (14, "Admiral artwork and order deadline for the Sept 2027 kit", "Sets the close date for every apparel sponsorship", "Crystal / Brad at Blue Mountain", "", ""),
        (11, "Brand-colour mock-ups and locked colourway; jersey mock-ups from Blue Mountain", "AJ meeting", "Crystal / Brad", "2026-11-04", ""),
        (12, "Whether PowerUp allows a sponsor footer on receipts", "D6", "Michele", "", ""),
    ]
    rows(dg, gaps)
    widths(dg, [5, 70, 44, 18, 14, 14])

    # ---- Comparables ----
    cp = wb.create_sheet("Comparables")
    header(cp, ["Club", "Package", "Price", "What it buys", "Players / teams", "Per-player rate", "Source (read 4 Nov 2026)"])
    comps = [
        ("Kelowna Youth Soccer Association (cross-town; 1,030 players, 67 teams)", "Select Program game kits", "$25,000 / yr (or $1,900 per team)", "Premier logo on home + away jerseys, ~25 to 30 games per team, website recognition", "300 players, 17 select teams", "=25000/300", "KYSA Sponsorship Opportunities 2026 PDF"),
        ("Kelowna Youth Soccer Association", "Grassroots Program kit", "$27,500 / yr", "Premier logo on all grassroots jerseys, homepage main sponsor", "700 players, 50 teams", "=27500/700", "same"),
        ("Kelowna Youth Soccer Association", "Select training kit", "$12,000 / yr (or $2,000 per sponsor, up to 6)", "Logo on training jersey, ~1,080 sessions", "300 players, 15 teams", "=12000/300", "same"),
        ("Kelowna Youth Soccer Association", "Full select team", "$4,200 per team / yr", "Home + away kits for one team of ~20", "20 players", "=4200/20", "same"),
        ("Kelowna Youth Soccer Association", "Facility naming", "$5,000 / yr, min 3 years", "Indoor facility named for the sponsor, tour, photo", "n/a", "", "same"),
        ("Kelowna Youth Soccer Association", "Training & gym sponsor", "$4,000 (2 years)", "Signage inside the facility", "n/a", "", "same"),
        ("Kelowna Youth Soccer Association", "Facility banner / field sign / tent", "$1,500 / $1,000 per yr / $2,500 per tent", "Single sign, banner, or logo tent", "n/a", "", "same"),
        ("Kelowna Youth Soccer Association", "Camps and clinics", "$1,500 summer; $2,500 indoor", "Logo on camp jerseys", "per camp", "", "same"),
        ("Pinnacles FC (South Okanagan)", "Platinum", "from $15,000 / yr", "Front-of-jersey on all competitive teams, year-round signage, priority digital, event recognition", "not published", "", "pinnaclesfc.ca"),
        ("Prince Rupert Youth Soccer Association", "Platinum / Gold / Silver", "$3,000 to $5,000 / $1,500 to $2,500 / $700 to $1,000 per yr, 3 years", "Front jersey / back jersey / sleeve", "small club", "", "pryouthsoccer.ca"),
        ("Kelowna City FC (own published tiers)", "Bronze / Silver / Gold / Platinum / Platinum+", "$555 / $2,997 / $4,997 / $10,000 / $15,000", "Benefits not itemised on the page; tents $1,299.99; benches $250", f"~325 competitive jerseys", f"=15000/{R('jerseys')}", "kelownacityclub.com/sponsorship-packages"),
    ]
    end = rows(cp, comps)
    for r in range(2, end):
        cp.cell(row=r, column=6).number_format = "$#,##0"
    widths(cp, [46, 30, 34, 60, 26, 14, 40])

    p = OUT_DIR / "KCITY FC - Sponsorship Asset Inventory and Reach.xlsx"
    try:
        wb.save(str(p))
    except PermissionError:
        # The workbook is open in Excel; save a side copy rather than fail.
        from datetime import datetime
        p = OUT_DIR / f"KCITY FC - Sponsorship Asset Inventory and Reach (rebuilt {datetime.now():%H%M}).xlsx"
        wb.save(str(p))
        print("ORIGINAL LOCKED; side copy written")
    print("wrote", p)


if __name__ == "__main__":
    build()
