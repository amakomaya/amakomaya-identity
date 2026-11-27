"""Shared brand geometry, colors and SVG helpers.

The Amakomaya symbol ("Two Peaks") is drawn on a 64-unit grid:
  * the outer peak — the mother, the Himalaya, the letter A — in Ama Navy
  * the inner peak — the child she shelters — in Maya Rose
Both strokes are 7 units wide with round caps and joins. The inner leg runs
parallel to the outer leg so the two peaks read as one embrace.
"""
from __future__ import annotations

import json
from html import escape
from pathlib import Path

from .textpath import outline

ROOT = Path(__file__).resolve().parents[2]
TOKENS = json.loads((ROOT / "tokens/tokens.json").read_text())


def c(path: str) -> str:
    """Resolve a token path such as 'brand.navy' or 'navy.50' to hex."""
    node = TOKENS["color"]
    for part in path.split("."):
        node = node[part]
    return node["$value"]


NAVY = c("brand.navy")
ROSE = c("brand.rose")
TEAL = c("brand.teal")
MARIGOLD = c("brand.marigold")
SKY = c("brand.sky")
CLAY = c("brand.clay")
BLUSH = c("extended.blush")
CREAM = c("extended.cream")
INK = c("extended.ink")
DEEP = c("extended.deep")
WHITE = "#FFFFFF"
BLACK = "#000000"

# ---- symbol geometry (64-unit grid) ----
STROKE = 7.0
OUTER = "M10 55L27.6 14.4Q32 4.25 36.4 14.4L54 55"
INNER = "M23.4 55L28.4 43.47Q32 35.16 35.6 43.47L40.6 55"
# visual bounds including round caps
SYM_BOX = (6.5, 5.83, 57.5, 58.5)  # x0, y0, x1, y1
SYM_W = SYM_BOX[2] - SYM_BOX[0]
SYM_H = SYM_BOX[3] - SYM_BOX[1]

# Wordmark
WORD = "amakomaya"
WORD_FONT = "mukta/Mukta-Bold.ttf"
NEPALI = "आमाको माया"
NEPALI_FONT = "mukta/Mukta-SemiBold.ttf"

# Color variants: outer, inner, wordmark, nepali, background (for previews)
VARIANTS = {
    "color": dict(outer=NAVY, inner=ROSE, word=NAVY, nepali=ROSE, bg=WHITE,
                  label="Full color", use="Default on white or light backgrounds."),
    "reversed": dict(outer=WHITE, inner=BLUSH, word=WHITE, nepali=BLUSH, bg=NAVY,
                     label="Reversed", use="On Ama Navy and other dark brand backgrounds."),
    "navy": dict(outer=NAVY, inner=NAVY, word=NAVY, nepali=NAVY, bg=WHITE,
                 label="Monochrome navy", use="Single-color print, embossing, partner lock-ups."),
    "black": dict(outer=BLACK, inner=BLACK, word=BLACK, nepali=BLACK, bg=WHITE,
                  label="Monochrome black", use="Black-only print, newspaper, stamps."),
    "white": dict(outer=WHITE, inner=WHITE, word=WHITE, nepali=WHITE, bg=INK,
                  label="Monochrome white", use="On photography or any dark single-color background."),
}


def fmt(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def symbol_group(outer: str, inner: str, transform: str = "", ident: bool = True) -> str:
    t = f' transform="{transform}"' if transform else ""
    i_outer = ' id="peak-outer"' if ident else ""
    i_inner = ' id="peak-inner"' if ident else ""
    return (f'<g{t} fill="none" stroke-width="{fmt(STROKE)}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path{i_outer} d="{OUTER}" stroke="{outer}"/>'
            f'<path{i_inner} d="{INNER}" stroke="{inner}"/></g>')


def place_symbol(x: float, y: float, height: float, outer: str, inner: str) -> str:
    """Symbol whose visual box starts at (x, y) and is ``height`` tall."""
    s = height / SYM_H
    return symbol_group(outer, inner, f"translate({fmt(x)} {fmt(y)}) scale({s:.5f}) "
                                      f"translate({fmt(-SYM_BOX[0])} {fmt(-SYM_BOX[1])})", ident=False)


def svg_doc(w: float, h: float, body: str, title: str, desc: str = "",
            width: str | None = None, height: str | None = None) -> str:
    title, desc = escape(title, quote=True), escape(desc, quote=False)
    d = f"<desc>{desc}</desc>" if desc else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {fmt(w)} {fmt(h)}" '
            f'width="{width or fmt(w)}" height="{height or fmt(h)}" role="img" aria-label="{title}">'
            f"<title>{title}</title>{d}{body}</svg>\n")


