"""Convert Joshua's Genesis action-prep .md into a clean, readable .docx.

Keeps typography Word-native (Calibri 11), plain style — no Genesis
gold / Garamond / callout boxes (internal doc, not client-facing).
Handles a subset of markdown sufficient for this file:
  - ATX headings (# / ## / ### / ####)
  - Bold (**text**), italic (*text* / _text_)
  - Bullet lists (- ... at start of line, nested with two-space indent)
  - Horizontal rule (---)
  - Paragraphs of prose
  - Inline links [text](url) -> rendered as "text" with hyperlink

Usage:
    python md_to_docx_prep.py <path-to-md>
Output: sibling .docx next to the input.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Pt, RGBColor, Inches

sys.path.insert(0, str(Path(__file__).parent))
from _paths import assert_no_legacy_segment  # noqa: E402


BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
ITALIC_RE = re.compile(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)|_(.+?)_")
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
CODE_RE = re.compile(r"`([^`]+)`")


def add_hyperlink(paragraph, url: str, text: str):
    """Add a hyperlink run to a paragraph."""
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)

    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")

    color = OxmlElement("w:color")
    color.set(qn("w:val"), "1F4E79")
    rPr.append(color)

    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    rPr.append(underline)

    new_run.append(rPr)

    t = OxmlElement("w:t")
    t.text = text
    t.set(qn("xml:space"), "preserve")
    new_run.append(t)

    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def render_inline(paragraph, text: str, base_bold: bool = False, base_italic: bool = False):
    """Render an inline span into the paragraph, handling **bold**, *italic*, [link](url), `code`."""
    # First split by links so we can add hyperlinks as their own runs.
    parts = []
    last = 0
    for m in LINK_RE.finditer(text):
        if m.start() > last:
            parts.append(("text", text[last:m.start()]))
        parts.append(("link", m.group(1), m.group(2)))
        last = m.end()
    if last < len(text):
        parts.append(("text", text[last:]))

    for part in parts:
        if part[0] == "link":
            add_hyperlink(paragraph, part[2], part[1])
        else:
            _render_formatted(paragraph, part[1], base_bold, base_italic)


def _render_formatted(paragraph, text: str, base_bold: bool, base_italic: bool):
    """Handle **bold**, *italic*, and `code` within a plain text span."""
    # Walk through, splitting on bold and italic markers.
    # Simple approach: iteratively find nearest marker and split.
    remaining = text
    while remaining:
        b = BOLD_RE.search(remaining)
        c = CODE_RE.search(remaining)
        i = ITALIC_RE.search(remaining)
        # Find whichever matches earliest.
        candidates = [(m, kind) for m, kind in [(b, "b"), (c, "c"), (i, "i")] if m]
        if not candidates:
            _add_run(paragraph, remaining, bold=base_bold, italic=base_italic)
            break
        m, kind = min(candidates, key=lambda x: x[0].start())
        if m.start() > 0:
            _add_run(paragraph, remaining[: m.start()], bold=base_bold, italic=base_italic)
        inner = m.group(1) if kind != "i" else (m.group(1) or m.group(2))
        if kind == "b":
            # Recurse for nested italic/link inside bold.
            _render_formatted(paragraph, inner, base_bold=True, base_italic=base_italic)
        elif kind == "i":
            _render_formatted(paragraph, inner, base_bold=base_bold, base_italic=True)
        else:  # code
            _add_run(paragraph, inner, bold=base_bold, italic=base_italic, mono=True)
        remaining = remaining[m.end():]


def _add_run(paragraph, text: str, bold=False, italic=False, mono=False):
    if not text:
        return
    run = paragraph.add_run(text)
    run.bold = bold
    run.italic = italic
    if mono:
        run.font.name = "Consolas"
        run.font.size = Pt(10)


def build_document(md_path: Path, docx_path: Path):
    lines = md_path.read_text(encoding="utf-8").splitlines()

    doc = Document()

    # Base style tuning — Word-native, clean.
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.space_before = Pt(0)

    for level in (1, 2, 3, 4):
        h = doc.styles[f"Heading {level}"]
        h.font.name = "Calibri"
        h.font.color.rgb = RGBColor(0x1F, 0x1F, 0x1F)
        h.paragraph_format.space_before = Pt(14 if level == 1 else 12)
        h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.keep_with_next = True

    # Set page margins to something readable.
    for section in doc.sections:
        section.top_margin = Inches(0.9)
        section.bottom_margin = Inches(0.9)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # Horizontal rule.
        if stripped in ("---", "***", "___"):
            _add_horizontal_rule(doc)
            i += 1
            continue

        # Blank line -> paragraph break (nothing to emit; python-docx spacing handles it).
        if not stripped:
            i += 1
            continue

        # Headings.
        m = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if m:
            level = min(len(m.group(1)), 4)
            para = doc.add_heading("", level=level)
            render_inline(para, m.group(2).strip())
            i += 1
            continue

        # Bullet list -- gather contiguous bullet lines (handle simple nested by two-space indent).
        if re.match(r"^\s*[-*]\s+", line):
            while i < len(lines) and re.match(r"^\s*[-*]\s+", lines[i]):
                bul = re.match(r"^(\s*)[-*]\s+(.*)$", lines[i])
                indent = len(bul.group(1))
                content = bul.group(2)
                style = "List Bullet" if indent < 2 else "List Bullet 2"
                para = doc.add_paragraph(style=style)
                para.paragraph_format.space_after = Pt(3)
                render_inline(para, content)
                i += 1
            continue

        # Otherwise treat as a paragraph -- consume continuation lines until blank or new block.
        para_lines = [stripped]
        i += 1
        while i < len(lines):
            nxt = lines[i]
            nxt_stripped = nxt.strip()
            if not nxt_stripped:
                break
            if re.match(r"^#{1,6}\s+", nxt_stripped):
                break
            if re.match(r"^\s*[-*]\s+", nxt):
                break
            if nxt_stripped in ("---", "***", "___"):
                break
            para_lines.append(nxt_stripped)
            i += 1
        para = doc.add_paragraph()
        render_inline(para, " ".join(para_lines))

    assert_no_legacy_segment(docx_path)
    doc.save(docx_path)


def _add_horizontal_rule(doc):
    para = doc.add_paragraph()
    p_pr = para._p.get_or_add_pPr()
    p_bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "C6C6C6")
    p_bdr.append(bottom)
    p_pr.append(p_bdr)


def main():
    if len(sys.argv) != 2:
        print("Usage: python md_to_docx_prep.py <path-to-md>")
        sys.exit(2)

    src = Path(sys.argv[1])
    if not src.exists():
        print(f"ERROR: source does not exist: {src}")
        sys.exit(2)

    out = src.with_suffix(".docx")
    build_document(src, out)
    print(f"OK: wrote {out}")


if __name__ == "__main__":
    main()
