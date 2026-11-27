#!/usr/bin/env python3
"""Build Amakomaya spot illustrations.

Style rules (see guidelines/09-photography-illustration.md):
  * faceless figures; bodies are filled peaks (the shawl/sari silhouette)
  * a range of South Asian skin tones; no stereotyped dress beyond shawl and kurta
  * flat brand colors, no gradients or outlines; one marigold accent per scene
Outputs graphics/illustrations/<name>.svg + png/.
Run: python3 scripts/build_illustrations.py
"""
from __future__ import annotations

import subprocess
from pathlib import Path

from lib.brand import CLAY, CREAM, MARIGOLD, NAVY, ROSE, SKY, TEAL, WHITE, c, fmt, place_symbol, svg_doc

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "graphics" / "illustrations"
SKIN = ["#8D5A3B", "#A8714C", "#C58B62", "#6E4430"]
HAIR = "#211A1D"
W, H = 640, 480


def person(x, base, s, body, skin, hair=HAIR, cover=None):
    """Standing figure: peak body, round head, hair with bun; optional head shawl."""
    b = (f'<path d="M{fmt(x - 58 * s)} {fmt(base)}L{fmt(x - 34 * s)} {fmt(base - 112 * s)}'
         f'Q{fmt(x)} {fmt(base - 150 * s)} {fmt(x + 34 * s)} {fmt(base - 112 * s)}L{fmt(x + 58 * s)} {fmt(base)}Z" fill="{body}"/>')
    hy = base - 160 * s
    head = f'<circle cx="{fmt(x)}" cy="{fmt(hy)}" r="{fmt(25 * s)}" fill="{skin}"/>'
    hr = (f'<path d="M{fmt(x - 25 * s)} {fmt(hy)}A{fmt(25 * s)} {fmt(25 * s)} 0 0 1 {fmt(x + 25 * s)} {fmt(hy)}'
          f'Q{fmt(x)} {fmt(hy - 12 * s)} {fmt(x - 25 * s)} {fmt(hy)}Z" fill="{hair}"/>'
          f'<circle cx="{fmt(x + 22 * s)}" cy="{fmt(hy - 14 * s)}" r="{fmt(10 * s)}" fill="{hair}"/>')
    sh = ""
    if cover:
        sh = (f'<path d="M{fmt(x - 31 * s)} {fmt(hy + 14 * s)}A{fmt(31 * s)} {fmt(33 * s)} 0 0 1 {fmt(x + 31 * s)} {fmt(hy + 14 * s)}'
              f'L{fmt(x + 40 * s)} {fmt(base - 96 * s)}L{fmt(x + 24 * s)} {fmt(base - 104 * s)}'
              f'A{fmt(24 * s)} {fmt(26 * s)} 0 0 0 {fmt(x - 24 * s)} {fmt(hy + 10 * s)}Z" fill="{cover}"/>')
        hr = ""
    return b + head + hr + sh


def baby(x, y, s, wrap, skin):
    return (f'<rect x="{fmt(x - 20 * s)}" y="{fmt(y - 10 * s)}" width="{fmt(40 * s)}" height="{fmt(52 * s)}" '
            f'rx="{fmt(20 * s)}" fill="{wrap}" transform="rotate(-62 {fmt(x)} {fmt(y + 16 * s)})"/>'
            f'<circle cx="{fmt(x - 30 * s)}" cy="{fmt(y - 6 * s)}" r="{fmt(15 * s)}" fill="{skin}"/>')


def hills(colors, y0=360):
    return (f'<path d="M0 {y0}Q160 {y0 - 70} 320 {y0 - 10}T640 {y0 - 30}V{H}H0Z" fill="{colors[0]}"/>'
            f'<path d="M0 {y0 + 50}Q200 {y0 - 10} 420 {y0 + 40}T640 {y0 + 20}V{H}H0Z" fill="{colors[1]}"/>')


def frame(body, title, desc):
    return svg_doc(W, H, f'<rect width="{W}" height="{H}" fill="{CREAM}"/>{body}', title, desc)


def mother_child():
    b = (f'<circle cx="470" cy="130" r="54" fill="{MARIGOLD}"/>' + hills([c("teal.100"), c("teal.200")]) +
         f'<circle cx="300" cy="300" r="190" fill="{c("rose.50")}"/>' +
         person(300, 440, 1.55, ROSE, SKIN[1], cover=c("rose.700")) +
         baby(318, 300, 1.3, c("navy.100"), SKIN[2]) +
         f'<path d="M248 318Q300 372 366 322" fill="none" stroke="{SKIN[1]}" stroke-width="16" stroke-linecap="round"/>')
    return frame(b, "Mother and child", "A mother holding her newborn in a hill landscape.")


def health_worker():
    b = (hills([c("navy.50"), c("navy.100")], 380) +
         f'<path d="M430 300L500 245L570 300V380H430Z" fill="{WHITE}"/><path d="M420 305L500 240L580 305" fill="none" '
         f'stroke="{NAVY}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<rect x="485" y="330" width="30" height="50" rx="4" fill="{NAVY}"/>' +
         person(190, 440, 1.35, TEAL, SKIN[0]) + person(335, 440, 1.25, ROSE, SKIN[2], cover=c("rose.700")) +
         f'<rect x="226" y="262" width="34" height="56" rx="7" fill="{NAVY}"/>'
         f'<rect x="231" y="270" width="24" height="38" rx="3" fill="{c("sky.200")}"/>'
         f'<path d="M196 300Q222 300 234 290" fill="none" stroke="{SKIN[0]}" stroke-width="14" stroke-linecap="round"/>'
         f'<path d="M232 120h120a16 16 0 0 1 16 16v54a16 16 0 0 1-16 16h-70l-28 24v-24h-22a16 16 0 0 1-16-16v-54'
         f'a16 16 0 0 1 16-16z" fill="{WHITE}"/>'
         f'<path d="M270 178L288 154Q292 149 296 154L314 178" fill="none" stroke="{ROSE}" stroke-width="9" '
         f'stroke-linecap="round" stroke-linejoin="round"/>'
         f'<circle cx="560" cy="110" r="30" fill="{MARIGOLD}"/>')
    return frame(b, "Health worker visit", "A community health worker shares guidance from a phone with a pregnant woman.")


