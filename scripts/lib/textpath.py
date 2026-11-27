"""Convert shaped text into SVG path data.

Logos must never depend on installed fonts, so every wordmark is outlined.
HarfBuzz handles shaping (required for Devanagari conjuncts and matras) and
fontTools draws each glyph outline into SVG path commands.
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[2]
FONTS = ROOT / "fonts"


@lru_cache(maxsize=None)
def _load(font_file: str):
    path = FONTS / font_file
    data = path.read_bytes()
    face = hb.Face(data)
    return TTFont(str(path)), face


@dataclass
class Outline:
    d: str
    width: float  # advance width in output units
    x_min: float
    y_min: float  # SVG coordinates (y down), relative to the given origin
    x_max: float
    y_max: float
    x_height: float  # output units
    cap_height: float


def _num(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def outline(text: str, font_file: str, size: float, tracking: float = 0.0,
            x: float = 0.0, y: float = 0.0) -> Outline:
    """Shape ``text`` and return a single SVG path with baseline at (x, y).

    ``size`` is the font size in output units, ``tracking`` is extra spacing
    per glyph in em (e.g. -0.01).
    """
    tt, face = _load(font_file)
    upem = tt["head"].unitsPerEm
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})

    glyph_set = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    scale = size / upem
    pen = SVGPathPen(glyph_set, ntos=_num)
    bounds = BoundsPen(glyph_set)
    cursor = 0.0
    n = len(buf.glyph_infos)
    for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        name = order[info.codepoint]
        gx = cursor + pos.x_offset
        gy = pos.y_offset
        # font units (y up) -> output units (y down)
        t = (scale, 0, 0, -scale, x + gx * scale, y - gy * scale)
        glyph_set[name].draw(TransformPen(pen, t))
        glyph_set[name].draw(TransformPen(bounds, t))
        cursor += pos.x_advance
        if i < n - 1 and pos.x_advance:
            cursor += tracking * upem
    os2 = tt["OS/2"]
    xb = bounds.bounds or (x, y, x, y)
    return Outline(
        d=pen.getCommands(),
        width=cursor * scale,
        x_min=xb[0], y_min=xb[1], x_max=xb[2], y_max=xb[3],
        x_height=getattr(os2, "sxHeight", 0) * scale,
        cap_height=getattr(os2, "sCapHeight", 0) * scale,
    )
