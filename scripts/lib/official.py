"""The official आमाको माया logo as vector data.

Source of truth: official/original/amakomaya-official-logo-final.png, the
company-approved artwork. scripts/trace_official.py traces it into
official/logo/source/master.json; this module only reads that file, so the mark
and its hand-drawn lettering are never redrawn or retyped.

Coordinates are the artwork's pixels. The mark: the mother's head (large dot)
and sheltering arm (crescent with a long tail) around her child's head (small
dot) and heart. The wordmark: आमाको माया / एप्स प्रा. लि.
"""
from __future__ import annotations

import json
from pathlib import Path

from .textpath import outline

ROOT = Path(__file__).resolve().parents[2]
MASTER = json.loads((ROOT / "official" / "logo" / "source" / "master.json").read_text())

SYMBOL_D = MASTER["symbol"]["d"]
SYMBOL_BOX = tuple(MASTER["symbol"]["bbox"])        # x0, y0, x1, y1
WORDMARK_D = MASTER["wordmark"]["d"]
WORDMARK_BOX = tuple(MASTER["wordmark"]["bbox"])
HEAD_DIAMETER = 99.0                                 # mother's head, measured: unit of clear space


def f(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def _place(d: str, box, color: str, x: float, y: float, scale: float, ident: str) -> str:
    tr = f"translate({f(x)} {f(y)}) scale({f(scale)}) translate({f(-box[0])} {f(-box[1])})"
    return f'<path id="{ident}" fill="{color}" fill-rule="evenodd" transform="{tr}" d="{d}"/>'


def symbol(color: str, x: float = 0.0, y: float = 0.0, scale: float = 1.0,
           ident: str = "symbol") -> str:
    """The mark with its bounding box's top-left corner at (x, y)."""
    return _place(SYMBOL_D, SYMBOL_BOX, color, x, y, scale, ident)


def wordmark(color: str, x: float = 0.0, y: float = 0.0, scale: float = 1.0,
             ident: str = "wordmark") -> str:
    """The lettering with its bounding box's top-left corner at (x, y)."""
    return _place(WORDMARK_D, WORDMARK_BOX, color, x, y, scale, ident)


def size(box, scale: float = 1.0) -> tuple[float, float]:
    return (box[2] - box[0]) * scale, (box[3] - box[1]) * scale


def text(s: str, font: str, size_: float, color: str, x: float, y: float,
         ident: str = "", tracking: float = 0.0):
    """Outlined text with its baseline at (x, y). Returns (svg, Outline)."""
    o = outline(s, font, size_, tracking=tracking, x=x, y=y)
    id_attr = f' id="{ident}"' if ident else ""
    return f'<path{id_attr} fill="{color}" d="{o.d}"/>', o