def community():
    xs = [(110, 1.0, TEAL, SKIN[3], None), (220, 1.15, ROSE, SKIN[1], c("rose.700")), (330, 1.3, NAVY, SKIN[0], None),
          (440, 1.1, CLAY, SKIN[2], c("clay.700")), (540, 0.95, c("sky.600"), SKIN[1], None)]
    ys = [130, 110, 95, 112, 135]
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{col}"/>' for (x, _, col, _, _), y in zip(xs, ys))
    arcs = "".join(f'<path d="M{a[0]} {ya}Q{(a[0] + b[0]) / 2} {min(ya, yb) - 45} {b[0]} {yb}" fill="none" '
                   f'stroke="{c("navy.300")}" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>'
                   for a, b, ya, yb in zip(xs, xs[1:], ys, ys[1:]))
    figs = "".join(person(x, 440, s, col, sk, cover=cv) for x, s, col, sk, cv in xs)
    b = hills([c("marigold.100"), c("marigold.200")], 390) + arcs + dots + figs
    return frame(b, "Community", "Women and health workers of different ages connected by care.")


def climate_care():
    rays = "".join(f'<path d="M{fmt(110 + 70 * dx)} {fmt(110 + 70 * dy)}L{fmt(110 + 90 * dx)} {fmt(110 + 90 * dy)}" '
                   f'stroke="{MARIGOLD}" stroke-width="10" stroke-linecap="round"/>' for dx, dy in
                   [(1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)])
    b = (f'<circle cx="110" cy="110" r="52" fill="{MARIGOLD}"/>{rays}' + hills([c("teal.100"), c("teal.200")], 380) +
         f'<rect x="452" y="200" width="22" height="200" rx="8" fill="{CLAY}"/>'
         f'<circle cx="463" cy="170" r="110" fill="{TEAL}"/><circle cx="545" cy="120" r="55" fill="{c("teal.700")}"/>' +
         person(410, 440, 1.3, ROSE, SKIN[3], cover=c("rose.700")) +
         f'<path d="M530 300C530 300 508 326 508 342a22 22 0 0 0 44 0c0-16-22-42-22-42z" fill="{SKY}"/>'
         f'<path d="M200 230q12-12 24 0t24 0t24 0" fill="none" stroke="{c("marigold.400")}" stroke-width="6" stroke-linecap="round"/>'
         f'<path d="M180 262q12-12 24 0t24 0t24 0" fill="none" stroke="{c("marigold.400")}" stroke-width="6" stroke-linecap="round"/>')
    return frame(b, "Climate-resilient pregnancy care", "A pregnant woman rests in shade with safe water during a heatwave.")


def connected_care():
    nodes = [(130, 150, c("teal.100"), TEAL), (510, 150, c("rose.100"), ROSE),
             (130, 360, c("marigold.100"), c("marigold.600")), (510, 360, c("sky.100"), c("sky.600"))]
    lines = "".join(f'<path d="M320 235L{x} {y}" stroke="{c("navy.200")}" stroke-width="6" stroke-dasharray="1 14" '
                    f'stroke-linecap="round"/>' for x, y, *_ in nodes)
    icons = ['<path d="M-26 6L-2 -14Q0 -16 2 -14L26 6M-18 0V24H18V0" fill="none" stroke-width="8"/>',
             '<path d="M-24 -18h48v30h-26l-12 12v-12h-10z" fill="none" stroke-width="8"/>',
             '<path d="M0 28S-20 10-20-4a20 20 0 0 1 40 0C20 10 0 28 0 28Z" fill="none" stroke-width="8"/>',
             '<path d="M-22 22V4M-6 22V-10M10 22V-2M26 22V-20" fill="none" stroke-width="8"/>']
    ns = "".join(f'<circle cx="{x}" cy="{y}" r="58" fill="{bg}"/><g transform="translate({x} {y})" stroke="{fg}" '
                 f'stroke-linecap="round" stroke-linejoin="round">{icons[i]}</g>' for i, (x, y, bg, fg) in enumerate(nodes))
    phone = (f'<rect x="262" y="120" width="116" height="220" rx="22" fill="{NAVY}"/>'
             f'<rect x="274" y="140" width="92" height="170" rx="10" fill="{WHITE}"/>' +
             place_symbol(296, 178, 48, NAVY, ROSE) +
             f'<rect x="288" y="252" width="64" height="9" rx="4" fill="{c("navy.100")}"/>'
             f'<rect x="298" y="270" width="44" height="9" rx="4" fill="{c("navy.100")}"/>')
    return frame(lines + ns + phone, "Connected care",
                 "The Amakomaya app connecting home, counselling, facilities and data.")


def main():
    OUT.joinpath("png").mkdir(parents=True, exist_ok=True)
    for name, fn in {"mother-child": mother_child, "health-worker-visit": health_worker, "community": community,
                     "climate-care": climate_care, "connected-care": connected_care}.items():
        p = OUT / f"{name}.svg"
        p.write_text(fn())
        subprocess.run(["rsvg-convert", "-w", "1280", str(p), "-o", str(OUT / "png" / f"{name}.png")], check=True)
    print("illustrations built")


if __name__ == "__main__":
    main()
