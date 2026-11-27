#!/usr/bin/env python3
"""Build Amakomaya graphic elements: patterns, supergraphics, shapes, maps, charts.

Outputs:
  graphics/patterns/*.svg     full-bleed pattern panels + repeatable tiles
  graphics/shapes/*.svg       nested-peak supergraphics, peak frame, seed shapes, ridges
  graphics/maps/*.svg         Nepal outline, provinces, dotted map, choropleth example
  graphics/maps/data/nepal-provinces.geojson   simplified, renamed, attributed
  graphics/dataviz/*.svg      chart style references (sample data, clearly labelled)
  graphics/**/png/*.png       raster previews

Map source: geoBoundaries gbOpen NPL ADM1 (Survey Department of Nepal, OCHA FISS),
CC BY 3.0 IGO. Pass the downloaded GeoJSON with --geojson on first run; the
simplified copy in graphics/maps/data is used afterwards.
Run: python3 scripts/build_graphics.py [--geojson path]
"""
from __future__ import annotations

import argparse
import json
import math
import random
import subprocess
from pathlib import Path

from lib.brand import (BLUSH, CLAY, CREAM, INK, MARIGOLD, NAVY, ROSE, SKY, TEAL, WHITE, c, fmt, svg_doc)

ROOT = Path(__file__).resolve().parents[1]
G = ROOT / "graphics"
FONT = "Mukta, 'Noto Sans Devanagari', sans-serif"
UI_FONT = "Inter, Mukta, sans-serif"
DV = [c(f"dataviz.categorical.{i}") for i in range(1, 7)]


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def png(svg: Path, width: int):
    out = svg.parent / "png" / (svg.stem + ".png")
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["rsvg-convert", "-w", str(width), str(svg), "-o", str(out)], check=True)


def peak(x: float, base: float, half: float, height: float, r: float = 0.2) -> str:
    """Open peak path with a rounded apex. ``r`` = share of the leg used for the curve."""
    ax, ay = x, base - height
    lx, rx = x - half, x + half
    sx = lx + (ax - lx) * (1 - r)
    sy = base + (ay - base) * (1 - r)
    ex = rx + (ax - rx) * (1 - r)
    return (f"M{fmt(lx)} {fmt(base)}L{fmt(sx)} {fmt(sy)}Q{fmt(ax)} {fmt(ay)} "
            f"{fmt(ex)} {fmt(sy)}L{fmt(rx)} {fmt(base)}")