# ---- lockup layout (in symbol units; symbol drawn on its native 64-grid) ----
WORD_SIZE = 40.0          # wordmark font size relative to the 64-grid symbol
WORD_SIZE_V = 31.0        # vertical lockups
WORD_TRACK = -0.01
GAP_H = 12.0              # symbol → wordmark gap (horizontal lockup)
BASELINE = 55.0           # wordmark baseline aligned with the leg ends
NEPALI_SIZE = 21.0
BI_WORD_SIZE = 36.0       # bilingual lockup wordmark
BI_GAP = 3.5              # wordmark baseline → top of Nepali line


def wordmark(color: str, x: float, y: float, size: float = WORD_SIZE):
    o = outline(WORD, WORD_FONT, size, tracking=WORD_TRACK, x=x, y=y)
    return o, f'<path id="wordmark" d="{o.d}" fill="{color}"/>'


def nepali_mark(color: str, x: float, y: float, size: float = NEPALI_SIZE):
    o = outline(NEPALI, NEPALI_FONT, size, x=x, y=y)
    return o, f'<path id="wordmark-ne" d="{o.d}" fill="{color}"/>'


def lockup(layout: str, v: dict, symbol_ids: bool = True):
    """Return (width, height, svg-body) for a lockup, tight-cropped with a hairline margin."""
    pad = 1.0
    if layout == "symbol":
        x0, y0, _, _ = SYM_BOX
        body = symbol_group(v["outer"], v["inner"], f"translate({fmt(pad - x0)} {fmt(pad - y0)})", symbol_ids)
        return SYM_W + 2 * pad, SYM_H + 2 * pad, body

    sym = symbol_group(v["outer"], v["inner"], ident=symbol_ids)
    if layout in ("primary", "secondary"):
        wx = SYM_BOX[2] + GAP_H
        if layout == "primary":
            wo, wbody = wordmark(v["word"], wx, BASELINE)
            parts = [sym, wbody]
            top, bottom, right = min(SYM_BOX[1], wo.y_min), max(SYM_BOX[3], wo.y_max), wo.x_max
        else:
            probe, _ = wordmark(v["word"], 0, 0, BI_WORD_SIZE)
            base = SYM_BOX[1] - probe.y_min  # ascender of 'k' level with the apex
            wo, wbody = wordmark(v["word"], wx, base, BI_WORD_SIZE)
            nprobe, _ = nepali_mark(v["nepali"], 0, 0, 10.0)
            avail = SYM_BOX[3] - (base + BI_GAP)
            nsize = 10.0 * avail / (nprobe.y_max - nprobe.y_min)
            nprobe, _ = nepali_mark(v["nepali"], 0, 0, nsize)
            no, nbody = nepali_mark(v["nepali"], wx + 1.0, base + BI_GAP - nprobe.y_min, nsize)
            parts = [sym, wbody, nbody]
            top, bottom = min(SYM_BOX[1], wo.y_min), max(SYM_BOX[3], no.y_max)
            right = max(wo.x_max, no.x_max)
        left = SYM_BOX[0]
        body = f'<g transform="translate({fmt(pad - left)} {fmt(pad - top)})">' + "".join(parts) + "</g>"
        return right - left + 2 * pad, bottom - top + 2 * pad, body

    if layout in ("vertical", "vertical-bilingual"):
        cx = 32.0
        probe, _ = wordmark(v["word"], 0, 0, WORD_SIZE_V)
        wy = SYM_BOX[3] + 10.0 - probe.y_min
        wo, wbody = wordmark(v["word"], cx - (probe.x_max + probe.x_min) / 2, wy, WORD_SIZE_V)
        parts = [sym, wbody]
        left, right, bottom = min(SYM_BOX[0], wo.x_min), max(SYM_BOX[2], wo.x_max), wo.y_max
        if layout == "vertical-bilingual":
            nprobe, _ = nepali_mark(v["nepali"], 0, 0, NEPALI_SIZE * 0.85)
            ny = wy + 5.0 - nprobe.y_min
            no, nbody = nepali_mark(v["nepali"], cx - (nprobe.x_max + nprobe.x_min) / 2, ny, NEPALI_SIZE * 0.85)
            parts.append(nbody)
            left, right, bottom = min(left, no.x_min), max(right, no.x_max), no.y_max
        top = SYM_BOX[1]
        body = f'<g transform="translate({fmt(pad - left)} {fmt(pad - top)})">' + "".join(parts) + "</g>"
        return right - left + 2 * pad, bottom - top + 2 * pad, body

    raise ValueError(layout)
