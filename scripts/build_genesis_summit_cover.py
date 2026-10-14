"""
Build the binder front-cover insert for the Genesis inaugural Leadership Summit.

Mode B (co-branded, client as home team): Genesis brand leads, JIRAH appears once
at the foot as a small lockup plus a prepared-by line. Letter portrait, designed
to slide into the clear sleeve on the front of the binder.

Brand decisions and why, all sourced from
04 - Client Source Files/Marketing & Collateral/Genesis-Brand-Kit-v1.md:

  Palette      Genesis Red #FF001B used once, as the index mark on the dial and
               the rule under the title. The kit is explicit that red is a single
               signature accent and that backgrounds must not be flooded with it.
               Everything else is charcoal #2D2D2D on white. The kit refuses blue,
               teal and purple outright, so there is no secondary hue anywhere.

  Type         Rubik 500 for the title, Lato 300/400 for everything else - the two
               families the kit assigns. Sizes come off the kit's modular scale
               (11/13/14/16/18/22/24/32/36/48), so the title is 48px rather than an
               arbitrary display size. System fallback stack per the kit.

  Logo         The kit says no light-background variant exists and to set light-mode
               docs as text-only. That is now stale: genesis-logo.png in
               07 - Deliverables/Drafts is the enso lockup in black on white, so the
               cover can carry the real mark. It is only 224px square, and the kit
               caps placement at 400px to avoid resampling softness - hence the logo
               sits at 1.45in and the large geometry is drawn in SVG instead of
               being a blown-up copy of the mark.

  Imagery      The kit allows rendered diagrams in brand colours and refuses stock
               photography ("either real Genesis work, or no image"), and Genesis
               has no photo library. So the cover's image is drawn: a compass face
               - outer ring, 32-point rose, cardinal letters, and a needle sitting
               behind the title.

               The compass is deliberately *precise* where the Genesis enso is
               *brushed*. Two rings in the same idiom would read as redundant; the
               contrast reads as intentional, and an instrument face is close to
               what a controls firm actually sells.

               Red appears twice on the page and no more, per the kit's single-
               accent rule: the needle's north half, and the rule under the title.

Renders through scripts/html_to_pdf_jirah.py, which stages Google Fonts locally so
Rubik and Lato actually embed instead of silently falling back to Segoe UI.

Usage:
    python scripts/build_genesis_summit_cover.py
    python scripts/html_to_pdf_jirah.py <html> <pdf>
"""

from __future__ import annotations

import base64
import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from _paths import ACTIVE_CLIENTS, JIRAH_ROOT, assert_no_legacy_segment  # type: ignore

GENESIS = ACTIVE_CLIENTS / "Genesis Systems"

GENESIS_LOGO = GENESIS / "07 - Deliverables" / "Drafts" / "genesis-logo.png"
JIRAH_LOGO = (
    JIRAH_ROOT / "03 - Marketing & Content" / "Brand Assets" / "1_Logo" / "JIRAH Logo.png"
)

OUT_DIR = GENESIS / "07 - Deliverables" / "Drafts" / "Binder Sheets"
OUT_PATH = OUT_DIR / "Genesis-Summit-Binder-Cover.html"
assert_no_legacy_segment(OUT_PATH)

# Genesis brand palette - the whole permitted set.
RED = "#FF001B"
CHARCOAL = "#2D2D2D"
LIGHT_GREY = "#CCCCCC"


