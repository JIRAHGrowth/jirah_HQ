"""Render a JIRAH HTML deliverable to print-ready PDF via headless Chrome.

Two problems this solves, both discovered building the Genesis org architecture
deliverable:

1. **Webfonts silently fall back.** Headless Chrome does not apply @font-face
   from a remote URL *or* from a base64 data URI — a Mode A deliverable prints
   in Segoe UI instead of Playfair Display + DM Sans, and nothing warns you.
   It *does* honour fonts referenced as local files alongside the page, with
   --allow-file-access-from-files. So this script stages a copy of the HTML in
   a temp directory, downloads the fonts next to it, rewrites the @font-face
   rules to point at them, and renders from there. The original HTML is never
   modified and keeps its portable Google Fonts <link>.

2. **Chrome stamps filename, URL and timestamp** into the page header/footer by
   default. --no-pdf-header-footer suppresses it.

The render is verified afterwards: if the expected font families are not
embedded in the PDF, the script says so rather than shipping a silent fallback.

Usage:
    python scripts/html_to_pdf_jirah.py input.html [output.pdf]
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)

CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]

LINK_RE = re.compile(
    r'<link[^>]+href="(https://fonts\.googleapis\.com/css2\?[^"]+)"[^>]*>', re.I
)
PRECONNECT_RE = re.compile(
    r'\s*<link[^>]+rel="preconnect"[^>]+fonts\.(?:googleapis|gstatic)\.com[^>]*>', re.I
)
WOFF2_RE = re.compile(r"https://fonts\.gstatic\.com/[^)\s]+?\.woff2")


def find_chrome() -> str:
    for c in CHROME_CANDIDATES:
        if Path(c).exists():
            return c
    sys.exit("No Chrome or Edge found — cannot render PDF.")


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def parse_link(css_url: str) -> list[tuple[str, int, int, bool]]:
    """Parse a css2 link into discrete (family, italic, weight, required) combos.

    Google's css2 endpoint returns *variable* font faces when asked for an axis
    range — e.g. `font-weight: 400 700;`. Headless Chrome rejects those outright
    and embeds nothing. Requesting each weight individually returns a static
    face, which Chrome accepts. So we take the families and axis tuples out of
    the original link and re-request them one at a time.

    `required` marks the weights the page actually asked for. The speculative
    fill-in weights below are best-effort: not every family ships them (Lato has
    no 500 or 600, for one), and Google answers 400 for a weight that does not
    exist. Those must not sink the render.
    """
    combos: list[tuple[str, int, int, bool]] = []
    for spec in re.findall(r"family=([^&]+)", css_url):
        if ":" not in spec:
            combos.append((spec, 0, 400, True))
            continue
        fam, axis_spec = spec.split(":", 1)
        axes, _, tuples = axis_spec.partition("@")
        axis_names = axes.split(",")
        for tup in tuples.split(";"):
            parts = tup.split(",")
            if len(parts) != len(axis_names):
                continue
            vals = dict(zip(axis_names, parts))
            try:
                weight = int(float(vals.get("wght", "400")))
            except ValueError:
                continue
            italic = 1 if vals.get("ital", "0").strip() == "1" else 0
            combos.append((fam, italic, weight, True))

    # A stylesheet often uses a weight the <link> never asked for — the page
    # then falls back to a system font for just those elements, which is easy
    # to miss. Request the full upright range for every family we touch, and
    # let the ones that do not exist fall away in stage().
    required = {c[:3] for c in combos}
    for fam in {c[0] for c in combos}:
        for w in (400, 500, 600, 700):
            if (fam, 0, w) not in required:
                combos.append((fam, 0, w, False))
    return sorted(set(combos))


def stage(html_path: Path, work: Path) -> tuple[Path, list[str]]:
    """Copy the HTML into `work` with fonts localised. Returns (staged, families)."""
    html = html_path.read_text(encoding="utf-8")
    families: list[str] = []

    m = LINK_RE.search(html)
    if not m:
        staged = work / html_path.name
        staged.write_text(html, encoding="utf-8")
        return staged, families

    css_url = m.group(1).replace("&amp;", "&")
    combos = parse_link(css_url)
    print(f"  requesting {len(combos)} discrete weights")

    blocks: list[str] = []
    n = 0
    skipped: list[str] = []
    for fam, italic, weight, required in combos:
        spec = f"ital,wght@1,{weight}" if italic else f"wght@{weight}"
        try:
            css = fetch(
                f"https://fonts.googleapis.com/css2?family={fam}:{spec}&display=block"
            ).decode("utf-8")
        except urllib.error.HTTPError:
            if required:
                raise
            # Speculative weight this family does not publish — fine to drop.
            skipped.append(f"{fam} {weight}")
            continue
        for u in sorted(set(WOFF2_RE.findall(css))):
            name = f"g{n}.woff2"
            n += 1
            (work / name).write_bytes(fetch(u))
            css = css.replace(u, name)
        blocks.append(css)

    css = "\n".join(blocks)
    css = css.replace("font-display: swap;", "font-display: block;")

    # Guard: a weight *range* means Chrome will silently drop the face.
    ranges = [w for w in re.findall(r"font-weight:\s*([^;]+);", css) if " " in w.strip()]
    if ranges:
        print(f"  WARNING: {len(ranges)} variable-weight faces survived — may not embed")

    families = sorted(set(re.findall(r"font-family:\s*'([^']+)'", css)))
    print(f"  fonts: {n} files | families: {', '.join(families)}")
    if skipped:
        print(f"  not published, skipped: {', '.join(skipped)}")

    html = LINK_RE.sub(f"<style>\n{css}\n</style>", html, count=1)
    html = PRECONNECT_RE.sub("", html)

    staged = work / html_path.name
    staged.write_text(html, encoding="utf-8")
    return staged, families


def embedded_fonts(pdf: Path) -> list[str]:
    raw = pdf.read_bytes()
    return sorted({f.decode() for f in re.findall(rb"/BaseFont\s*/([A-Za-z0-9+\-]+)", raw)})


def render(html_path: Path, pdf_path: Path) -> None:
    chrome = find_chrome()
    html_path = html_path.resolve()
    pdf_path = pdf_path.resolve()

    with tempfile.TemporaryDirectory(prefix="jirah_pdf_") as tmp:
        work = Path(tmp)
        staged, families = stage(html_path, work)
        out = work / "out.pdf"

        subprocess.run(
            [
                chrome,
                "--headless=new",
                "--disable-gpu",
                "--no-pdf-header-footer",          # no filename / URL / timestamp
                "--allow-file-access-from-files",  # lets @font-face read the staged fonts
                f"--user-data-dir={work / 'profile'}",
                f"--print-to-pdf={out}",
                "--virtual-time-budget=30000",
                staged.as_uri(),
            ],
            check=True, capture_output=True, timeout=180,
        )

        if not out.exists():
            sys.exit("Chrome produced no PDF.")

        fonts = embedded_fonts(out)
        pages = len(re.findall(rb"/Type\s*/Page[^s]", out.read_bytes()))

        pdf_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(out, pdf_path)

    print(f"  pages: {pages}")
    print(f"  embedded: {', '.join(fonts)}")

    # Verify the intended fonts actually made it in
    if families:
        want = {f.replace(" ", "").lower() for f in families}
        got = " ".join(fonts).replace(" ", "").lower()
        missing = [f for f, k in zip(families, want) if k not in got]
        if missing:
            print(f"  WARNING: fell back to system fonts for: {', '.join(missing)}")
        else:
            print("  fonts OK")

    print(f"OK  {pdf_path}  ({pdf_path.stat().st_size:,} bytes)")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("html", type=Path)
    ap.add_argument("pdf", type=Path, nargs="?", default=None)
    a = ap.parse_args()
    if not a.html.exists():
        sys.exit(f"not found: {a.html}")
    render(a.html, a.pdf or a.html.with_suffix(".pdf"))


if __name__ == "__main__":
    main()
