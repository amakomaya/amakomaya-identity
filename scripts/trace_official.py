#!/usr/bin/env python3
"""Trace the final official logo artwork into the vector master.

Input   official/original/amakomaya-official-logo-final.png   (company-approved design)
Output  official/logo/source/amakomaya-official-master.svg    editable vector master
        official/logo/source/master.json                       path data read by build_official.py

The artwork is clean and anti-aliased, so the 50 % ink contour is extracted at
sub-pixel accuracy and written as smooth cubic Béziers. Coordinates stay in the
artwork's pixel space. Run once whenever the approved artwork changes; the
build does not re-trace.

Requires numpy, scipy, Pillow and matplotlib.
Run: python3 scripts/trace_official.py
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
import numpy as np
from PIL import Image
from scipy import ndimage as nd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "official" / "original" / "amakomaya-official-logo-final.png"
OUT = ROOT / "official" / "logo" / "source"

UP = 2            # contour on a 2× bicubic upsample for smoother sub-pixel edges
STEP = 2.2        # resample contours every STEP artwork pixels
MIN_AREA = 30     # ignore stray specks (px²)
# The wordmark is everything right of the heart and above the crescent's tail.
TEXT_X, TEXT_Y = 585, 430


def f(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


def ink(path: Path) -> np.ndarray:
    im = Image.open(path).convert("RGBA")
    flat = Image.new("RGBA", im.size, "white")
    flat.alpha_composite(im)
    return 1.0 - np.asarray(flat.convert("L"), dtype=np.float32) / 255.0


def resample(poly: np.ndarray) -> np.ndarray:
    """Closed polyline resampled at even arc-length spacing."""
    closed = np.vstack([poly, poly[:1]])
    seg = np.hypot(*np.diff(closed, axis=0).T)
    arc = np.r_[0, np.cumsum(seg)]
    n = max(8, int(arc[-1] / STEP))
    t = np.linspace(0, arc[-1], n, endpoint=False)
    return np.c_[np.interp(t, arc, closed[:, 0]), np.interp(t, arc, closed[:, 1])]


def bezier(pts: np.ndarray) -> str:
    """Closed Catmull-Rom spline through ``pts`` as cubic Bézier path data."""
    n = len(pts)
    d = [f"M{f(pts[0][0])} {f(pts[0][1])}"]
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1, c2 = p1 + (p2 - p0) / 6, p2 - (p3 - p1) / 6
        d.append(f"C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}")
    return "".join(d) + "Z"


def _area(poly: np.ndarray) -> float:
    x, y = poly[:, 0], poly[:, 1]
    return 0.5 * float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def trace(g: np.ndarray, mask: np.ndarray) -> tuple[str, list[float]]:
    part = np.where(nd.binary_dilation(mask, iterations=3), g, 0.0)
    h, w = part.shape
    up = np.asarray(Image.fromarray((part * 255).astype(np.uint8))
                    .resize((w * UP, h * UP), Image.BICUBIC), dtype=np.float32) / 255
    fig = plt.figure()
    cs = plt.contour(up, levels=[0.5])
    plt.close(fig)
    d, pts_all = [], []
    for p in cs.get_paths():
        for poly in p.to_polygons(closed_only=False):
            poly = poly / UP
            if len(poly) < 6 or abs(_area(poly)) < 4:
                continue
            pts = resample(poly)
            pts_all.append(pts)
            d.append(bezier(pts))
    allp = np.vstack(pts_all)
    box = [float(allp[:, 0].min()), float(allp[:, 1].min()),
           float(allp[:, 0].max()), float(allp[:, 1].max())]
    return "".join(d), [round(v, 2) for v in box]


def main():
    g = ink(SOURCE)
    lab, n = nd.label(g > 0.5)
    symbol = np.zeros(g.shape, bool)
    word = np.zeros(g.shape, bool)
    for i, sl in enumerate(nd.find_objects(lab), 1):
        comp = lab == i
        if comp.sum() < MIN_AREA:
            continue
        is_text = sl[1].start >= TEXT_X and sl[0].stop <= TEXT_Y
        (word if is_text else symbol)[comp] = True
    out = {}
    for name, mask in (("symbol", symbol), ("wordmark", word)):
        d, box = trace(g, mask)
        out[name] = {"d": d, "bbox": box}
    out["canvas"] = [g.shape[1], g.shape[0]]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "master.json").write_text(json.dumps(out, ensure_ascii=False))
    w, h = out["canvas"]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
           f'<title>आमाको माया — vector master (traced from the approved artwork)</title>'
           f'<path id="symbol" fill="#000" fill-rule="evenodd" d="{out["symbol"]["d"]}"/>'
           f'<path id="wordmark" fill="#000" fill-rule="evenodd" d="{out["wordmark"]["d"]}"/>'
           f'</svg>\n')
    (OUT / "amakomaya-official-master.svg").write_text(svg)
    print(f"traced symbol {out['symbol']['bbox']} and wordmark {out['wordmark']['bbox']}")


if __name__ == "__main__":
    main()
