#!/usr/bin/env python3
"""Build the official आमाको माया logo package and stationery into official/.

The logo comes from the traced vector master (lib/official.py, made by
trace_official.py from the approved artwork); company details come from
official/company.json (edit that file, then rebuild).

Outputs
  official/logo/svg|pdf|png/   primary (the approved design), vertical, symbol
                               × navy, black (monochrome), white (for dark grounds)
  official/seal/               round company seal
  official/stationery/         letterhead, business card, envelope, email signature
  official/guidelines/         one-page logo sheet

Requires rsvg-convert (librsvg) for PNG and PDF exports.
Run: python3 scripts/build_official.py
"""
from __future__ import annotations

import json
import math
import subprocess
from html import escape
from pathlib import Path

from lib.brand import BLACK, NAVY, WHITE, svg_doc
from lib.official import (HEAD_DIAMETER, SYMBOL_BOX, WORDMARK_BOX, f, size, symbol, text,
                          wordmark)
from lib.textpath import outline

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "official"
COMPANY = json.loads((OUT / "company.json").read_text())
DEVA = "mukta/Mukta-Bold.ttf"
LATIN = "mukta/Mukta-Regular.ttf"
LATIN_BOLD = "mukta/Mukta-SemiBold.ttf"

COLORS = {
    "navy": dict(label="Navy", mark=NAVY),
    "black": dict(label="Monochrome black", mark=BLACK),
    "white": dict(label="White, for dark backgrounds", mark=WHITE),
}
DESC = ("आमाको माया: the mother's head and sheltering arm enclose her child and the "
        "child's heart — maternal love, care and protection.")


# ── export helpers ────────────────────────────────────────────────────────────

