"""
Build the Genesis org chart as a standalone one-page printable HTML.

The chart lives inside Section 02 of the full architecture document, where it is
sized to fit a portrait page alongside body copy. Joshua wanted it on its own
sheet he can print, hand out at the Leadership Summit, and pin up - so this
lifts the same chart onto a single LANDSCAPE letter page at a size that reads
from across a table.

Design language is lifted verbatim from
2026-08-19-Genesis-Org-Architecture-CLIENT-v1.html (Mode A: Playfair Display +
DM Sans, navy/gold, tier tags, box rules) so the sheet and the document read as
one set. Box type is stepped up a little because the page is no longer
competing with body copy.

Content is v2-accurate, matching Genesis-Org-Architecture-v2.docx:
  - Service & Warranty Lead (not Coordinator), Nathan named into the seat.
  - Alberta estimator flagged as location-flexible.

Render with:
    python scripts/html_to_pdf_jirah.py <the html> <the pdf>

which localises the webfonts so headless Chrome does not silently fall back to
Segoe UI. @page carries `landscape`; Chrome honours it.
"""

import sys
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WS / "scripts"))

from _paths import ACTIVE_CLIENTS, assert_no_legacy_segment  # type: ignore

OUT_PATH = (
    ACTIVE_CLIENTS
    / "Genesis Systems"
    / "07 - Deliverables"
    / "Drafts"
    / "Genesis-Org-Chart-v2.html"
)
assert_no_legacy_segment(OUT_PATH)


HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Genesis Building Controls &mdash; Organizational Structure</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,700;1,9..40,400&display=swap" rel="stylesheet">
<style>
  :root{
    --gold:#C5A55A; --gold-deep:#A8873C;
    --navy:#111827; --navy-soft:#2C3444;
    --ink:#1D2430; --muted:#5E6675;
    --bg:#FFFFFF;
    --rule:#DED8CA; --rule-soft:#EDE9DF;
    --warn:#8A5A12; --warn-bg:#FBF3E3;
    --ok:#2F5D3A; --ok-bg:#EDF3EE;
    --blue:#2A4A73; --blue-bg:#EEF2F7;
  }

  @page{ size:letter landscape; margin:9mm 11mm }

  *{ box-sizing:border-box }

  html,body{ margin:0;padding:0 }

  body{
    background:var(--bg);color:var(--ink);
    font-family:"DM Sans",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
    font-size:10pt;line-height:1.45;-webkit-font-smoothing:antialiased;
  }

  .sheet{ display:flex;flex-direction:column;gap:5px }

  /* ---------- masthead ---------- */
  .mast{
    display:flex;align-items:flex-end;justify-content:space-between;gap:16px;
    border-bottom:2px solid var(--navy);padding-bottom:5px;
  }
  .mast h1{
    font-family:"Playfair Display",Georgia,serif;font-weight:600;
    font-size:15pt;line-height:1.02;margin:0;color:var(--navy);
  }
  .mast .sub{
    font-size:8pt;color:var(--muted);margin-top:1px;
  }
  .mast .meta{
    text-align:right;font-size:7.2pt;letter-spacing:.14em;text-transform:uppercase;
    color:var(--gold-deep);font-weight:700;line-height:1.7;white-space:nowrap;
  }
  .mast .meta span{ display:block;letter-spacing:.02em;text-transform:none;
    color:var(--muted);font-weight:400;font-size:7.8pt }

  /* ---------- org chart ---------- */
  .chart{ border:1px solid var(--rule);padding:7px 8px 6px;background:#FDFCFA }
  .tier{ margin-bottom:1px }
  .tier-tag{
    display:flex;align-items:baseline;gap:8px;font-size:7.2pt;letter-spacing:.16em;
    text-transform:uppercase;color:var(--gold-deep);font-weight:700;margin:0 0 3px;
  }
  .tier-tag span{
    font-size:8pt;letter-spacing:.02em;text-transform:none;
    color:var(--muted);font-weight:400;
  }
  .row{ display:flex;gap:7px }
  .box{
    background:#FFF;border:1px solid var(--rule);border-top:2px solid var(--navy);
    padding:3.5px 7px;flex:1 1 0;min-width:0;
  }
  .box.l1{ border-top-color:var(--gold);background:var(--navy);flex:0 1 330px }
  .box.l1 .who{ color:#FFF;font-size:9.6pt }
  .box.l1 .what{ color:#B9BFCB }
  .box.l2{ border-top-color:var(--gold) }
  .box.full{ flex:1 1 100% }
  .who{ font-weight:700;font-size:8.6pt;color:var(--navy);line-height:1.15 }
  .who em{ font-style:normal;color:var(--gold-deep) }
  .what{ font-size:7pt;color:var(--muted);margin-top:1px;line-height:1.24 }
  .connector{ height:6px;margin-left:18px;border-left:1px solid var(--rule) }
  .mirror{ display:grid;grid-template-columns:1fr 1fr;gap:7px;align-items:start }
  .mircol{ border:1px solid var(--rule);padding:5px 6px 5px;background:#FFF }
  .mirhead{
    font-size:7.2pt;letter-spacing:.12em;text-transform:uppercase;font-weight:700;
    color:var(--gold-deep);margin-bottom:4px;padding-bottom:3px;
    border-bottom:1px solid var(--rule-soft);
  }
  .mircol .row + .row{ margin-top:5px }
  .tierlbl{ margin:7px 0 3px;font-size:7.6pt;color:var(--muted);font-weight:500 }

  /* ---------- footnote strip ---------- */
  .notes{ display:grid;grid-template-columns:repeat(4,1fr);gap:7px }
  .note{
    border-left:2.5px solid var(--gold);background:#FAF7EF;
    padding:4px 7px;font-size:6.7pt;line-height:1.28;color:var(--ink);
  }
  .note.w{ background:var(--warn-bg);border-left-color:var(--warn) }
  .note.b{ background:var(--blue-bg);border-left-color:var(--blue) }
  .note.ok{ background:var(--ok-bg);border-left-color:var(--ok) }
  .note .nt{
    font-size:7pt;letter-spacing:.13em;text-transform:uppercase;font-weight:700;
    margin-bottom:2px;color:var(--gold-deep);
  }
  .note.w .nt{ color:var(--warn) }
  .note.b .nt{ color:var(--blue) }
  .note.ok .nt{ color:var(--ok) }
  .note p{ margin:0 }
  .note strong{ color:var(--navy) }

  .foot{
    display:flex;justify-content:space-between;font-size:6.5pt;color:var(--muted);
    border-top:1px solid var(--rule-soft);padding-top:3px;
  }

  /* Keep every structural unit whole, and keep the sheet to one page. */
  .box,.mircol,.note{ page-break-inside:avoid;break-inside:avoid }
</style>
</head>
<body>
<div class="sheet">

  <div class="mast">
    <div>
      <h1>Genesis Building Controls</h1>
      <div class="sub">Organizational Structure &mdash; five tiers, and who sits in each</div>
    </div>
    <div class="meta">
      Version 2
      <span>30 September 2026</span>
      <span>JIRAH Growth Partners</span>
    </div>
  </div>

  <div class="chart">

    <div class="tier">
      <div class="tier-tag">Tier 1 <span>Ownership and firm direction</span></div>
      <div class="row">
        <div class="box l1">
          <div class="who">Trent &mdash; Owner / General Manager</div>
          <div class="what">Firm direction, commercial policy, pricing, capital, senior compensation, brand, new business development.</div>
        </div>
      </div>
    </div>

    <div class="connector"></div>

    <div class="tier">
      <div class="tier-tag">Tier 2 <span>Leadership team &mdash; four seats reporting to Trent</span></div>
      <div class="row">
        <div class="box l2">
          <div class="who">Derrick</div>
          <div class="what">Regional Manager &mdash; Metro Vancouver.</div>
        </div>
        <div class="box l2">
          <div class="who">Tanya</div>
          <div class="what">Office Manager &mdash; finance, payroll, compliance, HR administration. All regions.</div>
        </div>
        <div class="box l2">
          <div class="who">Lance</div>
          <div class="what">Regional Manager &mdash; Okanagan. Also Genesis&rsquo;s Technical Lead.</div>
        </div>
        <div class="box l2">
          <div class="who">Trevor</div>
          <div class="what">Lead Estimator &mdash; pre-construction, pricing, go/no-go. All regions.</div>
        </div>
      </div>
    </div>

    <div class="connector"></div>

    <div class="tier">
      <div class="tier-tag">Tier 3 <span>Delivery and functional leadership</span></div>
      <div class="mirror">
        <div class="mircol">
          <div class="mirhead">Lance &mdash; Okanagan</div>
          <div class="row">
            <div class="box full">
              <div class="who">Senior Controls Technologist</div>
              <div class="what">Programming, integration, commissioning, controls standards.</div>
            </div>
          </div>
          <div class="row">
            <div class="box full">
              <div class="who">Project Manager</div>
              <div class="what">Project delivery from award to completion.</div>
            </div>
          </div>
        </div>
        <div class="mircol">
          <div class="mirhead">Derrick &mdash; Metro Vancouver</div>
          <div class="row">
            <div class="box full">
              <div class="who">Senior Controls Technologist</div>
              <div class="what">Programming, integration, commissioning, controls standards.</div>
            </div>
          </div>
          <div class="row">
            <div class="box full">
              <div class="who">Project Manager</div>
              <div class="what">Project delivery from award to completion.</div>
            </div>
          </div>
          <div class="row">
            <div class="box full">
              <div class="who">Service &amp; Warranty Lead <em>&mdash; Nathan</em></div>
              <div class="what">Service revenue, warranty conversion, existing-client growth.</div>
            </div>
          </div>
        </div>
      </div>

      <p class="tierlbl">Trevor &mdash; estimating, all regions</p>
      <div class="row">
        <div class="box full">
          <div class="who">Estimators</div>
          <div class="what">Takeoffs, pricing buildups and bid packages to the Lead Estimator&rsquo;s standard &mdash; including the Alberta estimator as that region opens, a seat that need not be located in Alberta. Named accounts route to Lance for pricing; Trevor keeps accountability for margin at bid.</div>
        </div>
      </div>
    </div>

    <div class="connector"></div>

    <div class="tier">
      <div class="tier-tag">Tiers 4 &amp; 5 <span>Field and technical execution &mdash; identical in both regions</span></div>
      <div class="mirror">
        <div class="mircol">
          <div class="mirhead">Under the Project Manager</div>
          <div class="row">
            <div class="box full">
              <div class="who">Lead Foreperson</div>
              <div class="what">Site execution, crew direction, safety on the tools, crew time approval. Project direction from the PM; career direction from the Regional Manager.</div>
            </div>
          </div>
          <div class="row">
            <div class="box">
              <div class="who">Controls Electrician</div>
              <div class="what">Journeyperson. Mentors apprentices.</div>
            </div>
            <div class="box">
              <div class="who">Apprentice</div>
              <div class="what">Learning the trade toward a Red Seal ticket.</div>
            </div>
          </div>
        </div>
        <div class="mircol">
          <div class="mirhead">Under the Senior Controls Technologist</div>
          <div class="row">
            <div class="box full">
              <div class="who">Controls Technologist</div>
              <div class="what">Controls design and programming on assigned projects, to the documented standard. Works to the regional PM on scheduling and scope.</div>
            </div>
          </div>
          <div class="row">
            <div class="box full" style="border-top-style:dashed;border-top-color:var(--warn)">
              <div class="who">Service Technician <em>&mdash; not yet named</em></div>
              <div class="what">One seat per region. Job description ready; the work is carried today by controls electricians alongside project work.</div>
            </div>
          </div>
        </div>
      </div>
    </div>

  </div>

  <div class="notes">
    <div class="note">
      <div class="nt">The regional lines are identical</div>
      <p>Same seats, same reporting, same standards &mdash; so a practice proven in one region transfers to the other without translation, and <strong>Alberta inherits a tested structure</strong> rather than an invented one.</p>
    </div>
    <div class="note b">
      <div class="nt">One deliberate exception</div>
      <p>The <strong>Service &amp; Warranty Lead</strong> sits in Metro Vancouver only. Service revenue is being built and proven from one seat first; the playbooks built there become the template for the Okanagan and for Alberta.</p>
    </div>
    <div class="note w">
      <div class="nt">The gap that matters most</div>
      <p><strong>No Service Technician is named in either region.</strong> Until one is, service delivery rests on individuals rather than a function &mdash; and the Metro Vancouver Regional Manager cannot fully step out of the service route.</p>
    </div>
    <div class="note ok">
      <div class="nt">Two seats answer to two people</div>
      <p>The <strong>Lead Foreperson</strong> and the <strong>Controls Technologist</strong> take project direction from one seat and career direction from another. Work moves between projects; a career does not.</p>
    </div>
  </div>

  <div class="foot">
    <div>JIRAH Growth Partners &middot; Prepared for Genesis Building Controls Ltd.</div>
    <div>Organizational Structure &middot; v2 &middot; Accompanies the Organizational Architecture document, Section 02</div>
  </div>

</div>
</body>
</html>
"""


def build():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(HTML, encoding="utf-8")
    print(f"Wrote: {OUT_PATH}")


if __name__ == "__main__":
    build()