# ---------------------------------------------------------------- patterns
def pattern_weave(bg: str, colors: list[str], name: str, title: str):
    """Himal weave: rows of small peaks, alternate rows offset — a nod to Dhaka textile."""
    W, H, cw, rh = 1200, 800, 48, 40
    rnd = random.Random(7)
    paths = []
    for row in range(-1, H // rh + 2):
        off = (cw / 2) if row % 2 else 0
        for col in range(-1, W // cw + 2):
            x = col * cw + off
            base = row * rh + rh
            color = colors[0] if rnd.random() > 0.12 else colors[1 + rnd.randrange(len(colors) - 1)]
            paths.append(f'<path d="{peak(x, base, 13, 18)}" stroke="{color}"/>')
    body = (f'<rect width="{W}" height="{H}" fill="{bg}"/>'
            f'<g fill="none" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">{"".join(paths)}</g>')
    p = G / "patterns" / f"{name}.svg"
    write(p, svg_doc(W, H, body, title, "Rows of small peaks, alternate rows offset by half a step."))
    png(p, 1200)
    tile = (f'<rect width="48" height="80" fill="{bg}"/><g fill="none" stroke="{colors[0]}" stroke-width="4.5" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{peak(24, 40, 13, 18)}"/>'
            f'<path d="{peak(0, 80, 13, 18)}"/><path d="{peak(48, 80, 13, 18)}"/></g>')
    write(G / "patterns" / f"{name}-tile.svg", svg_doc(48, 80, tile, f"{title} tile"))


def pattern_dhaka():
    """Dhaka grid: diamonds with a peak motif in brand colors. Celebration use only."""
    W, H, s = 1200, 800, 40
    body = [f'<rect width="{W}" height="{H}" fill="{CREAM}"/>']
    for r in range(H // s + 1):
        for k in range(W // s + 1):
            x, y = k * s, r * s
            if (k + r) % 2:
                continue  # checkerboard: every other diamond stays cream
            band = (r // 2) % 4
            col = [NAVY, ROSE, NAVY, TEAL][band]
            if (k * 7 + r * 3) % 11 == 0:
                col = MARIGOLD
            body.append(f'<path d="M{x} {y + s / 2}L{x + s / 2} {y}L{x + s} {y + s / 2}L{x + s / 2} {y + s}Z" fill="{col}"/>')
            body.append(f'<path d="M{x + s * 0.32} {y + s * 0.6}L{x + s / 2} {y + s * 0.38}L{x + s * 0.68} {y + s * 0.6}" '
                        f'fill="none" stroke="{CREAM}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>')
    p = G / "patterns" / "pattern-dhaka.svg"
    write(p, svg_doc(W, H, "".join(body), "Dhaka grid pattern",
                     "Diamond grid inspired by Palpali Dhaka weaving. Celebration, events and certificates only."))
    png(p, 1200)


def pattern_network(bg: str, line: str, dots: list[str], name: str, title: str):
    """Community network: deterministic points joined to their nearest neighbours by soft arcs."""
    W, H = 1200, 800
    rnd = random.Random(42)
    pts = []
    gx, gy = 11, 8
    for i in range(gx):
        for j in range(gy):
            pts.append(((i + 0.5 + rnd.uniform(-0.38, 0.38)) * W / gx, (j + 0.5 + rnd.uniform(-0.38, 0.38)) * H / gy))
    edges = set()
    for a, p in enumerate(pts):
        near = sorted(range(len(pts)), key=lambda b: (pts[b][0] - p[0]) ** 2 + (pts[b][1] - p[1]) ** 2)[1:4]
        for b in near:
            edges.add(tuple(sorted((a, b))))
    lines = []
    for a, b in sorted(edges):
        (x1, y1), (x2, y2) = pts[a], pts[b]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        nx, ny = -(y2 - y1) * 0.18, (x2 - x1) * 0.18
        lines.append(f'<path d="M{fmt(x1)} {fmt(y1)}Q{fmt(mx + nx)} {fmt(my + ny)} {fmt(x2)} {fmt(y2)}"/>')
    circles = []
    for i, (x, y) in enumerate(pts):
        r = 5 + (i * 7 % 5)
        col = dots[0] if i % 5 else dots[1 + (i // 5) % (len(dots) - 1)]
        circles.append(f'<circle cx="{fmt(x)}" cy="{fmt(y)}" r="{r}" fill="{col}"/>')
    body = (f'<rect width="{W}" height="{H}" fill="{bg}"/>'
            f'<g fill="none" stroke="{line}" stroke-width="2" stroke-linecap="round">{"".join(lines)}</g>'
            f'<g>{"".join(circles)}</g>')
    p = G / "patterns" / f"{name}.svg"
    write(p, svg_doc(W, H, body, title, "People and places connected by care: dots joined to their nearest neighbours."))
    png(p, 1200)


# ---------------------------------------------------------------- shapes
def nested_peaks(name: str, bg: str | None, colors: list[str], title: str, W=1200, H=800, n=7, sw=26):
    """Supergraphic: the symbol's nesting extended outward — concentric peaks from one baseline."""
    cx, base = W * 0.5, H + sw
    paths = []
    for i in range(n):
        half = 70 + i * 92
        height = half / 0.4335
        paths.append(f'<path d="{peak(cx, base, half, height, 0.12)}" stroke="{colors[i % len(colors)]}"/>')
    rect = f'<rect width="{W}" height="{H}" fill="{bg}"/>' if bg else ""
    body = (rect + f'<g fill="none" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(reversed(paths)) + "</g>")
    p = G / "shapes" / f"{name}.svg"
    write(p, svg_doc(W, H, body, title, "Concentric peaks — the symbol's embrace extended outward. Crop freely."))
    png(p, 1200)


def peak_frame():
    """Image frame/mask in the shape of the outer peak (filled)."""
    W, H = 800, 900
    d = "M60 860L330 140Q400 -12 470 140L740 860Z"
    body = (f'<defs><clipPath id="peak-clip"><path d="{d}"/></clipPath></defs>'
            f'<path d="{d}" fill="{c("navy.100")}"/>'
            f'<g clip-path="url(#peak-clip)"><circle cx="400" cy="760" r="300" fill="{c("rose.100")}"/>'
            f'<path d="{peak(400, 900, 180, 415, 0.2)}" fill="none" stroke="{ROSE}" stroke-width="44" stroke-linecap="round"/></g>')
    p = G / "shapes" / "peak-frame.svg"
    write(p, svg_doc(W, H, body, "Peak frame",
                     "Use the clipPath #peak-clip to mask photography in the shape of the outer peak."))
    png(p, 600)


def seeds():
    """Organic 'seed' shapes — soft, asymmetric forms for backgrounds and callouts."""
    shapes = {
        "seed-1": ("M210 30C320 30 390 120 380 230C370 340 280 390 180 380C80 370 20 300 30 200C40 100 100 30 210 30Z", ROSE),
        "seed-2": ("M160 20C270 10 380 70 390 180C400 290 320 390 200 390C90 390 20 320 20 220C20 120 60 30 160 20Z", TEAL),
        "seed-3": ("M200 20C300 40 390 110 380 210C370 330 300 390 190 380C70 370 10 290 30 180C50 80 110 0 200 20Z", MARIGOLD),
        "seed-4": ("M230 25C330 45 385 140 370 240C355 340 260 395 160 375C60 355 15 260 35 170C55 80 140 5 230 25Z", SKY),
    }
    tiles = []
    for i, (name, (d, col)) in enumerate(shapes.items()):
        write(G / "shapes" / f"{name}.svg", svg_doc(410, 410, f'<path d="{d}" fill="{col}"/>', f"Organic shape {i + 1}"))
        tiles.append(f'<g transform="translate({i * 430} 0)"><path d="{d}" fill="{col}"/></g>')
    p = G / "shapes" / "seed-set.svg"
    write(p, svg_doc(1710, 410, "".join(tiles), "Organic seed shapes"))
    png(p, 1200)


def ridges(name: str, bg: str, colors: list[str], title: str):
    """Himalayan ridge contours: layered lines built from summed sines (deterministic)."""
    W, H = 1600, 600
    layers = []
    for i in range(9):
        y0 = 140 + i * 48
        amp = 110 - i * 9
        pts = []
        for x in range(0, W + 1, 20):
            t = x / W
            y = (y0 - amp * (0.55 * math.sin(t * 6.1 + i * 0.9) ** 2 + 0.3 * math.sin(t * 13.7 + i * 1.7) ** 2
                             + 0.15 * abs(math.sin(t * 29 + i))))
            pts.append((x, y))
        d = "M" + " L".join(f"{fmt(x)} {fmt(y)}" for x, y in pts)
        layers.append(f'<path d="{d}" stroke="{colors[i % len(colors)]}" stroke-opacity="{1 - i * 0.07:.2f}"/>')
    body = (f'<rect width="{W}" height="{H}" fill="{bg}"/>'
            f'<g fill="none" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">{"".join(layers)}</g>')
    p = G / "shapes" / f"{name}.svg"
    write(p, svg_doc(W, H, body, title, "Layered ridge lines evoking Nepal's hills and mountains."))
    png(p, 1200)


# ---------------------------------------------------------------- maps
NAME_FIX = {"Province 1": "Koshi", "Province 2": "Madhesh"}


def rdp(points, eps):
    if len(points) < 3:
        return points
    (x1, y1), (x2, y2) = points[0], points[-1]
    dx, dy = x2 - x1, y2 - y1
    norm = math.hypot(dx, dy) or 1e-12
    dmax, idx = 0.0, 0
    for i in range(1, len(points) - 1):
        x0, y0 = points[i]
        d = abs(dy * x0 - dx * y0 + x2 * y1 - y2 * x1) / norm
        if d > dmax:
            dmax, idx = d, i
    if dmax > eps:
        return rdp(points[:idx + 1], eps)[:-1] + rdp(points[idx:], eps)
    return [points[0], points[-1]]


def load_provinces(src: Path | None):
    data_path = G / "maps/data/nepal-provinces.geojson"
    if src:
        g = json.loads(src.read_text())
        feats = []
        for f in g["features"]:
            geom = f["geometry"]
            polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
            out = []
            for poly in polys:
                pts = [tuple(p) for p in poly[0]]
                # closed ring: split at the point farthest from the start so RDP has a real chord
                far = max(range(len(pts)), key=lambda i: (pts[i][0] - pts[0][0]) ** 2 + (pts[i][1] - pts[0][1]) ** 2)
                ring = rdp(pts[:far + 1], 0.006)[:-1] + rdp(pts[far:], 0.006)
                if len(ring) > 3:
                    out.append([[[round(x, 4), round(y, 4)] for x, y in ring]])
            name = NAME_FIX.get(f["properties"]["shapeName"], f["properties"]["shapeName"])
            feats.append({"type": "Feature", "properties": {"name": name},
                          "geometry": {"type": "MultiPolygon", "coordinates": out}})
        fc = {"type": "FeatureCollection",
              "attribution": "geoBoundaries gbOpen NPL ADM1 (Survey Department of Nepal, OCHA FISS), CC BY 3.0 IGO. "
                             "Simplified for illustration; not for navigation or official boundary use.",
              "features": feats}
        write(data_path, json.dumps(fc, separators=(",", ":"), ensure_ascii=False) + "\n")
    return json.loads(data_path.read_text())


def build_maps(src: Path | None):
    fc = load_provinces(src)
    rings = [p for f in fc["features"] for poly in f["geometry"]["coordinates"] for p in poly[0]]
    lon0, lon1 = min(p[0] for p in rings), max(p[0] for p in rings)
    lat0, lat1 = min(p[1] for p in rings), max(p[1] for p in rings)
    kx = math.cos(math.radians((lat0 + lat1) / 2))
    W, pad = 1200, 30
    s = (W - 2 * pad) / ((lon1 - lon0) * kx)
    H = round((lat1 - lat0) * s + 2 * pad)

    def proj(lon, lat):
        return pad + (lon - lon0) * kx * s, pad + (lat1 - lat) * s

    paths, polys = {}, {}
    for f in fc["features"]:
        name = f["properties"]["name"]
        polys[name] = [[proj(*p) for p in poly[0]] for poly in f["geometry"]["coordinates"]]
        paths[name] = "".join("M" + "L".join(f"{fmt(x)} {fmt(y)}" for x, y in pl) + "Z" for pl in polys[name])
    credit = "Boundaries: geoBoundaries / Survey Dept. of Nepal, CC BY 3.0 IGO. Simplified."

    def attribution(y):
        return (f'<text x="{W - pad}" y="{y}" text-anchor="end" font-family="{UI_FONT}" font-size="11" '
                f'fill="{c("neutral.500")}">{credit}</text>')

    outline = "".join(f'<path d="{d}"/>' for d in paths.values())
    p = G / "maps" / "nepal-outline.svg"
    write(p, svg_doc(W, H, f'<g fill="{NAVY}" stroke="{NAVY}" stroke-width="1.5" stroke-linejoin="round">{outline}</g>',
                     "Nepal outline", credit))
    png(p, 1200)

    body = [f'<rect width="{W}" height="{H}" fill="{WHITE}"/>']
    for name, d in paths.items():
        body.append(f'<path id="province-{name.lower()}" d="{d}" fill="{c("navy.100")}" '
                    f'stroke="{WHITE}" stroke-width="2.5" stroke-linejoin="round"><title>{name}</title></path>')
    body.append(attribution(H - 8))
    p = G / "maps" / "nepal-provinces.svg"
    write(p, svg_doc(W, H, "".join(body), "Nepal provinces", "Seven provinces; ids province-<name> for styling."))
    png(p, 1200)

    def inside(x, y, poly):
        ins, j = False, len(poly) - 1
        for i in range(len(poly)):
            xi, yi = poly[i]
            xj, yj = poly[j]
            if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-12) + xi:
                ins = not ins
            j = i
        return ins
    step, dots = 15, []
    for y in range(int(pad), int(H - pad) + 1, step):
        for x in range(int(pad), int(W - pad) + 1, step):
            xx = x + (step / 2 if (y // step) % 2 else 0)
            if any(inside(xx, y, poly) for pl in polys.values() for poly in pl):
                dots.append(f'<circle cx="{fmt(xx)}" cy="{y}" r="4.6"/>')
    p = G / "maps" / "nepal-dotted.svg"
    write(p, svg_doc(W, H, f'<g fill="{NAVY}">{"".join(dots)}</g>', "Nepal dotted map",
                     "Every dot a community. Decorative; dot color must not imply data unless labelled."))
    png(p, 1200)
    p = G / "maps" / "nepal-dotted-reversed.svg"
    write(p, svg_doc(W, H, f'<rect width="{W}" height="{H}" fill="{NAVY}"/><g fill="{BLUSH}" fill-opacity="0.85">'
                           f'{"".join(dots)}</g>', "Nepal dotted map on navy"))
    png(p, 1200)

    # choropleth example — sequential teal, sample values, legend + direct labels
    sample = {"Koshi": 72, "Madhesh": 48, "Bagmati": 81, "Gandaki": 77, "Lumbini": 66, "Karnali": 41, "Sudurpaschim": 55}
    seq = [c(f"teal.{s}") for s in ("100", "300", "500", "700", "900")]
    bins = [(0, 45), (45, 55), (55, 65), (65, 75), (75, 101)]

    def bucket(v):
        return next(i for i, (a, b) in enumerate(bins) if a <= v < b)
    body = [f'<rect width="{W}" height="{H + 90}" fill="{WHITE}"/>']
    for name, d in paths.items():
        v = sample[name]
        body.append(f'<path d="{d}" fill="{seq[bucket(v)]}" stroke="{WHITE}" stroke-width="2.5" stroke-linejoin="round">'
                    f'<title>{name}: {v}% (sample)</title></path>')
    for name, pl in polys.items():
        biggest = max(pl, key=len)
        cx = sum(p[0] for p in biggest) / len(biggest)
        cy = sum(p[1] for p in biggest) / len(biggest)
        v = sample[name]
        fill = WHITE if bucket(v) >= 2 else INK
        body.append(f'<text x="{fmt(cx)}" y="{fmt(cy)}" text-anchor="middle" font-family="{UI_FONT}" font-size="15" '
                    f'font-weight="600" fill="{fill}">{name}<tspan x="{fmt(cx)}" dy="19" font-weight="700">{v}%</tspan></text>')
    lx, ly = pad, H + 20
    body.append(f'<text x="{lx}" y="{ly}" font-family="{UI_FONT}" font-size="13" font-weight="600" fill="{INK}">'
                f'Women with 4+ antenatal visits — SAMPLE DATA, not real statistics</text>')
    for i, (col, lab) in enumerate(zip(seq, ["&lt; 45%", "45–55%", "55–65%", "65–75%", "≥ 75%"])):
        body.append(f'<rect x="{lx + i * 110}" y="{ly + 14}" width="104" height="14" rx="3" fill="{col}"/>'
                    f'<text x="{lx + i * 110}" y="{ly + 46}" font-family="{UI_FONT}" font-size="12" '
                    f'fill="{c("neutral.600")}">{lab}</text>')
    body.append(attribution(H + 80))
    p = G / "maps" / "nepal-choropleth-example.svg"
    write(p, svg_doc(W, H + 90, "".join(body), "Choropleth map example (sample data)"))
    png(p, 1200)


# ---------------------------------------------------------------- data viz examples
def chart_bar():
    data = [("Koshi", 72), ("Madhesh", 48), ("Bagmati", 81), ("Gandaki", 77), ("Lumbini", 66), ("Karnali", 41),
            ("Sudurpaschim", 55)]
    W, H, left, top, bh, gap = 760, 420, 140, 76, 30, 14
    plot_w = W - left - 70
    bottom = top + len(data) * (bh + gap) - gap
    body = [f'<rect width="{W}" height="{H}" fill="{WHITE}"/>',
            f'<text x="24" y="34" font-family="{FONT}" font-size="20" font-weight="700" fill="{INK}">4+ antenatal visits by province</text>',
            f'<text x="24" y="54" font-family="{UI_FONT}" font-size="12" fill="{c("neutral.600")}">Percent of recent births · SAMPLE DATA</text>']
    for t in (0, 25, 50, 75, 100):
        x = left + plot_w * t / 100
        body.append(f'<line x1="{fmt(x)}" y1="{top - 6}" x2="{fmt(x)}" y2="{bottom + 4}" stroke="{c("neutral.100")}"/>'
                    f'<text x="{fmt(x)}" y="{bottom + 22}" text-anchor="middle" font-family="{UI_FONT}" font-size="11" '
                    f'fill="{c("neutral.500")}">{t}%</text>')
    for i, (name, v) in enumerate(data):
        y = top + i * (bh + gap)
        w = plot_w * v / 100
        col = DV[0] if name != "Karnali" else DV[2]
        body.append(f'<text x="{left - 12}" y="{y + bh / 2 + 5}" text-anchor="end" font-family="{UI_FONT}" font-size="13" fill="{INK}">{name}</text>'
                    f'<path d="M{left} {y}H{fmt(left + w - 4)}Q{fmt(left + w)} {y} {fmt(left + w)} {y + 4}V{y + bh - 4}'
                    f'Q{fmt(left + w)} {y + bh} {fmt(left + w - 4)} {y + bh}H{left}Z" fill="{col}"><title>{name}: {v}%</title></path>'
                    f'<text x="{fmt(left + w + 8)}" y="{y + bh / 2 + 5}" font-family="{UI_FONT}" font-size="13" font-weight="600" '
                    f'fill="{INK}">{v}%</text>')
    p = G / "dataviz" / "chart-bar.svg"
    write(p, svg_doc(W, H, "".join(body), "Bar chart style (sample data)",
                     "Single hue; highlight one bar in Maya Rose to tell the story. Direct value labels."))
    png(p, 1000)


def chart_line():
    years = list(range(2016, 2027))
    series = {
        "Facility births": ([57, 59, 62, 65, 67, 70, 72, 74, 76, 78, 79], DV[0]),
        "4+ ANC visits": ([52, 54, 57, 59, 58, 62, 64, 66, 68, 70, 71], DV[2]),
        "PNC within 48h": ([43, 45, 48, 50, 52, 54, 57, 59, 61, 63, 64], DV[4]),
    }
    W, H, left, top, right, bottom = 760, 420, 60, 80, 150, 50
    pw, ph = W - left - right, H - top - bottom
    y0, y1 = 40, 85

    def xy(i, v):
        return left + pw * i / (len(years) - 1), top + ph * (1 - (v - y0) / (y1 - y0))
    body = [f'<rect width="{W}" height="{H}" fill="{WHITE}"/>',
            f'<text x="24" y="34" font-family="{FONT}" font-size="20" font-weight="700" fill="{INK}">Maternal care coverage over time</text>',
            f'<text x="24" y="54" font-family="{UI_FONT}" font-size="12" fill="{c("neutral.600")}">Percent · 2016–2026 · SAMPLE DATA</text>']
    for v in (40, 50, 60, 70, 80):
        _, y = xy(0, v)
        body.append(f'<line x1="{left}" y1="{fmt(y)}" x2="{left + pw}" y2="{fmt(y)}" stroke="{c("neutral.100")}"/>'
                    f'<text x="{left - 10}" y="{fmt(y + 4)}" text-anchor="end" font-family="{UI_FONT}" font-size="11" fill="{c("neutral.500")}">{v}%</text>')
    for i, yr in enumerate(years):
        if i % 2 == 0:
            x, _ = xy(i, y0)
            body.append(f'<text x="{fmt(x)}" y="{top + ph + 22}" text-anchor="middle" font-family="{UI_FONT}" font-size="11" fill="{c("neutral.500")}">{yr}</text>')
    for name, (vals, col) in series.items():
        d = "M" + "L".join(f"{fmt(x)} {fmt(y)}" for x, y in (xy(i, v) for i, v in enumerate(vals)))
        lx, ly = xy(len(vals) - 1, vals[-1])
        body.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>'
                    f'<circle cx="{fmt(lx)}" cy="{fmt(ly)}" r="5" fill="{col}" stroke="{WHITE}" stroke-width="2"/>'
                    f'<text x="{fmt(lx + 12)}" y="{fmt(ly + 4)}" font-family="{UI_FONT}" font-size="12" font-weight="600" fill="{INK}">'
                    f'{name} {vals[-1]}%</text>')
    p = G / "dataviz" / "chart-line.svg"
    write(p, svg_doc(W, H, "".join(body), "Line chart style (sample data)",
                     "Categorical slots 1, 3, 5 for three series; every line directly labelled."))
    png(p, 1000)


def chart_kpi():
    W, H = 760, 220
    kpis = [("Women reached", "2.5M", "since 2009 · as published", NAVY), ("Counselling calls", "48,210", "sample value", ROSE),
            ("Check-up reminders", "1.2M", "sample value", TEAL)]
    body = [f'<rect width="{W}" height="{H}" fill="{CREAM}"/>']
    for i, (label, value, note, col) in enumerate(kpis):
        x = 20 + i * 245
        body.append(f'<rect x="{x}" y="20" width="230" height="180" rx="12" fill="{WHITE}"/>'
                    f'<rect x="{x}" y="20" width="6" height="180" rx="3" fill="{col}"/>'
                    f'<text x="{x + 26}" y="58" font-family="{UI_FONT}" font-size="13" font-weight="600" fill="{c("neutral.600")}">{label}</text>'
                    f'<text x="{x + 24}" y="122" font-family="{UI_FONT}" font-size="48" font-weight="700" fill="{INK}" '
                    f'letter-spacing="-1.4">{value}</text>'
                    f'<text x="{x + 26}" y="170" font-family="{UI_FONT}" font-size="12" fill="{c("neutral.500")}">{note}</text>')
    p = G / "dataviz" / "kpi-tiles.svg"
    write(p, svg_doc(W, H, "".join(body), "KPI tile style",
                     "Hero numbers in Inter Bold with tabular figures. 2.5M is Amakomaya's published reach; other values are samples."))
    png(p, 1000)


def chart_palette():
    W, H = 760, 150
    names = ["Blue", "Marigold", "Rose", "Plum", "Teal", "Clay"]
    body = [f'<rect width="{W}" height="{H}" fill="{WHITE}"/>',
            f'<text x="20" y="30" font-family="{FONT}" font-size="16" font-weight="700" fill="{INK}">Categorical order — always in this order</text>']
    for i, (n, col) in enumerate(zip(names, DV)):
        x = 20 + i * 122
        body.append(f'<rect x="{x}" y="48" width="112" height="56" rx="6" fill="{col}"/>'
                    f'<text x="{x}" y="124" font-family="{UI_FONT}" font-size="12" font-weight="600" fill="{INK}">{i + 1}. {n}</text>'
                    f'<text x="{x}" y="140" font-family="{UI_FONT}" font-size="11" fill="{c("neutral.600")}">{col}</text>')
    p = G / "dataviz" / "palette-categorical.svg"
    write(p, svg_doc(W, H, "".join(body), "Categorical data palette"))
    png(p, 1000)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--geojson", type=Path, help="geoBoundaries NPL ADM1 GeoJSON (first run only)")
    args = ap.parse_args()
    pattern_weave(CREAM, [NAVY, ROSE, MARIGOLD, TEAL], "pattern-weave-cream", "Himal weave pattern — cream")
    pattern_weave(NAVY, [c("navy.700"), BLUSH, MARIGOLD], "pattern-weave-navy", "Himal weave pattern — navy")
    pattern_dhaka()
    pattern_network(CREAM, c("navy.200"), [NAVY, ROSE, TEAL, MARIGOLD], "pattern-community", "Community network pattern")
    pattern_network(NAVY, c("navy.700"), [c("navy.300"), BLUSH, MARIGOLD, c("teal.300")],
                    "pattern-community-navy", "Community network pattern — navy")
    nested_peaks("nested-peaks-navy", NAVY, [c("navy.800"), c("navy.700"), BLUSH, c("navy.700"), c("navy.800")],
                 "Nested peaks supergraphic — navy")
    nested_peaks("nested-peaks-cream", CREAM, [ROSE, c("navy.200"), NAVY, c("navy.200"), c("navy.100")],
                 "Nested peaks supergraphic — cream")
    nested_peaks("nested-peaks-color", WHITE, [ROSE, MARIGOLD, TEAL, SKY, NAVY, CLAY, NAVY], "Nested peaks — celebration")
    peak_frame()
    seeds()
    ridges("ridges-navy", NAVY, [BLUSH, c("navy.300"), c("navy.400"), c("navy.500")], "Himal ridges — navy")
    ridges("ridges-cream", CREAM, [NAVY, TEAL, c("teal.400"), c("navy.300")], "Himal ridges — cream")
    build_maps(args.geojson)
    chart_bar()
    chart_line()
    chart_kpi()
    chart_palette()
    print("graphics built")


if __name__ == "__main__":
    main()