def write(path: Path, s: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(s)


def render(svg: Path, out: Path, width: int | None = None, fmt: str = "png", bg: str | None = None):
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["rsvg-convert", "-f", fmt]
    if width:
        cmd += ["-w", str(width)]
    if bg:
        cmd += ["-b", bg]
    subprocess.run([*cmd, str(svg), "-o", str(out)], check=True)


# ── logo lockups ──────────────────────────────────────────────────────────────
# Each returns (width, height, body). Units: pixels of the approved artwork.

PAD = HEAD_DIAMETER * 0.25


def _frame(parts: list[tuple[str, tuple[float, float, float, float]]]):
    """Shift parts so their joint bounding box starts at PAD; return w, h, body."""
    x0 = min(b[0] for _, b in parts) - PAD
    y0 = min(b[1] for _, b in parts) - PAD
    x1 = max(b[2] for _, b in parts) + PAD
    y1 = max(b[3] for _, b in parts) + PAD
    body = "".join(s for s, _ in parts)
    return x1 - x0, y1 - y0, f'<g transform="translate({f(-x0)} {f(-y0)})">{body}</g>'


# English wordmark: set in Mukta to mirror the hand-lettered Nepali lines —
# same left edges, line-1 cap height on the shirorekha, line 2 indented as drawn.
EN_NAME, EN_SUFFIX = "Aamako Maya", "Apps Pvt. Ltd."
EN_NAME_FONT, EN_SUFFIX_FONT = "mukta/Mukta-ExtraBold.ttf", "mukta/Mukta-Bold.ttf"


def _cap(font: str, size_: float) -> float:
    return -outline("H", font, size_).y_min


def wordmark_en(color: str) -> tuple[str, tuple[float, float, float, float]]:
    """English wordmark in artwork coordinates, occupying the Nepali wordmark's place."""
    x0, y0, x1, y1 = WORDMARK_BOX
    o = outline(EN_NAME, EN_NAME_FONT, 100)
    s1 = 100 * (x1 - x0 - 8) / (o.x_max - o.x_min)
    svg1, a = text(EN_NAME, EN_NAME_FONT, s1, color, x0, y0 + 32 + _cap(EN_NAME_FONT, s1))
    s2 = s1 * 0.8
    svg2, b = text(EN_SUFFIX, EN_SUFFIX_FONT, s2, color, x0 + 72, 325 + _cap(EN_SUFFIX_FONT, s2))
    box = (min(a.x_min, b.x_min), min(a.y_min, b.y_min), max(a.x_max, b.x_max), max(a.y_max, b.y_max))
    return f'<g id="wordmark">{svg1}{svg2}</g>', box


def _wordmark(color: str, lang: str):
    if lang == "en":
        return wordmark_en(color)
    return wordmark(color, *WORDMARK_BOX[:2]), WORDMARK_BOX


def lockup_primary(color: str, lang: str = "np"):
    """The approved design exactly as drawn: mark with the wordmark nested beside it."""
    return _frame([(symbol(color, *SYMBOL_BOX[:2]), SYMBOL_BOX), _wordmark(color, lang)])


def lockup_vertical(color: str, lang: str = "np"):
    """Mark centred above the wordmark — for square and portrait spaces."""
    sw, sh = size(SYMBOL_BOX)
    wm, box = _wordmark(color, lang)
    ww, wh = size(box)
    cx = max(sw, ww) / 2
    sx = cx - sw * 0.45          # the crescent's bowl, not its tail, sits on the axis
    wx, wy = cx - ww / 2, sh + HEAD_DIAMETER * 0.5
    moved = f'<g transform="translate({f(wx - box[0])} {f(wy - box[1])})">{wm}</g>'
    return _frame([(symbol(color, sx, 0), (sx, 0, sx + sw, sh)),
                   (moved, (wx, wy, wx + ww, wy + wh))])


def lockup_symbol(color: str):
    sw, sh = size(SYMBOL_BOX)
    return _frame([(symbol(color), (0, 0, sw, sh))])


LAYOUTS = {
    # layout: (builder, title, png widths)
    "primary": (lockup_primary, "primary logo", (1000, 3000)),
    "vertical": (lockup_vertical, "vertical logo", (800, 2400)),
    "primary-en": (lambda c: lockup_primary(c, "en"), "primary logo, English", (1000, 3000)),
    "vertical-en": (lambda c: lockup_vertical(c, "en"), "vertical logo, English", (800, 2400)),
    "symbol": (lockup_symbol, "symbol", (512, 2048)),
}


def build_logos() -> int:
    count = 0
    for layout, (build, title, widths) in LAYOUTS.items():
        for cname, c in COLORS.items():
            w, h, body = build(c["mark"])
            stem = f"amakomaya-official-{layout}-{cname}"
            svg = OUT / "logo" / "svg" / f"{stem}.svg"
            write(svg, svg_doc(w, h, body, f"आमाको माया {title} — {c['label'].lower()}", DESC))
            render(svg, OUT / "logo" / "pdf" / f"{stem}.pdf", fmt="pdf")
            for pw in widths:
                render(svg, OUT / "logo" / "png" / f"{stem}-{pw}.png", width=pw)
            count += 1
    return count


# ── shared document helpers ───────────────────────────────────────────────────

def tx(s: str, font: str, size_: float, color: str, x: float, y: float, anchor: str = "start") -> str:
    """Outlined text; ``anchor`` is start, middle or end like SVG text-anchor."""
    o = outline(s, font, size_)
    if anchor == "middle":
        x -= (o.x_max + o.x_min) / 2
    elif anchor == "end":
        x -= o.x_max
    return text(s, font, size_, color, x, y)[0]


def logo_at(layout: str, color: str, x: float, y: float, height: float | None = None,
            width: float | None = None, anchor: str = "start") -> tuple[str, float, float]:
    """Embed a lockup scaled to a height or width; returns (svg, w, h)."""
    w, h, body = LAYOUTS[layout][0](color)
    k = height / h if height else width / w
    if anchor == "middle":
        x -= w * k / 2
    elif anchor == "end":
        x -= w * k
    return f'<g transform="translate({f(x)} {f(y)}) scale({f(k)})">{body}</g>', w * k, h * k


def mm_doc(w: float, h: float, body: str, title: str) -> str:
    return svg_doc(w, h, body, title, width=f"{f(w)}mm", height=f"{f(h)}mm")


def export_doc(svg: Path, preview_width: int):
    render(svg, svg.with_suffix(".pdf"), fmt="pdf")
    render(svg, svg.with_suffix(".png"), width=preview_width, bg=WHITE)


# ── company seal ──────────────────────────────────────────────────────────────

def arc_text(s: str, font: str, size_: float, color: str, cx: float, cy: float, r: float,
             bottom: bool = False) -> str:
    """Text set glyph by glyph along a circle, centred at the top (or bottom).

    Top: baseline on radius ``r``, letters pointing outward, reading clockwise.
    Bottom: baseline on radius ``r``, letters pointing inward, reading left to right.
    """
    import uharfbuzz as hb
    from fontTools.misc.transform import Transform
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from lib.textpath import _load, _num

    tt, face = _load(font)
    k = size_ / tt["head"].unitsPerEm
    buf = hb.Buffer()
    buf.add_str(s)
    buf.guess_segment_properties()
    hb.shape(hb.Font(face), buf, {"kern": True})
    glyphs, order = tt.getGlyphSet(), tt.getGlyphOrder()
    total = sum(p.x_advance for p in buf.glyph_positions) * k
    pen = SVGPathPen(glyphs, ntos=_num)
    cursor = 0.0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        adv = pos.x_advance * k
        mid = cursor + adv / 2
        a = (mid - total / 2) / r                       # radians along the arc
        phi = math.pi - a if bottom else a              # clockwise from 12 o'clock
        px, py = cx + r * math.sin(phi), cy - r * math.cos(phi)
        rot = phi - math.pi if bottom else phi
        ox = pos.x_offset * k - adv / 2
        t = Transform().translate(px, py).rotate(rot).translate(ox, -pos.y_offset * k).scale(k, -k)
        glyphs[order[info.codepoint]].draw(TransformPen(pen, tuple(t)))
        cursor += adv
    return f'<path fill="{color}" d="{pen.getCommands()}"/>'


def seal(color: str, lang: str = "np") -> tuple[float, float, str]:
    """Round company seal (छाप), mark in the centre.

    np: Nepali name above, English name below.  en: English name above, address below.
    """
    S, c = 200.0, 100.0
    body = (f'<circle cx="{f(c)}" cy="{f(c)}" r="96" fill="none" stroke="{color}" stroke-width="4"/>'
            f'<circle cx="{f(c)}" cy="{f(c)}" r="89" fill="none" stroke="{color}" stroke-width="1.2"/>'
            f'<circle cx="{f(c)}" cy="{f(c)}" r="58" fill="none" stroke="{color}" stroke-width="1.2"/>')
    if lang == "en":
        body += arc_text(COMPANY["name_en"].upper(), LATIN_BOLD, 13, color, c, c, 68)
        body += arc_text(COMPANY["address_en"].upper(), LATIN_BOLD, 12.5, color, c, c, 80, bottom=True)
    else:
        body += arc_text(COMPANY["name_np"], DEVA, 19.5, color, c, c, 66)
        body += arc_text(COMPANY["name_en"].upper(), LATIN_BOLD, 12.5, color, c, c, 80, bottom=True)
    for side in (-1, 1):   # separators between the two arcs
        body += f'<circle cx="{f(c + side * 73.5)}" cy="{f(c + 6)}" r="2.6" fill="{color}"/>'
    sw, sh = size(SYMBOL_BOX)
    k = 80 / sw
    body += symbol(color, c - sw * k * 0.47, c - sh * k / 2, k, "seal-symbol")
    return S, S, body


def build_seal() -> int:
    for lang in ("np", "en"):
        for cname in ("navy", "black"):
            w, h, body = seal(COLORS[cname]["mark"], lang)
            svg = OUT / "seal" / f"amakomaya-official-seal{_sfx(lang)}-{cname}.svg"
            write(svg, svg_doc(w, h, body, f"आमाको माया company seal ({lang}) — {cname}"))
            render(svg, svg.with_suffix(".pdf"), fmt="pdf")
            render(svg, svg.with_suffix(".png"), width=1200)
    return 4


# ── stationery ────────────────────────────────────────────────────────────────

GREY = "#4A5368"
RULE = "#C9CFDA"


def _sfx(lang: str) -> str:
    return "-en" if lang == "en" else ""


def letterhead(lang: str = "np") -> str:
    W, H, M = 210.0, 297.0, 18.0
    c = COMPANY
    rx = W - M
    en = lang == "en"
    head = logo_at("primary" + _sfx(lang), NAVY, M - 2, 11, height=30)[0]
    if en:
        head += tx(c["name_en"], LATIN_BOLD, 4.6, NAVY, rx, 18, "end")
        head += tx(c["address_en"], LATIN, 3.3, GREY, rx, 23.5, "end")
    else:
        head += tx(c["name_np"], DEVA, 4.6, NAVY, rx, 18, "end")
        head += tx(c["address_np"], DEVA, 3.4, GREY, rx, 23.5, "end")
    for i, s in enumerate((f"Tel. {c['phone']}", c["email"], c["website"])):
        head += tx(s, LATIN, 3.3, GREY, rx, 28.3 + i * 4.6, "end")
    head += f'<rect x="{f(M)}" y="44" width="{f(W - 2 * M)}" height="0.7" fill="{NAVY}"/>'
    # reference fields used on official correspondence in Nepal
    if en:
        labels = (("Ref. No.:", M, 54, 18), ("Dispatch No.:", M, 60.5, 23), ("Date:", rx - 30, 54, 10))
        font = LATIN_BOLD
    else:
        labels = (("पत्र संख्या (Ref. No.):", M, 54, 39), ("चलानी नं. (Dispatch No.):", M, 60.5, 45),
                  ("मिति (Date):", rx - 38, 54, 21))
        font = DEVA
    fields = ""
    for label, x, y, lw in labels:
        fields += tx(label, font, 3.6, NAVY, x, y)
        x1 = rx if x > W / 2 else M + 80
        fields += f'<rect x="{f(x + lw)}" y="{f(y + 0.8)}" width="{f(x1 - x - lw)}" height="0.25" fill="{RULE}"/>'
    foot_y = H - 16
    foot = f'<rect x="{f(M)}" y="{f(foot_y - 7)}" width="{f(W - 2 * M)}" height="0.35" fill="{RULE}"/>'
    foot += (tx(c["name_en"], LATIN_BOLD, 3.4, NAVY, M, foot_y) if en
             else tx(c["name_np"], DEVA, 3.6, NAVY, M, foot_y))
    foot += tx(f"Reg. No. {c['registration_no']}   ·   PAN/VAT {c['pan_vat']}",
               LATIN, 3, GREY, rx, foot_y, "end")
    foot += f'<rect x="0" y="{f(H - 4)}" width="{f(W)}" height="4" fill="{NAVY}"/>'
    return mm_doc(W, H, head + fields + foot, f"{c['name_en']} — letterhead A4 ({lang})")


def business_card(lang: str = "np") -> tuple[str, str]:
    W, H = 90.0, 55.0
    c = COMPANY
    front = f'<rect width="{f(W)}" height="{f(H)}" fill="{WHITE}"/>'
    front += logo_at("primary" + _sfx(lang), NAVY, 5, 4, height=17)[0]
    front += tx("[Full Name]", LATIN_BOLD, 4.4, NAVY, 7, 29)
    front += (tx("[Designation]", LATIN_BOLD, 2.9, GREY, 7, 33.6) if lang == "en"
              else tx("[Designation]  ·  [पद]", DEVA, 2.9, GREY, 7, 33.6))
    front += f'<rect x="7" y="37" width="14" height="0.5" fill="{NAVY}"/>'
    for i, s in enumerate([c["phone"], c["email"], c["website"], c["address_en"]]):
        front += tx(s, LATIN, 2.6, GREY, 7, 42 + i * 3.6)
    back = f'<rect width="{f(W)}" height="{f(H)}" fill="{NAVY}"/>'
    back += logo_at("vertical" + _sfx(lang), WHITE, W / 2, 9, height=37, anchor="middle")[0]
    return (mm_doc(W, H, front, f"{c['name_en']} — business card front ({lang})"),
            mm_doc(W, H, back, f"{c['name_en']} — business card back ({lang})"))


def envelope(lang: str = "np") -> str:
    W, H = 220.0, 110.0
    c = COMPANY
    body = f'<rect width="{f(W)}" height="{f(H)}" fill="{WHITE}"/>'
    body += logo_at("primary" + _sfx(lang), NAVY, 10, 8, height=24)[0]
    if lang == "en":
        body += tx(c["name_en"], LATIN_BOLD, 3.4, NAVY, 14, 40)
        body += tx(c["address_en"], LATIN, 2.8, GREY, 14, 44.5)
    else:
        body += tx(c["name_np"], DEVA, 3.6, NAVY, 14, 40)
        body += tx(c["address_np"], DEVA, 3, GREY, 14, 44.5)
    body += tx(f"{c['phone']}  ·  {c['email']}  ·  {c['website']}", LATIN, 2.8, GREY, 14, 48.5)
    body += f'<rect x="0" y="{f(H - 3)}" width="{f(W)}" height="3" fill="{NAVY}"/>'
    return mm_doc(W, H, body, f"{c['name_en']} — DL envelope ({lang})")


def email_signature() -> str:
    c = {k: escape(v) for k, v in COMPANY.items()}
    return f"""<!-- आमाको माया email signature. Host the logo PNG on the company website and
     replace src with its absolute https URL before pasting into the mail client. -->
<table cellpadding="0" cellspacing="0" border="0" style="font-family:Mukta,Arial,sans-serif;color:#1A1F33;font-size:13px;line-height:1.45">
  <tr>
    <td style="padding-right:16px;border-right:2px solid {NAVY};vertical-align:middle">
      <img src="../logo/png/amakomaya-official-primary-navy-1000.png" width="170" alt="{c['name_np']}" style="display:block">
    </td>
    <td style="padding-left:16px;vertical-align:middle">
      <div style="font-size:15px;font-weight:700;color:{NAVY}">[Full Name]</div>
      <div style="color:#4A5368">[Designation] · {c['name_en']}</div>
      <div style="margin-top:6px;color:#4A5368">{c['phone']} · <a href="mailto:{c['email']}" style="color:{NAVY};text-decoration:none">{c['email']}</a></div>
      <div><a href="https://{c['website'].removeprefix('www.')}" style="color:{NAVY};text-decoration:none">{c['website']}</a></div>
    </td>
  </tr>
</table>
"""


def build_stationery() -> int:
    st = OUT / "stationery"
    docs = {}
    for lang in ("np", "en"):
        s = _sfx(lang)
        front, back = business_card(lang)
        docs |= {f"letterhead-a4{s}": (letterhead(lang), 1240), f"envelope-dl{s}": (envelope(lang), 1300),
                 f"business-card-front{s}": (front, 1063), f"business-card-back{s}": (back, 1063)}
    for name, (svg_text, pw) in docs.items():
        svg = st / f"amakomaya-official-{name}.svg"
        write(svg, svg_text)
        export_doc(svg, pw)
    write(st / "amakomaya-official-email-signature.html", email_signature())
    return len(docs) + 1


# ── logo sheet ────────────────────────────────────────────────────────────────

def logo_sheet() -> str:
    W, H, M = 297.0, 210.0, 16.0
    body = f'<rect width="{f(W)}" height="{f(H)}" fill="{WHITE}"/>'
    body += tx("आमाको माया — आधिकारिक लोगो", DEVA, 8, NAVY, M, 22)
    body += tx("Official logo sheet · vector master traced from the approved artwork · "
               "do not redraw, retype, recolour or stretch", LATIN, 3.6, GREY, M, 29)
    gw = W - 2 * M
    # large primary across two thirds, vertical and symbol stacked on the right
    cells = [("primary", "Primary", M, 38, gw * 2 / 3 - 4, 96),
             ("vertical", "Vertical", M + gw * 2 / 3 + 2, 38, gw / 3 - 2, 96),
             ("symbol", "Symbol", M, 140, gw / 3 - 4, 50)]
    for layout, label, x, y, cw, ch in cells:
        body += f'<rect x="{f(x)}" y="{f(y)}" width="{f(cw)}" height="{f(ch)}" rx="2" fill="#F4F6FA"/>'
        w, h, lb = LAYOUTS[layout][0](NAVY)
        k = min((cw - 16) / w, (ch - 18) / h)
        body += (f'<g transform="translate({f(x + cw / 2 - w * k / 2)} {f(y + (ch - 8) / 2 - h * k / 2)}) '
                 f'scale({f(k)})">{lb}</g>')
        body += tx(label, LATIN_BOLD, 3.2, GREY, x + 5, y + ch - 4)
    # colour versions
    x0, cw = M + gw / 3, gw * 2 / 3
    for j, (bg, fg, label) in enumerate(((NAVY, WHITE, f"White on navy {NAVY}"),
                                         (WHITE, BLACK, "Monochrome black"),
                                         (BLACK, WHITE, "White on dark"))):
        x = x0 + j * cw / 3
        stroke = f' stroke="{RULE}" stroke-width="0.3"' if bg == WHITE else ""
        body += f'<rect x="{f(x + 2)}" y="140" width="{f(cw / 3 - 4)}" height="50" rx="2" fill="{bg}"{stroke}/>'
        body += logo_at("primary", fg, x + cw / 6, 147, width=cw / 3 - 12, anchor="middle")[0]
        body += tx(label, LATIN, 2.6, fg, x + 6, 186)
    body += tx("Clear space: keep one mother's-head diameter (the large dot) free on every side.  "
               "Minimum size: primary 35 mm / 140 px wide · symbol 10 mm / 40 px wide.",
               LATIN, 3, GREY, M, H - 9)
    return mm_doc(W, H, body, "आमाको माया official logo sheet")


def build_sheet() -> int:
    svg = OUT / "guidelines" / "amakomaya-official-logo-sheet.svg"
    write(svg, logo_sheet())
    export_doc(svg, 2000)
    return 1


def main():
    n = build_logos()
    n += build_seal()
    n += build_stationery()
    n += build_sheet()
    print(f"official: {n} documents -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