def data_uri(path: Path) -> str:
    """Embed an image so the cover is one portable file that prints without
    hunting for assets on disk."""
    if not path.exists():
        raise FileNotFoundError(f"Brand asset missing: {path}")
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def compass_svg() -> str:
    """Compass face: outer ring, 32-point rose, cardinal letters, and a needle.

    Geometry is a 400-unit square, centre (200, 200). A point at angle t degrees
    clockwise from north sits at (200 + r*sin t, 200 - r*cos t).

    Thirty-two ticks rather than an arbitrary count, because that is what a
    compass rose carries; every fourth runs longer to mark the eight principal
    points. The needle is the traditional pair of narrow triangles - north half
    in Genesis Red, south half in charcoal - which is what makes the shape read
    as a compass rather than as an arrow.

    The needle sits behind the title, so its opacity is the one number worth
    tuning: high enough to be clearly present, low enough that 48px Rubik still
    reads cleanly over it.
    """
    import math

    ticks = []
    for i in range(32):
        t = math.radians(i * 360 / 32)
        # Every fourth tick marks a principal point (N, NE, E, SE, ...).
        inner = 180 if i % 4 else 170
        x1, y1 = 200 + 190 * math.sin(t), 200 - 190 * math.cos(t)
        x2, y2 = 200 + inner * math.sin(t), 200 - inner * math.cos(t)
        ticks.append(
            f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}"/>'
        )

    # Cardinal letters ride between the tick ring and the inner circle.
    r_letter = 157
    cardinals = []
    for label, t_deg in (("N", 0), ("E", 90), ("S", 180), ("W", 270)):
        t = math.radians(t_deg)
        x, y = 200 + r_letter * math.sin(t), 200 - r_letter * math.cos(t)
        cardinals.append(
            f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" '
            f'dominant-baseline="central">{label}</text>'
        )

    return f"""<svg class="compass" viewBox="0 0 400 400" aria-hidden="true">
  <g fill="none" stroke="{CHARCOAL}" stroke-linecap="round">
    <circle cx="200" cy="200" r="190" stroke-width="0.7" opacity="0.28"/>
    <circle cx="200" cy="200" r="138" stroke-width="0.5" opacity="0.13"/>
    <g stroke-width="0.7" opacity="0.24">{''.join(ticks)}</g>
  </g>

  <g class="cardinal" fill="{CHARCOAL}" opacity="0.45">{''.join(cardinals)}</g>

  <!-- Slim waist and no pivot cap: the needle's centre lands within a fifth of
       an inch of the red rule under the title, and anything wider or capped
       there reads as two marks colliding rather than one sitting behind. The
       south half runs lighter than the north - it is the larger visual mass and
       at matching opacity it pulls the eye below the date line. -->
  <g class="needle">
    <polygon points="200,80 205.5,200 194.5,200" fill="{RED}" opacity="0.28"/>
    <polygon points="200,320 205.5,200 194.5,200" fill="{CHARCOAL}" opacity="0.11"/>
  </g>
</svg>"""


HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Genesis Building Controls &mdash; Leadership Summit</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500&family=Lato:wght@300;400&display=swap" rel="stylesheet">
<style>
  @page {{ size: letter portrait; margin: 0; }}

  :root {{
    --red: {red};
    --charcoal: {charcoal};
    --light-grey: {light_grey};
    --sans: "Lato", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    --display: "Rubik", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  }}

  * {{ box-sizing: border-box; }}

  html, body {{ margin: 0; padding: 0; background: #ffffff; }}

  body {{
    font-family: var(--sans);
    color: var(--charcoal);
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}

  /* The sheet is exactly one Letter page. Everything is positioned inside a
     0.75in safe area, per the brand kit's print rules - and the binder sleeve
     hides roughly a quarter inch of the edge, so nothing critical goes near it. */
  .cover {{
    position: relative;
    width: 8.5in;
    height: 11in;
    margin: 0 auto;
    padding: 0.8in 0.75in 0.75in;
    display: flex;
    flex-direction: column;
    align-items: center;
    overflow: hidden;
  }}

  /* ---- Genesis mark ---------------------------------------------------- */
  /* 1.25in: comfortably under the brand kit's 400px placement cap, so the
     224px source is not resampled past the point where the brush edge softens. */
  .mark {{ width: 1.25in; height: auto; display: block; }}

  /* ---- Centre block ---------------------------------------------------- */
  .centre {{
    position: relative;
    flex: 1;
    width: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
  }}

  /* 5.8in: wide enough that the 48px title clears the ring on both sides by
     roughly half an inch. The title has to sit *inside* the circle - a title
     that breaks the ring reads as a collision rather than as containment. */
  .compass {{
    position: absolute;
    top: 50%;
    left: 50%;
    width: 5.8in;
    height: 5.8in;
    transform: translate(-50%, -50%);
    pointer-events: none;
  }}

  .compass .cardinal {{
    font-family: var(--sans);
    font-weight: 400;
    font-size: 15px;
    letter-spacing: 0.06em;
  }}

  .type {{ position: relative; text-align: center; }}

  .eyebrow {{
    font-family: var(--sans);
    font-weight: 400;
    font-size: 11px;
    /* Wider tracking than the long line it replaced - two short words need the
       extra width to hold their own under a 48px title. */
    letter-spacing: 0.42em;
    text-transform: uppercase;
    color: var(--charcoal);
    margin: 0 0 22px;
    text-indent: 0.42em;   /* optical: cancels the trailing letter-space */
  }}

  h1 {{
    font-family: var(--display);
    font-weight: 500;
    font-size: 48px;
    line-height: 1.1;
    letter-spacing: 0.005em;
    color: var(--charcoal);
    margin: 0;
  }}

  .rule {{
    width: 52px;
    height: 2px;
    background: var(--red);
    border: 0;
    margin: 24px auto 22px;
  }}

  .when {{
    font-family: var(--sans);
    font-weight: 400;
    font-size: 18px;
    letter-spacing: 0.02em;
    color: var(--charcoal);
    margin: 0;
  }}

  .where {{
    font-family: var(--sans);
    font-weight: 300;
    font-size: 14px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--charcoal);
    opacity: 0.75;
    margin: 9px 0 0;
    text-indent: 0.08em;
  }}

  /* ---- Foot ------------------------------------------------------------ */
  .foot {{ width: 100%; text-align: center; }}

  .firm {{
    font-family: var(--sans);
    font-weight: 300;
    font-size: 11px;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--charcoal);
    opacity: 0.6;
    margin: 0 0 20px;
    text-indent: 0.16em;
  }}

  .foot hr {{
    width: 100%;
    height: 0;
    border: 0;
    border-top: 1px solid var(--light-grey);
    margin: 0 0 18px;
  }}

  /* Mode B: JIRAH appears once, small, at the foot. Full lockup - never a
     partial mark - at 1.05in, which the 325px source carries cleanly. */
  .jirah {{ width: 1.05in; height: auto; display: block; margin: 0 auto 10px; }}

  .prepared {{
    font-family: var(--sans);
    font-weight: 300;
    font-size: 11px;
    line-height: 1.65;
    letter-spacing: 0.04em;
    color: var(--charcoal);
    opacity: 0.8;
    margin: 0;
  }}

  .prepared .name {{ font-weight: 400; opacity: 1; }}

  @media screen {{
    body {{ background: #eceef0; padding: 28px 0; }}
    .cover {{ box-shadow: 0 2px 18px rgba(0,0,0,0.16); background: #fff; }}
  }}
</style>
</head>
<body>

<div class="cover">

  <img class="mark" src="{genesis_logo}" alt="Genesis Building Controls">

  <div class="centre">
    {compass}
    <div class="type">
      <p class="eyebrow">The Inaugural</p>
      <h1>Leadership Summit</h1>
      <hr class="rule">
      <p class="when">1&ndash;2 October 2026</p>
      <p class="where">Kelowna, British Columbia</p>
    </div>
  </div>

  <div class="foot">
    <p class="firm">Genesis Building Controls Ltd.</p>
    <hr>
    <img class="jirah" src="{jirah_logo}" alt="JIRAH Growth Partners">
    <p class="prepared">
      Prepared by JIRAH Growth Partners<br>
      <span class="name">Joshua Marshall, MBA</span> &middot; Principal &amp; Founder
    </p>
  </div>

</div>

</body>
</html>
"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    html = HTML.format(
        red=RED,
        charcoal=CHARCOAL,
        light_grey=LIGHT_GREY,
        genesis_logo=data_uri(GENESIS_LOGO),
        jirah_logo=data_uri(JIRAH_LOGO),
        compass=compass_svg(),
    )
    OUT_PATH.write_text(html, encoding="utf-8")
    print(f"wrote {OUT_PATH}")
    print(f"      {OUT_PATH.stat().st_size / 1024:.0f} KB")
    print()
    print("Render to print-ready PDF:")
    print(f'  python scripts/html_to_pdf_jirah.py "{OUT_PATH}"')


if __name__ == "__main__":
    main()
